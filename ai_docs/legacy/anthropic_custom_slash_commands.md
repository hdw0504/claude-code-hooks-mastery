# Slash 命令

> 在交互式会话中使用 slash 命令控制 Claude 的行为。

## 内置 slash 命令

| 命令                      | 用途                                                                 |
| :------------------------ | :------------------------------------------------------------------- |
| `/add-dir`                | 添加额外的工作目录                                                   |
| `/agents`                 | 管理用于专门任务的自定义 AI 子代理                                   |
| `/bug`                    | 报告错误（将对话发送给 Anthropic）                                   |
| `/clear`                  | 清除对话历史                                                         |
| `/compact [instructions]` | 压缩对话，可选聚焦指令                                               |
| `/config`                 | 查看/修改配置                                                        |
| `/cost`                   | 显示令牌使用统计                                                     |
| `/doctor`                 | 检查你的 Claude Code 安装健康状况                                    |
| `/help`                   | 获取使用帮助                                                         |
| `/init`                   | 使用 CLAUDE.md 指南初始化项目                                        |
| `/login`                  | 切换 Anthropic 账户                                                  |
| `/logout`                 | 从你的 Anthropic 账户登出                                            |
| `/mcp`                    | 管理 MCP 服务器连接和 OAuth 认证                                     |
| `/memory`                 | 编辑 CLAUDE.md 记忆文件                                              |
| `/model`                  | 选择或更改 AI 模型                                                   |
| `/permissions`            | 查看或更新[权限](/en/docs/claude-code/iam#configuring-permissions)  |
| `/pr_comments`            | 查看拉取请求评论                                                     |
| `/review`                 | 请求代码审查                                                         |
| `/status`                 | 查看账户和系统状态                                                   |
| `/terminal-setup`         | 安装 Shift+Enter 键绑定用于换行（仅限 iTerm2 和 VSCode）            |
| `/vim`                    | 进入 vim 模式以交替插入和命令模式                                    |

## 自定义 slash 命令

自定义 slash 命令允许你将常用提示词定义为 Markdown 文件，Claude Code 可以执行这些文件。命令按作用域（项目特定或个人）组织，并通过目录结构支持命名空间。

### 语法

```
/<command-name> [arguments]
```

#### 参数

| 参数             | 描述                                                   |
| :--------------- | :----------------------------------------------------- |
| `<command-name>` | 从 Markdown 文件名派生的名称（不含 `.md` 扩展名）     |
| `[arguments]`    | 传递给命令的可选参数                                   |

### 命令类型

#### 项目命令

存储在你的仓库中并与团队共享的命令。在 `/help` 中列出时，这些命令在描述后显示"(project)"。

**位置**: `.claude/commands/`

在以下示例中，我们创建 `/optimize` 命令：

```bash
# 创建项目命令
mkdir -p .claude/commands
echo "Analyze this code for performance issues and suggest optimizations:" > .claude/commands/optimize.md
```

#### 个人命令

在你所有项目中可用的命令。在 `/help` 中列出时，这些命令在描述后显示"(user)"。

**位置**: `~/.claude/commands/`

在以下示例中，我们创建 `/security-review` 命令：

```bash
# 创建个人命令
mkdir -p ~/.claude/commands
echo "Review this code for security vulnerabilities:" > ~/.claude/commands/security-review.md
```

### 功能特性

#### 命名空间

在子目录中组织命令。子目录用于组织并出现在命令描述中，但它们不影响命令名称本身。描述将显示命令来自项目目录（`.claude/commands`）还是用户级目录（`~/.claude/commands`），以及子目录名称。

不支持用户级和项目级命令之间的冲突。否则，具有相同基本文件名的多个命令可以共存。

例如，位于 `.claude/commands/frontend/component.md` 的文件创建命令 `/component`，描述显示"(project:frontend)"。
同时，位于 `~/.claude/commands/component.md` 的文件创建命令 `/component`，描述显示"(user)"。

#### 参数

使用 `$ARGUMENTS` 占位符向命令传递动态值。

例如：

```bash
# 命令定义
echo 'Fix issue #$ARGUMENTS following our coding standards' > .claude/commands/fix-issue.md

# 使用
> /fix-issue 123
```

#### Bash 命令执行

使用 `!` 前缀在 slash 命令运行前执行 bash 命令。输出包含在命令上下文中。你*必须*在 `allowed-tools` 中包含 `Bash` 工具，但你可以选择允许的特定 bash 命令。

例如：

```markdown
---
allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*)
description: Create a git commit
---

## Context

- Current git status: !`git status`
- Current git diff (staged and unstaged changes): !`git diff HEAD`
- Current branch: !`git branch --show-current`
- Recent commits: !`git log --oneline -10`

## Your task

Based on the above changes, create a single git commit.
```

#### 文件引用

使用 `@` 前缀在命令中包含文件内容以[引用文件](/en/docs/claude-code/common-workflows#reference-files-and-directories)。

例如：

```markdown
# 引用特定文件

Review the implementation in @src/utils/helpers.js

# 引用多个文件

Compare @src/old-version.js with @src/new-version.js
```

#### 思考模式

Slash 命令可以通过包含[扩展思考关键词](/en/docs/claude-code/common-workflows#use-extended-thinking)来触发扩展思考。

### Frontmatter

命令文件支持 frontmatter，用于指定关于命令的元数据：

| Frontmatter     | 用途                                                                                                                                | 默认值             |
| :-------------- | :---------------------------------------------------------------------------------------------------------------------------------- | :----------------- |
| `allowed-tools` | 命令可以使用的工具列表                                                                                                              | 从对话继承         |
| `argument-hint` | slash 命令期望的参数。示例：`argument-hint: add [tagId] \| remove [tagId] \| list`。此提示在自动完成 slash 命令时显示给用户。    | 无                 |
| `description`   | 命令的简要描述                                                                                                                      | 使用提示词的第一行 |
| `model`         | 特定模型字符串（参见[模型概述](/en/docs/about-claude/models/overview)）                                                            | 从对话继承         |

例如：

```markdown
---
allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*)
argument-hint: [message]
description: Create a git commit
model: claude-3-5-haiku-20241022
---

An example command
```

## MCP slash 命令

MCP 服务器可以将提示词公开为 slash 命令，这些命令在 Claude Code 中可用。这些命令从连接的 MCP 服务器动态发现。

### 命令格式

MCP 命令遵循以下模式：

```
/mcp__<server-name>__<prompt-name> [arguments]
```

### 功能特性

#### 动态发现

MCP 命令在以下情况下自动可用：

* MCP 服务器已连接并处于活动状态
* 服务器通过 MCP 协议公开提示词
* 在连接期间成功检索到提示词

#### 参数

MCP 提示词可以接受服务器定义的参数：

```
# 不带参数
> /mcp__github__list_prs

# 带参数
> /mcp__github__pr_review 456
> /mcp__jira__create_issue "Bug title" high
```

#### 命名约定

* 服务器和提示词名称被规范化
* 空格和特殊字符变为下划线
* 名称小写以保持一致性

### 管理 MCP 连接

使用 `/mcp` 命令来：

* 查看所有配置的 MCP 服务器
* 检查连接状态
* 使用启用 OAuth 的服务器进行身份验证
* 清除身份验证令牌
* 查看每个服务器的可用工具和提示词

## 另请参阅

* [交互模式](/en/docs/claude-code/interactive-mode) - 快捷键、输入模式和交互功能
* [CLI 参考](/en/docs/claude-code/cli-reference) - 命令行标志和选项
* [设置](/en/docs/claude-code/settings) - 配置选项
* [记忆管理](/en/docs/claude-code/memory) - 跨会话管理 Claude 的记忆
