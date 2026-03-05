按计划实施
---
description: 按计划实施
argument-hint: [path-to-plan]
---

# 构建（Build）

按照 `Workflow` 执行 `PATH_TO_PLAN` 中的计划，并在完成后按 `Report` 要求汇报结果。

## Variables

PATH_TO_PLAN: $ARGUMENTS

## Workflow

- 如果未提供 `PATH_TO_PLAN`，立即停止并要求用户提供（AskUserQuestion）。
- 读取并执行 `PATH_TO_PLAN` 中的计划。深入思考计划内容，并将其实现到代码库中。

## Report

- 输出计划中的 `## Report` 章节内容。
