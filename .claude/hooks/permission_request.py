#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "python-dotenv",
# ]
# ///

"""
PermissionRequest Hook 脚本。

功能概述：
1. 在出现权限弹窗时，记录每一次权限请求，便于审计与追溯。
2. 可选自动放行“只读/低风险”操作（Read/Glob/Grep/安全 Bash）。
3. 在需要时返回结构化决策（allow/deny），由 Claude Code 执行对应行为。

输入：
- stdin 为 PermissionRequest 事件 JSON（含 tool_name/tool_input 等）。

输出：
- 默认不输出决策（交给用户确认）。
- 在自动放行命中时输出 `hookSpecificOutput.decision`。

函数作用：
- `is_safe_bash_command`: 判断 Bash 命令是否属于预定义安全只读集合。
- `should_auto_allow`: 基于工具类型与输入决定是否自动放行。
- `get_auto_allow_reason`: 生成自动放行原因文本，便于日志排查。
- `create_allow_response` / `create_deny_response`: 构建标准决策 JSON。
- `log_permission_request`: 将原始请求持久化到日志。
- `main`: 串联参数解析、日志、规则判断与决策输出。
"""

import argparse
import json
import re
import sys
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv is optional


# Read-only patterns that can be auto-allowed
READ_ONLY_PATTERNS = {
    "Read": lambda tool_input: True,  # All Read operations
    "Glob": lambda tool_input: True,  # All Glob operations
    "Grep": lambda tool_input: True,  # All Grep operations
    "Bash": lambda tool_input: is_safe_bash_command(tool_input.get("command", "")),
}

# Safe bash commands that can be auto-allowed
SAFE_BASH_COMMANDS = [
    r"^ls\b",
    r"^pwd\b",
    r"^echo\b",
    r"^cat\b(?!.*>)",  # cat without redirection
    r"^head\b",
    r"^tail\b",
    r"^wc\b",
    r"^which\b",
    r"^whereis\b",
    r"^type\b",
    r"^file\b",
    r"^stat\b",
    r"^git\s+(status|log|diff|show|branch|tag)\b",
    r"^git\s+remote\s+-v\b",
    r"^pnpm\s+(list|ls|outdated|view)\b",
    r"^pip\s+(list|show|freeze)\b",
    r"^uv\s+(pip\s+list|tree)\b",
    r"^python\s+--version\b",
    r"^node\s+--version\b",
    r"^pnpm\s+--version\b",
]


def is_safe_bash_command(command: str) -> bool:
    """
    判断 Bash 命令是否属于“只读且低风险”命令。

    Args:
        command: 待检查的命令字符串。

    Returns:
        bool: True 表示命中安全规则，可视为只读操作。
    """
    if not command:
        return False

    # Normalize command
    normalized = command.strip()

    # Check against safe patterns
    for pattern in SAFE_BASH_COMMANDS:
        if re.search(pattern, normalized):
            return True

    return False


def should_auto_allow(tool_name: str, tool_input: dict) -> bool:
    """
    判断本次工具调用是否应自动放行。

    Args:
        tool_name: 本次调用的工具名。
        tool_input: 工具输入参数。

    Returns:
        bool: True 表示命中自动放行规则。
    """
    if tool_name in READ_ONLY_PATTERNS:
        check_func = READ_ONLY_PATTERNS[tool_name]
        return check_func(tool_input)

    return False


def get_auto_allow_reason(tool_name: str, tool_input: dict) -> str:
    """
    生成自动放行原因说明，供日志或调试使用。

    Args:
        tool_name: 本次调用的工具名。
        tool_input: 工具输入参数。

    Returns:
        str: 可读性较好的放行原因文本。
    """
    if tool_name == "Read":
        file_path = tool_input.get("file_path", "unknown")
        return f"Read operation auto-allowed: {file_path}"
    elif tool_name == "Glob":
        pattern = tool_input.get("pattern", "unknown")
        return f"Glob pattern search auto-allowed: {pattern}"
    elif tool_name == "Grep":
        pattern = tool_input.get("pattern", "unknown")
        return f"Grep search auto-allowed: {pattern}"
    elif tool_name == "Bash":
        command = tool_input.get("command", "unknown")
        return f"Safe bash command auto-allowed: {command[:50]}..."

    return f"{tool_name} auto-allowed (read-only operation)"


def create_allow_response(updated_input: dict | None = None, reason: str | None = None) -> dict:
    """
    构建“允许执行”的标准 Hook 响应 JSON。

    Args:
        updated_input: 可选，放行前覆盖工具输入。
        reason: 可选，放行原因（当前主要用于调用方日志）。

    Returns:
        dict: 可直接 `json.dumps` 的响应对象。
    """
    decision = {"behavior": "allow"}

    if updated_input is not None:
        decision["updatedInput"] = updated_input

    return {
        "hookSpecificOutput": {
            "hookEventName": "PermissionRequest",
            "decision": decision
        }
    }


def create_deny_response(message: str, interrupt: bool = False) -> dict:
    """
    构建“拒绝执行”的标准 Hook 响应 JSON。

    Args:
        message: 拒绝原因。
        interrupt: 是否中断 Claude 当前流程。

    Returns:
        dict: 可直接 `json.dumps` 的响应对象。
    """
    return {
        "hookSpecificOutput": {
            "hookEventName": "PermissionRequest",
            "decision": {
                "behavior": "deny",
                "message": message,
                "interrupt": interrupt
            }
        }
    }


def log_permission_request(input_data: dict, log_dir: Path):
    """
    将权限请求写入日志文件。

    Args:
        input_data: Hook 输入原始数据。
        log_dir: 日志目录路径对象。
    """
    log_path = log_dir / "permission_request.json"

    # Read existing log data or initialize empty list
    if log_path.exists():
        with open(log_path, "r") as f:
            try:
                log_data = json.load(f)
            except (json.JSONDecodeError, ValueError):
                log_data = []
    else:
        log_data = []

    # Append new data
    log_data.append(input_data)

    # Write back to file with formatting
    with open(log_path, "w") as f:
        json.dump(log_data, f, indent=2)


def main():
    """
    PermissionRequest Hook 主入口。

    核心流程：
    1. 解析命令行参数（`--auto-allow` / `--log-only`）。
    2. 读取并校验 PermissionRequest 事件输入。
    3. 先落日志，再决定是否输出 allow 决策。
    4. 若未命中规则则返回 0，交由 Claude 默认权限流程处理。
    """
    try:
        # Parse command line arguments
        parser = argparse.ArgumentParser(
            description="PermissionRequest hook for Claude Code"
        )
        parser.add_argument(
            "--auto-allow",
            action="store_true",
            help="Auto-allow read-only operations (Read, Glob, Grep, safe Bash commands)"
        )
        parser.add_argument(
            "--log-only",
            action="store_true",
            help="Only log permission requests, do not make decisions"
        )
        args = parser.parse_args()

        # Read JSON input from stdin
        input_data = json.load(sys.stdin)

        # Extract fields
        tool_name = input_data.get("tool_name", "")
        tool_input = input_data.get("tool_input", {})
        hook_event_name = input_data.get("hook_event_name", "")

        # Verify this is a PermissionRequest event
        if hook_event_name != "PermissionRequest":
            # Not a PermissionRequest event, exit gracefully
            sys.exit(0)

        # Ensure log directory exists
        log_dir = Path.cwd() / "logs"
        log_dir.mkdir(parents=True, exist_ok=True)

        # Log the permission request
        log_permission_request(input_data, log_dir)

        # If log-only mode, exit without making a decision
        if args.log_only:
            sys.exit(0)

        # Handle auto-allow for read-only operations
        if args.auto_allow and should_auto_allow(tool_name, tool_input):
            reason = get_auto_allow_reason(tool_name, tool_input)
            response = create_allow_response(reason=reason)
            print(json.dumps(response))
            sys.exit(0)

        # Default: exit without making a decision (let user decide)
        sys.exit(0)

    except json.JSONDecodeError:
        # Gracefully handle JSON decode errors
        sys.exit(0)
    except Exception:
        # Handle any other errors gracefully
        sys.exit(0)


if __name__ == "__main__":
    main()
