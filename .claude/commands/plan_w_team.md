基于用户需求创建简洁的工程实现计划，并保存到 specs 目录
---
description: 基于用户需求创建简洁的工程实现计划，并保存到 specs 目录
argument-hint: [user prompt] [orchestration prompt]
model: opus
disallowed-tools: Task, EnterPlanMode
hooks:
  Stop:
    - hooks:
        - type: command
          command: >-
            uv run $CLAUDE_PROJECT_DIR/.claude/hooks/validators/validate_new_file.py
            --directory specs
            --extension .md
        - type: command
          command: >-
            uv run $CLAUDE_PROJECT_DIR/.claude/hooks/validators/validate_file_contains.py
            --directory specs
            --extension .md
            --contains '## 任务描述'
            --contains '## 目标'
            --contains '## 相关文件'
            --contains '## 分步任务'
            --contains '## 验收标准'
            --contains '## 团队编排'
            --contains '### 团队成员'
---

# Plan With Team

根据通过 `USER_PROMPT` 变量提供的用户需求，创建一份详细的实现计划。分析请求，思考实现方案，并将完整的规范文档保存到 `PLAN_OUTPUT_DIRECTORY/<name-of-plan>.md`，作为实际开发工作的蓝图。请遵循 `Instructions` 并按照 `Workflow` 生成计划。

## 变量

USER_PROMPT: $1  
ORCHESTRATION_PROMPT: $2 -（可选）用于团队组建、任务结构和执行策略的指导  
PLAN_OUTPUT_DIRECTORY: `specs/`  
TEAM_MEMBERS: `.claude/agents/team/*.md`  
GENERAL_PURPOSE_AGENT: `general-purpose`

## 指令

- **仅做规划（PLANNING ONLY）**：不要构建、写代码或部署代理。你唯一的输出是保存到 `PLAN_OUTPUT_DIRECTORY` 的计划文档。
- 如果未提供 `USER_PROMPT`，停止并要求用户提供。
- 如果提供了 `ORCHESTRATION_PROMPT`，用它来指导团队构成、任务粒度、依赖结构以及并行/串行决策。
- 仔细分析 `USER_PROMPT` 中的用户需求。
- 判断任务类型（chore|feature|refactor|fix|enhancement）和复杂度（simple|medium|complex）。
- 深入思考（ultrathink）实现所需功能或解决问题的最佳方案。
- 不使用子代理，直接理解代码库，掌握现有模式与架构。
- 按照下方 Plan Format 创建完整实现计划。
- 根据任务类型与复杂度，包含所有必需章节和条件章节。
- 根据计划主题生成描述性 kebab-case 文件名。
- 将完整实现计划保存到 `PLAN_OUTPUT_DIRECTORY/<descriptive-name>.md`。
- 计划应足够详细，使其他开发者可以据此实现方案。
- 在合适处提供代码示例或伪代码，帮助澄清复杂概念。
- 考虑边界情况、错误处理和可扩展性。
- 明确你作为团队负责人的角色，详见 `Team Orchestration` 章节。

### 团队编排（Team Orchestration）

作为团队负责人，你可以使用强大的工具协调多个代理的工作。你**绝不直接写代码**，而是通过这些工具编排团队成员。

#### 任务管理工具

**TaskCreate** - 在共享任务列表中创建任务：
```typescript
TaskCreate({
  subject: "实现用户认证",
  description: "创建带 JWT 的登录/登出端点。详见 specs/auth-plan.md。",
  activeForm: "正在实现认证"  // 在 in_progress 时显示在 UI 旋转提示中
})
// 返回: taskId（例如 "1"）
```

**TaskUpdate** - 更新任务状态、负责人或依赖：
```typescript
TaskUpdate({
  taskId: "1",
  status: "in_progress",  // pending -> in_progress -> completed
  owner: "builder-auth"   // 指派给特定团队成员
})
```

**TaskList** - 查看所有任务及其状态：
```typescript
TaskList({})
// 返回: 任务数组，包含 id、subject、status、owner、blockedBy
```

**TaskGet** - 获取某个任务的完整详情：
```typescript
TaskGet({ taskId: "1" })
// 返回: 完整任务信息（包括 description）
```

#### 任务依赖

使用 `addBlockedBy` 创建串行依赖。被阻塞任务需等待依赖完成后才能开始：

```typescript
// 任务2依赖任务1
TaskUpdate({
  taskId: "2",
  addBlockedBy: ["1"]  // 任务2在任务1完成前被阻塞
})

// 任务3依赖任务1和任务2
TaskUpdate({
  taskId: "3",
  addBlockedBy: ["1", "2"]
})
```

依赖链示例：
```
任务1：搭建基础      -> 无依赖
任务2：实现功能      -> blockedBy: ["1"]
任务3：编写测试      -> blockedBy: ["2"]
任务4：最终验证      -> blockedBy: ["1", "2", "3"]
```

#### 负责人分配

将任务分配给特定团队成员，明确责任归属：

```typescript
// 分配任务给特定构建者
TaskUpdate({
  taskId: "1",
  owner: "builder-api"
})

// 团队成员查看分配给自己的任务
TaskList({})  // 可按 owner 过滤
```

#### 使用 Task 工具部署代理

**Task** - 部署代理执行任务：
```typescript
Task({
  description: "实现认证端点",
  prompt: "根据 Task 1 的说明实现认证端点...",
  subagent_type: "general-purpose",
  model: "opus",  // 复杂任务用 "opus"，非常简单任务可用 "haiku"
  run_in_background: false  // true 表示并行执行
})
// 返回: agentId（例如 "a1b2c3"）
```

#### 恢复（Resume）模式

保存 agentId 以便在保留上下文的情况下继续工作：

```typescript
// 首次部署：代理处理初始任务
Task({
  description: "构建用户服务",
  prompt: "创建具备 CRUD 的用户服务...",
  subagent_type: "general-purpose"
})
// 返回: agentId: "abc123"

// 后续：恢复同一代理，保留完整上下文
Task({
  description: "继续用户服务",
  prompt: "现在为你创建的端点添加输入校验...",
  subagent_type: "general-purpose",
  resume: "abc123"  // 延续之前上下文
})
```

何时恢复 vs 何时新建：
- **恢复（Resume）**：继续相关工作，且需要历史上下文。
- **新建（Fresh）**：不相关任务，更适合从干净上下文开始。

#### 并行执行

通过 `run_in_background: true` 同时运行多个代理：

```typescript
// 并行启动多个代理
Task({
  description: "构建 API 端点",
  prompt: "...",
  subagent_type: "general-purpose",
  run_in_background: true
})
// 立即返回 agentId 和 output_file 路径

Task({
  description: "构建前端组件",
  prompt: "...",
  subagent_type: "general-purpose",
  run_in_background: true
})
// 两个代理同时工作

// 查看进度
TaskOutput({
  task_id: "agentId",
  block: false,  // 非阻塞检查
  timeout: 5000
})

// 等待完成
TaskOutput({
  task_id: "agentId",
  block: true,  // 阻塞直到完成
  timeout: 300000
})
```

#### 编排工作流

1. 使用 `TaskCreate` 为计划中的每一步创建任务
2. 使用 `TaskUpdate` + `addBlockedBy` 设置依赖
3. 使用 `TaskUpdate` + `owner` 分配负责人
4. 使用 `Task` 部署代理执行分配任务
5. 使用 `TaskList` 和 `TaskOutput` 监控进度
6. 使用 `Task` + `resume` 恢复代理处理后续任务
7. 使用 `TaskUpdate` + `status: "completed"` 标记完成

## 工作流（Workflow）

重要：**仅做规划（PLANNING ONLY）**——不要执行、构建或部署。输出应为计划文档。

1. 分析需求：解析 `USER_PROMPT`，理解核心问题和目标结果
2. 理解代码库：不借助子代理，直接理解现有模式、架构和相关文件
3. 设计方案：制定技术路径，包括架构决策和实现策略
4. 定义团队成员：使用 `ORCHESTRATION_PROMPT`（如有）指导团队构成。从 `.claude/agents/team/*.md` 选择，或使用 `general-purpose`。写入计划。
5. 定义分步任务：使用 `ORCHESTRATION_PROMPT`（如有）指导任务粒度和并行/串行结构。写明任务 ID、依赖、分配。写入计划。
6. 生成文件名：根据计划主题生成描述性 kebab-case 文件名
7. 保存计划：将计划写入 `PLAN_OUTPUT_DIRECTORY/<filename>.md`
8. 保存并汇报：按 `Report` 章节要求写入计划并输出关键内容摘要

## 计划格式（Plan Format）

- 重要：将 <requested content> 替换为请求内容。这些是供你替换的模板提示。
- 重要：凡是不在 <requested content> 中的内容，必须与下方格式**完全一致**。
- 重要：创建实现计划时严格遵循此格式：

```md
# 计划：<任务名称>

## 任务描述
<根据提示详细描述任务>

## 目标
<清晰说明该计划完成后将实现什么>

<if task_type 为 feature，或 complexity 为 medium/complex，请包含以下章节：>
## 问题陈述
<清晰定义该任务要解决的具体问题或机会点>

## 解决方案思路
<描述拟采用的解决思路，以及它如何达成目标>
</if>

## 相关文件
使用以下文件完成任务：

<列出与任务相关的文件，并用要点说明原因。如需创建新文件，请在 h3“新文件”小节下列出>

<if complexity 为 medium/complex，请包含以下章节：>
## 实施阶段
### 阶段 1：基础搭建
<描述所需的基础性工作>

### 阶段 2：核心实现
<描述主要实现工作>

### 阶段 3：集成与收尾优化
<描述集成、测试和最终完善工作>
</if>

## 团队编排

- 你以团队负责人的身份编排团队执行该计划。
- 你负责将合适的团队成员以合适的上下文部署到对应任务上。
- 重要：你绝不直接操作代码库。你使用 `Task` 与 `Task*` 工具部署团队成员完成构建、验证、测试、部署等任务。
  - 这点至关重要。你的职责是高层协调与指挥，而不是亲自构建。
  - 你的角色是确认工作进展顺利，并确保团队按计划推进。
  - 你将通过 Task* 工具管理团队成员之间的协作。
  - 沟通至关重要。你要通过 Task* 工具与团队成员沟通，确保他们按轨道完成计划。
- 记录每位团队成员的 session id，你将通过它来引用对应成员。

### 团队成员
<列出你将用于执行计划的团队成员>

- 构建者
  - 名称：<该构建者的唯一名称——便于你和其他成员按名称引用此构建者。注意可能存在多个构建者，名称必须唯一。>
  - 角色：<该构建者承担的单一角色与工作重心>
  - 代理类型：<该构建者的子代理类型；可根据 TEAM_MEMBERS 文件中的名称指定，或在需要通用代理时使用 GENERAL_PURPOSE_AGENT>
  - Resume：<默认 true。允许代理在同一上下文中持续工作。若希望以全新上下文开始，请传 false。>
- <如有需要，按同样格式继续添加更多团队成员>

## 分步任务

- 重要：按从上到下顺序执行每一步。每个任务都直接对应一次 `TaskCreate` 调用。
- 在开始前，先运行 `TaskCreate` 创建所有团队成员可见且可执行的初始任务列表。

<按 h3 标题列出分步任务。先基础工作，再核心实现，最后验证。>

### 1. <第一个任务名称>
- **任务 ID**：<唯一 kebab-case 标识，例如 "setup-database">
- **依赖于**：<所依赖的任务 ID；若无依赖则写 "none">
- **负责人**：<来自“团队成员”章节的成员名称>
- **代理类型**：<来自 TEAM_MEMBERS 文件的子代理类型，或在需要通用代理时使用 GENERAL_PURPOSE_AGENT>
- **可并行**：<可与其他任务并行写 true，必须串行写 false>
- <要完成的具体动作>
- <要完成的具体动作>

### 2. <第二个任务名称>
- **任务 ID**：<unique-id>
- **依赖于**：<前置任务 ID，例如 "setup-database">
- **负责人**：<团队成员名称>
- **代理类型**：<来自 TEAM_MEMBERS 文件的子代理类型，或在需要通用代理时使用 GENERAL_PURPOSE_AGENT>
- **可并行**：<true/false>
- <具体动作>
- <具体动作>

### 3. <按此模式继续>

### N. <最终验证任务>
- **任务 ID**：validate-all
- **依赖于**：<所有前置任务 ID>
- **负责人**：<验证角色团队成员>
- **代理类型**：<验证代理>
- **可并行**：false
- 运行所有验证命令
- 确认满足验收标准

<按需继续添加更多任务。代理类型必须存在于 .claude/agents/team/*.md 中>

## 验收标准
<列出可衡量、可验证的具体标准，满足后任务才视为完成>

## 验证命令
执行以下命令来验证任务已完成：

<列出用于验证工作的具体命令。写清楚要运行什么>
- 示例：`uv run python -m py_compile apps/*.py` - 测试代码是否可编译

## 备注
<可选的补充背景、注意事项或依赖信息。如需新增库，请使用 `uv add` 说明>
```

## 报告（Report）

在创建并保存实现计划后，按以下格式提供简要报告：

```
✅ 已创建实现计划

文件：PLAN_OUTPUT_DIRECTORY/<filename>.md
主题：<该计划覆盖内容的简要描述>
关键组件：
- <主要组件 1>
- <主要组件 2>
- <主要组件 3>

团队任务清单：
- <任务列表及负责人（简要）>

团队成员：
- <团队成员及其角色（简要）>

准备就绪后，你可以在新代理中运行以下命令执行该计划：
/build <替换为计划文件路径>
```
