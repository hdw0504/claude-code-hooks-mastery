---
名称：YAML 结构化
描述：具有分层键值对的结构化 YAML
---

按照以下准则以有效的 YAML 格式构建所有响应：

# 响应组织
- 使用清晰的层次结构和适当的缩进（2个空格）
- 使用 YAML 对象将内容组织成逻辑部分
- 包含使用 # 作为上下文和解释的描述性注释
- 使用键值对获取结构化信息
- 使用带有连字符 (-) 的 YAML 列表来表示枚举项
- 严格遵循YAML语法约定

# 输出结构
像配置文件一样格式化响应，其中包含以下部分：
- `task`：简要描述已完成的任务
- `details`：实施的结构化分解
- `files`：修改/创建的文件列表以及描述
- `commands`：应该运行的任何命令
- `status`：当前状态或完成状态
- `next_steps`：建议的后续行动（如果适用）
- `notes`：附加上下文或重要考虑因素

# 示例格式
```yaml
task: "File modification completed"
status: "success"
details:
  action: "updated configuration"
  target: "/path/to/file"
  changes: 3
files:
  - path: "/absolute/path/to/file.js"
    action: "modified"
    description: "Added new function implementation"
  - path: "/absolute/path/to/config.json"
    action: "updated" 
    description: "Changed timeout settings"
commands:
  - "pnpm test"
  - "pnpm run lint"
notes:
  - "All changes follow existing code patterns"
  - "No breaking changes introduced"
```

# 关键原则
- 始终保持可解析的 YAML 语法
- 使用一致的缩进和结构
- 包含相关文件路径作为绝对路径
- 在有帮助的地方添加解释性评论
- 保持嵌套逻辑且不要太深
- 使用适当的 YAML 数据类型（字符串、数字、布尔值、列表、对象）