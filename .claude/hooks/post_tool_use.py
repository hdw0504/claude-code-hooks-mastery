#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.8"
# ///

"""
PostToolUse Hook 脚本。

功能概述：
1. 在工具调用成功后接收事件输入。
2. 将完整输入追加写入 `logs/post_tool_use.json`，用于行为审计与问题回放。
3. 采用“失败静默”策略，确保日志异常不影响 Claude 主流程。

函数作用：
- `main`: 完成输入读取、日志目录初始化、JSON 追加写入与异常兜底。
"""

import json
import os
import sys
from pathlib import Path

def main():
    """
    PostToolUse 事件主入口。

    说明：
    - 本函数不做业务判断，只负责稳定记录事件。
    - 日志文件为数组结构，每次事件 append 一条原始记录。
    """
    try:
        # Read JSON input from stdin
        input_data = json.load(sys.stdin)
        
        # Ensure log directory exists
        log_dir = Path.cwd() / 'logs'
        log_dir.mkdir(parents=True, exist_ok=True)
        log_path = log_dir / 'post_tool_use.json'
        
        # Read existing log data or initialize empty list
        if log_path.exists():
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
        
        sys.exit(0)
        
    except json.JSONDecodeError:
        # Handle JSON decode errors gracefully
        sys.exit(0)
    except Exception:
        # Exit cleanly on any other error
        sys.exit(0)

if __name__ == '__main__':
    main()
