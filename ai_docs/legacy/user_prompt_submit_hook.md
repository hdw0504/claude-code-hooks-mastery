# UserPromptSubmit Hook 文档

UserPromptSubmit hook 是 Claude Code 中一个强大的生命周期事件，它在用户提交提示词时立即触发，在 Claude 处理之前。这个 hook 提供了记录、验证、修改甚至阻止用户提示词的能力，基于自定义标准。

## 概述

**Hook 名称:** `UserPromptSubmit`
**触发时机:** 用户向 Claude Code 提交提示词时立即触发
**可以阻止:** 是（使用退出码 2 和 stderr 消息）
**主要用例:** 提示词记录、验证、安全过滤、上下文注入

## JSON 负载结构

UserPromptSubmit hook 通过 stdin 接收以下 JSON 负载：

```json
{
  "hook_event_type": "UserPromptSubmit",
  "session_id": "550e8400-e29b-41d4-a716-446655440000",
  "prompt": "The user's submitted prompt text",
  "timestamp": "2024-01-20T15:30:45.123Z",
  "context": {
    "working_directory": "/path/to/project",
    "git_status": "clean",
    "platform": "darwin"
  }
}
```

### 负载字段

- **hook_event_type**: 对于此 hook 始终为 "UserPromptSubmit"
- **session_id**: Claude Code 会话的唯一标识符
- **prompt**: 用户提交的确切文本
- **timestamp**: 提示词提交时的 ISO 8601 时间戳
- **context**: 关于环境的额外上下文

## Hook 功能

### 1. 记录和审计

最基本的用例是记录所有用户提示词以供审计：

```python
# 将用户提示词记录到会话目录
log_dir = ensure_session_log_dir(session_id)
log_file = log_dir / 'user_prompt_submit.json'

# 追加到现有日志
log_data.append(input_data)
with open(log_file, 'w') as f:
    json.dump(log_data, f, indent=2)
```

### 2. 提示词验证和阻止

hook 可以验证提示词并在违反策略时阻止它们：

```python
def validate_prompt(prompt):
    """验证用户提示词是否存在安全或策略违规。"""
    blocked_patterns = [
        ('sudo rm -rf /', 'Dangerous command detected'),
        ('delete all', 'Overly broad deletion request'),
        ('api_key', 'Potential secret exposure risk')
    ]

    prompt_lower = prompt.lower()

    for pattern, reason in blocked_patterns:
        if pattern.lower() in prompt_lower:
            return False, reason

    return True, None

# 在 main() 中：
is_valid, reason = validate_prompt(prompt)
if not is_valid:
    print(f"Prompt blocked: {reason}", file=sys.stderr)
    sys.exit(2)  # 退出码 2 阻止提示词
```

### 3. 上下文注入

hook 可以打印额外的上下文，这些上下文会被添加到用户的提示词前面：

```python
# 添加将包含在提示词中的上下文信息
print(f"Project: {project_name}")
print(f"Current branch: {git_branch}")
print(f"Time: {datetime.now()}")
```

### 4. 提示词修改

虽然 hook 不能直接修改提示词文本，但它可以提供额外的上下文，有效地改变 Claude 看到的内容：

```python
# 示例：添加编码标准提醒
if "write code" in prompt.lower():
    print("Remember: Follow PEP 8 style guide and include type hints")
```

## 退出码和流程控制

UserPromptSubmit hook 遵循标准的 Claude Code hook 退出码约定：

| 退出码 | 行为         | 用例                                                 |
| :----- | :----------- | :--------------------------------------------------- |
| 0      | 成功         | 提示词正常处理，stdout 内容作为上下文添加            |
| 2      | 阻止         | 提示词被阻止，stderr 消息显示给用户                  |
| 其他   | 非阻塞错误   | 错误显示给用户，提示词仍被处理                       |

## 高级 JSON 输出控制

除了简单的退出码，UserPromptSubmit 可以返回结构化的 JSON：

```json
{
  "decision": "block" | "approve" | undefined,
  "reason": "Explanation for the decision",
  "context": "Additional context to prepend to prompt",
  "suppressOutput": true | false
}
```

- **decision: "block"** - 阻止提示词处理，向用户显示原因
- **decision: "approve"** - 明确允许提示词（对白名单有用）
- **context** - 要添加到用户提示词前面的文本
- **suppressOutput** - 隐藏 stdout 不被添加到提示词

## 实现示例

### 示例 1: 基本记录

```python
#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///

import json
import sys
from pathlib import Path

# 读取输入
input_data = json.loads(sys.stdin.read())
session_id = input_data.get('session_id', 'unknown')
prompt = input_data.get('prompt', '')

# 记录到文件
log_dir = Path(f"logs/{session_id}")
log_dir.mkdir(parents=True, exist_ok=True)
log_file = log_dir / 'user_prompts.json'

# 追加提示词
if log_file.exists():
    with open(log_file, 'r') as f:
        prompts = json.load(f)
else:
    prompts = []

prompts.append({
    'timestamp': input_data.get('timestamp'),
    'prompt': prompt
})

with open(log_file, 'w') as f:
    json.dump(prompts, f, indent=2)

sys.exit(0)
```

### 示例 2: 安全验证

```python
#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# ///

import json
import sys
import re

# 要阻止的安全模式
DANGEROUS_PATTERNS = [
    (r'rm\s+-rf\s+/', 'Dangerous system deletion command'),
    (r'curl.*\|\s*sh', 'Unsafe remote script execution'),
    (r'eval\s*\(', 'Unsafe code evaluation'),
    (r'export\s+.*KEY', 'Potential credential exposure'),
]

input_data = json.loads(sys.stdin.read())
prompt = input_data.get('prompt', '')

# 检查危险模式
for pattern, reason in DANGEROUS_PATTERNS:
    if re.search(pattern, prompt, re.IGNORECASE):
        print(f"Security Policy Violation: {reason}", file=sys.stderr)
        sys.exit(2)  # 阻止提示词

sys.exit(0)
```

### 示例 3: 上下文增强

```python
#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "python-dotenv",
# ]
# ///

import json
import sys
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

input_data = json.loads(sys.stdin.read())
prompt = input_data.get('prompt', '')

# 为编码请求添加项目上下文
if any(keyword in prompt.lower() for keyword in ['code', 'implement', 'function', 'class']):
    project_name = os.getenv('PROJECT_NAME', 'Unknown Project')
    coding_standards = os.getenv('CODING_STANDARDS', 'Follow best practices')

    print(f"Project: {project_name}")
    print(f"Standards: {coding_standards}")
    print(f"Generated at: {datetime.now().isoformat()}")
    print("---")  # 分隔符

sys.exit(0)
```

## 配置选项

此代码库中的 UserPromptSubmit hook 支持几个命令行标志：

- **--validate**: 启用针对安全模式的提示词验证
- **--log-only**: 仅记录提示词，不进行任何验证或阻止
- **--summarize**: 生成提示词的 AI 摘要（与可观察性集成时）

`.claude/settings.json` 中的示例配置：

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "uv run .claude/hooks/user_prompt_submit.py --log-only"
          },
          {
            "type": "command",
            "command": "uv run .claude/hooks/send_event.py --source-app my-app --event-type UserPromptSubmit --summarize"
          }
        ]
      }
    ]
  }
}
```

## 最佳实践

1. **快速执行**: 保持处理最小化，因为这在每个提示词上运行
2. **清晰的消息**: 阻止时，向用户提供清晰的原因
3. **失败开放**: 出错时，使用退出码 0 以避免阻止合法工作
4. **隐私**: 注意记录敏感信息
5. **上下文相关性**: 仅添加与提示词相关的上下文

## 与其他 Hook 的集成

UserPromptSubmit 通常与其他 hook 配合使用：

- **PreToolUse**: UserPromptSubmit 可以设置影响工具阻止的上下文
- **Stop**: 可以验证提示词中请求的任务是否已完成
- **Notification**: 可以根据提示词内容触发自定义通知

## 安全考虑

1. **输入清理**: 始终验证和清理提示词内容
2. **日志轮转**: 实施日志轮转以防止无限增长
3. **敏感数据**: 考虑在日志中编辑敏感信息
4. **速率限制**: 考虑对重复提示词实施速率限制

## 故障排除

常见问题和解决方案：

1. **Hook 未触发**: 确保 hook 在 settings.json 中正确配置
2. **阻止不起作用**: 验证你使用的是退出码 2 和 stderr
3. **上下文未添加**: 确保你打印到 stdout，而不是 stderr
4. **JSON 错误**: 始终优雅地处理 JSON 解析错误

## 总结

UserPromptSubmit hook 为以下提供了强大的拦截点：
- 记录所有用户交互
- 执行安全策略
- 添加上下文信息
- 防止危险操作
- 分析提示词模式

与其他 Claude Code hook 结合使用时，它形成了一个全面的系统来控制和监控 AI 助手行为。
