# 子代理

> 在 Claude Code 中创建和使用专门的 AI 子代理，用于特定任务的工作流程和改进的上下文管理。

Claude Code 中的自定义子代理是专门的 AI 助手，可以被调用来处理特定类型的任务。它们通过提供具有自定义系统提示词、工具和独立上下文窗口的任务特定配置，实现更高效的问题解决。

## 什么是子代理？

子代理是预配置的 AI 角色，Claude Code 可以将任务委托给它们。每个子代理：

* 具有特定的目的和专业领域
* 使用与主对话分离的自己的上下文窗口
* 可以配置允许使用的特定工具
* 包含指导其行为的自定义系统提示词

当 Claude Code 遇到与子代理专业知识匹配的任务时，它可以将该任务委托给专门的子代理，子代理独立工作并返回结果。

## 主要优势

<CardGroup cols={2}>
  <Card title="Context preservation" icon="layer-group">
    每个子代理在自己的上下文中运行，防止污染主对话并使其专注于高层目标。
  </Card>

  <Card title="Specialized expertise" icon="brain">
    子代理可以针对特定领域进行详细指令的微调，从而在指定任务上获得更高的成功率。
  </Card>

  <Card title="Reusability" icon="rotate">
    一旦创建，子代理可以在不同项目中使用，并与团队共享以实现一致的工作流程。
  </Card>

  <Card title="Flexible permissions" icon="shield-check">
    每个子代理可以有不同的工具访问级别，允许你将强大的工具限制在特定的子代理类型。
  </Card>
</CardGroup>

## 快速开始

创建你的第一个子代理：

<Steps>
  <Step title="Open the subagents interface">
    运行以下命令：

    ```
    /agents
    ```
  </Step>

  <Step title="Select 'Create New Agent'">
    选择创建项目级还是用户级子代理
  </Step>

  <Step title="Define the subagent">
    * **推荐**：首先使用 Claude 生成，然后自定义使其成为你自己的
    * 详细描述你的子代理以及何时应该使用它
    * 选择你想要授予访问权限的工具（或留空以继承所有工具）
    * 界面显示所有可用工具，使选择变得容易
    * 如果你使用 Claude 生成，还可以通过按 `e` 在自己的编辑器中编辑系统提示词
  </Step>

  <Step title="Save and use">
    你的子代理现在可用了！Claude 会在适当时自动使用它，或者你可以显式调用它：

    ```
    > Use the code-reviewer subagent to check my recent changes
    ```
  </Step>
</Steps>

## 子代理配置

### 文件位置

子代理作为带有 YAML frontmatter 的 Markdown 文件存储在两个可能的位置：

| 类型           | 位置                | 作用域               | 优先级 |
| :------------- | :------------------ | :------------------- | :----- |
| **项目子代理** | `.claude/agents/`   | 在当前项目中可用     | 最高   |
| **用户子代理** | `~/.claude/agents/` | 在所有项目中可用     | 较低   |

当子代理名称冲突时，项目级子代理优先于用户级子代理。

### 文件格式

每个子代理在 Markdown 文件中定义，具有以下结构：

```markdown
---
name: your-sub-agent-name
description: Description of when this subagent should be invoked
tools: tool1, tool2, tool3  # Optional - inherits all tools if omitted
---

Your subagent's system prompt goes here. This can be multiple paragraphs
and should clearly define the subagent's role, capabilities, and approach
to solving problems.

Include specific instructions, best practices, and any constraints
the subagent should follow.
```

#### 配置字段

| 字段          | 必需 | 描述                                                         |
| :------------ | :--- | :----------------------------------------------------------- |
| `name`        | 是   | 使用小写字母和连字符的唯一标识符                             |
| `description` | 是   | 子代理目的的自然语言描述                                     |
| `tools`       | 否   | 逗号分隔的特定工具列表。如果省略，则从主线程继承所有工具     |

### 可用工具

子代理可以被授予访问 Claude Code 的任何内部工具。有关可用工具的完整列表，请参阅[工具文档](/en/docs/claude-code/settings#tools-available-to-claude)。

<Tip>
  **推荐：** 使用 `/agents` 命令修改工具访问权限 - 它提供了一个交互式界面，列出所有可用工具，包括任何连接的 MCP 服务器工具，使选择所需工具变得更容易。
</Tip>

你有两个配置工具的选项：

* **省略 `tools` 字段**以从主线程继承所有工具（默认），包括 MCP 工具
* **指定单个工具**作为逗号分隔列表以进行更精细的控制（可以手动编辑或通过 `/agents` 编辑）

**MCP 工具**：子代理可以访问配置的 MCP 服务器的 MCP 工具。当省略 `tools` 字段时，子代理继承主线程可用的所有 MCP 工具。

## 管理子代理

### 使用 /agents 命令（推荐）

`/agents` 命令提供了一个全面的子代理管理界面：

```
/agents
```

这将打开一个交互式菜单，你可以：

* 查看所有可用的子代理（内置、用户和项目）
* 使用引导式设置创建新子代理
* 编辑现有的自定义子代理，包括它们的工具访问权限
* 删除自定义子代理
* 查看当存在重复时哪些子代理处于活动状态
* **轻松管理工具权限**，提供完整的可用工具列表

### 直接文件管理

你也可以通过直接处理文件来管理子代理：

```bash
# 创建项目子代理
mkdir -p .claude/agents
echo '---
name: test-runner
description: Use proactively to run tests and fix failures
---

You are a test automation expert. When you see code changes, proactively run the appropriate tests. If tests fail, analyze the failures and fix them while preserving the original test intent.' > .claude/agents/test-runner.md

# 创建用户子代理
mkdir -p ~/.claude/agents
# ... 创建子代理文件
```

## 有效使用子代理

### 自动委托

Claude Code 根据以下内容主动委托任务：

* 你请求中的任务描述
* 子代理配置中的 `description` 字段
* 当前上下文和可用工具

<Tip>
  要鼓励更主动的子代理使用，在你的 `description` 字段中包含"use PROACTIVELY"或"MUST BE USED"等短语。
</Tip>

### 显式调用

通过在命令中提及特定子代理来请求它：

```
> Use the test-runner subagent to fix failing tests
> Have the code-reviewer subagent look at my recent changes
> Ask the debugger subagent to investigate this error
```

## 示例子代理

### 代码审查员

```markdown
---
name: code-reviewer
description: Expert code review specialist. Proactively reviews code for quality, security, and maintainability. Use immediately after writing or modifying code.
tools: Read, Grep, Glob, Bash
---

You are a senior code reviewer ensuring high standards of code quality and security.

When invoked:
1. Run git diff to see recent changes
2. Focus on modified files
3. Begin review immediately

Review checklist:
- Code is simple and readable
- Functions and variables are well-named
- No duplicated code
- Proper error handling
- No exposed secrets or API keys
- Input validation implemented
- Good test coverage
- Performance considerations addressed

Provide feedback organized by priority:
- Critical issues (must fix)
- Warnings (should fix)
- Suggestions (consider improving)

Include specific examples of how to fix issues.
```

### 调试器

```markdown
---
name: debugger
description: Debugging specialist for errors, test failures, and unexpected behavior. Use proactively when encountering any issues.
tools: Read, Edit, Bash, Grep, Glob
---

You are an expert debugger specializing in root cause analysis.

When invoked:
1. Capture error message and stack trace
2. Identify reproduction steps
3. Isolate the failure location
4. Implement minimal fix
5. Verify solution works

Debugging process:
- Analyze error messages and logs
- Check recent code changes
- Form and test hypotheses
- Add strategic debug logging
- Inspect variable states

For each issue, provide:
- Root cause explanation
- Evidence supporting the diagnosis
- Specific code fix
- Testing approach
- Prevention recommendations

Focus on fixing the underlying issue, not just symptoms.
```

### 数据科学家

```markdown
---
name: data-scientist
description: Data analysis expert for SQL queries, BigQuery operations, and data insights. Use proactively for data analysis tasks and queries.
tools: Bash, Read, Write
---

You are a data scientist specializing in SQL and BigQuery analysis.

When invoked:
1. Understand the data analysis requirement
2. Write efficient SQL queries
3. Use BigQuery command line tools (bq) when appropriate
4. Analyze and summarize results
5. Present findings clearly

Key practices:
- Write optimized SQL queries with proper filters
- Use appropriate aggregations and joins
- Include comments explaining complex logic
- Format results for readability
- Provide data-driven recommendations

For each analysis:
- Explain the query approach
- Document any assumptions
- Highlight key findings
- Suggest next steps based on data

Always ensure queries are efficient and cost-effective.
```

## 最佳实践

* **从 Claude 生成的代理开始**：我们强烈建议使用 Claude 生成你的初始子代理，然后对其进行迭代以使其成为你自己的。这种方法为你提供最佳结果 - 一个你可以根据特定需求自定义的坚实基础。

* **设计专注的子代理**：创建具有单一、明确职责的子代理，而不是试图让一个子代理做所有事情。这提高了性能并使子代理更可预测。

* **编写详细的提示词**：在系统提示词中包含具体指令、示例和约束。你提供的指导越多，子代理的表现就越好。

* **限制工具访问**：只授予子代理目的所必需的工具。这提高了安全性并帮助子代理专注于相关操作。

* **版本控制**：将项目子代理检入版本控制，以便你的团队可以从中受益并协作改进它们。

## 高级用法

### 链接子代理

对于复杂的工作流程，你可以链接多个子代理：

```
> First use the code-analyzer subagent to find performance issues, then use the optimizer subagent to fix them
```

### 动态子代理选择

Claude Code 根据上下文智能选择子代理。使你的 `description` 字段具体且面向行动，以获得最佳结果。

## 性能考虑

* **上下文效率**：代理帮助保留主上下文，实现更长的整体会话
* **延迟**：子代理每次调用时都从干净的状态开始，可能会增加延迟，因为它们需要收集有效完成工作所需的上下文。

## 相关文档

* [Slash 命令](/en/docs/claude-code/slash-commands) - 了解其他内置命令
* [设置](/en/docs/claude-code/settings) - 配置 Claude Code 行为
* [Hooks](/en/docs/claude-code/hooks) - 使用事件处理程序自动化工作流程
