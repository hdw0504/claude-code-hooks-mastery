#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "python-dotenv",
# ]
# ///

"""
Notification Hook 脚本。

功能概述：
1. 读取 Notification 事件的 stdin JSON 输入并写入日志文件 `logs/notification.json`。
2. 在启用 `--notify` 时，根据环境变量自动选择可用的 TTS 实现并播报提醒。
3. 对常见异常采取静默降级策略，避免 Hook 失败影响 Claude 主流程。

函数作用：
- `get_tts_script_path`: 按优先级选择 ElevenLabs / OpenAI / pyttsx3 的 TTS 脚本。
- `announce_notification`: 生成提醒文案并调用 TTS 子脚本进行播报。
- `main`: 参数解析、输入读取、日志落盘，以及条件触发语音提醒。
"""

import argparse
import json
import os
import sys
import subprocess
import random
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv is optional


def get_tts_script_path():
    """
    根据当前环境变量选择可用的 TTS 脚本路径。

    选择优先级：
    1. ElevenLabs（`ELEVENLABS_API_KEY`）
    2. OpenAI（`OPENAI_API_KEY`）
    3. pyttsx3（本地离线，无需 API Key）

    Returns:
        str | None: 可执行脚本绝对路径；若均不可用则返回 None。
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


def announce_notification():
    """
    播报“需要用户输入”的通知。

    行为说明：
    - 如果配置了 `ENGINEER_NAME`，会以 30% 概率带姓名播报，减少提示语疲劳。
    - 通过 `uv run <tts_script> <message>` 调用具体 TTS 实现。
    - 任何 TTS 相关失败都会被吞掉，确保 Hook 不中断主流程。
    """
    try:
        tts_script = get_tts_script_path()
        if not tts_script:
            return  # No TTS scripts available
        
        # Get engineer name if available
        engineer_name = os.getenv('ENGINEER_NAME', '').strip()
        
        # Create notification message with 30% chance to include name
        if engineer_name and random.random() < 0.3:
            notification_message = f"{engineer_name}, your agent needs your input"
        else:
            notification_message = "Your agent needs your input"
        
        # Call the TTS script with the notification message
        subprocess.run([
            "uv", "run", tts_script, notification_message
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


def main():
    """
    Notification Hook 主入口。

    执行流程：
    1. 解析参数（是否启用 `--notify`）。
    2. 从 stdin 读取 Hook 输入 JSON。
    3. 追加写入 `logs/notification.json`。
    4. 满足条件时触发 TTS 播报（过滤通用等待提示语）。
    """
    try:
        # Parse command line arguments
        parser = argparse.ArgumentParser()
        parser.add_argument('--notify', action='store_true', help='Enable TTS notifications')
        args = parser.parse_args()
        
        # Read JSON input from stdin
        input_data = json.loads(sys.stdin.read())
        
        # Ensure log directory exists
        import os
        log_dir = os.path.join(os.getcwd(), 'logs')
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, 'notification.json')
        
        # Read existing log data or initialize empty list
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                try:
                    log_data = json.load(f)
                except (json.JSONDecodeError, ValueError):
                    log_data = []
        else:
            log_data = []
        
        # Append new data
        log_data.append(input_data)
        
        # Write back to file with formatting
        with open(log_file, 'w') as f:
            json.dump(log_data, f, indent=2)
        
        # Announce notification via TTS only if --notify flag is set
        # Skip TTS for the generic "Claude is waiting for your input" message
        if args.notify and input_data.get('message') != 'Claude is waiting for your input':
            announce_notification()
        
        sys.exit(0)
        
    except json.JSONDecodeError:
        # Handle JSON decode errors gracefully
        sys.exit(0)
    except Exception:
        # Handle any other errors gracefully
        sys.exit(0)

if __name__ == '__main__':
    main()
