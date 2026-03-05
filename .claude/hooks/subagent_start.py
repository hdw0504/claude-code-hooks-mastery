#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "python-dotenv",
# ]
# ///

"""
SubagentStart Hook 脚本。

功能概述：
1. 在子代理启动时记录事件日志与调试信息。
2. 可选通过 TTS 播报“某类子代理已启动”。
3. 对依赖缺失或子进程异常做静默处理，保证 Hook 稳定。

函数作用：
- `debug_log`: 追加写调试日志 `logs/subagent_debug.log`。
- `get_tts_script_path`: 选择可用 TTS 脚本（ElevenLabs/OpenAI/pyttsx3）。
- `announce_subagent_start`: 使用 TTS 播报子代理启动信息。
- `main`: 参数解析、事件记录、调试日志与可选播报。
"""

import argparse
import json
import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv is optional


def debug_log(message: str) -> None:
    """写入子代理调试日志文件 `logs/subagent_debug.log`。"""
    try:
        log_dir = os.path.join(os.getcwd(), "logs")
        os.makedirs(log_dir, exist_ok=True)
        debug_path = os.path.join(log_dir, "subagent_debug.log")
        timestamp = datetime.now().isoformat()
        with open(debug_path, 'a') as f:
            f.write(f"[{timestamp}] [START] {message}\n")
    except Exception:
        pass


def get_tts_script_path() -> str | None:
    """
    根据可用能力选择 TTS 脚本。

    Returns:
        str | None: 脚本路径，若不可用返回 None。
    """
    # Get current script directory and construct utils/tts path
    script_dir = Path(__file__).parent
    tts_dir = script_dir / "utils" / "tts"

    # Check for ElevenLabs API key (highest priority)
    if os.getenv('ELEVENLABS_API_KEY'):
        elevenlabs_script = tts_dir / "elevenlabs_tts.py"
        if elevenlabs_script.exists():
            return str(elevenlabs_script)

    # Check for OpenAI API key (second priority)
    if os.getenv('OPENAI_API_KEY'):
        openai_script = tts_dir / "openai_tts.py"
        if openai_script.exists():
            return str(openai_script)

    # Fall back to pyttsx3 (no API key required)
    pyttsx3_script = tts_dir / "pyttsx3_tts.py"
    if pyttsx3_script.exists():
        return str(pyttsx3_script)

    return None


def announce_subagent_start(message: str = "Subagent Started") -> None:
    """
    通过 TTS 播报子代理启动消息。

    Args:
        message: 要播报的提示文案。
    """
    try:
        tts_script = get_tts_script_path()
        if not tts_script:
            return  # No TTS scripts available

        # Call the TTS script with the provided message
        subprocess.run([
            "uv", "run", tts_script, message
        ],
        capture_output=True,  # Suppress output
        timeout=10  # 10-second timeout
        )

    except (subprocess.TimeoutExpired, subprocess.SubprocessError, FileNotFoundError):
        # Fail silently if TTS encounters issues
        pass
    except Exception:
        # Fail silently for any other errors
        pass


def main() -> None:
    """
    SubagentStart 事件主入口。

    步骤：
    1. 读取事件输入并写入 `subagent_start.json`；
    2. 写调试日志（agent_id / agent_type）；
    3. 根据 `--notify` 决定是否播报。
    """
    try:
        # Parse command line arguments
        parser = argparse.ArgumentParser(
            description="SubagentStart hook - logs and optionally announces subagent spawn events"
        )
        parser.add_argument('--notify', action='store_true',
                            help='Enable TTS announcement when subagent starts')
        args = parser.parse_args()

        # Read JSON input from stdin
        input_data = json.load(sys.stdin)

        # Extract fields for logging/announcement (only extract what we use)
        agent_id = input_data.get("agent_id", "unknown")
        agent_type = input_data.get("agent_type", "unknown")

        # Add timestamp to input data for logging
        input_data["logged_at"] = datetime.now().isoformat()

        # Ensure log directory exists
        log_dir = os.path.join(os.getcwd(), "logs")
        os.makedirs(log_dir, exist_ok=True)
        log_path = os.path.join(log_dir, "subagent_start.json")

        # Read existing log data or initialize empty list
        if os.path.exists(log_path):
            with open(log_path, 'r') as f:
                try:
                    log_data = json.load(f)
                except (json.JSONDecodeError, ValueError):
                    log_data = []
        else:
            log_data = []

        # Append new data
        log_data.append(input_data)

        # Write back to file with formatting
        with open(log_path, 'w') as f:
            json.dump(log_data, f, indent=2)

        debug_log(f"Logged SubagentStart: agent_id={agent_id}, agent_type={agent_type}")

        # Announce subagent start via TTS (only if --notify flag is set)
        if args.notify:
            debug_log(f"=== SubagentStart for agent: {agent_id} ===")
            debug_log(f"agent_type: {agent_type}")

            # Create announcement message
            if agent_type and agent_type != "unknown":
                announcement = f"{agent_type} agent started"
            else:
                announcement = "Subagent started"

            debug_log(f"Announcing: {announcement}")
            announce_subagent_start(announcement)

        sys.exit(0)

    except json.JSONDecodeError:
        # Handle JSON decode errors gracefully
        sys.exit(0)
    except Exception:
        # Handle any other errors gracefully
        sys.exit(0)


if __name__ == "__main__":
    main()
