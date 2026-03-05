在不改动代码的前提下，回答关于项目结构和文档的问题
---
allowed-tools: Bash(git ls-files:*), Read
description: 在不改动代码的前提下，回答关于项目结构和文档的问题
---

# 问答（Question）

通过分析项目结构与文档来回答用户问题。该提示词用于信息解答，不进行任何代码修改。

## Instructions

- **重要：本任务仅用于问答，禁止写入、编辑或创建任何文件**
- **重要：聚焦于理解并解释现有代码和项目结构**
- **重要：基于项目分析提供清晰、信息充分的回答**
- **重要：如果问题需要代码变更，仅做概念性说明，不要实现**

## Execute

- 运行 `git ls-files` 以了解项目结构

## Read

- 阅读 `README.md` 以获取项目概览与文档说明

## Analysis Approach

- 基于 `git ls-files` 审视项目结构
- 从 `README` 理解项目目标
- 将问题映射到项目中相关部分
- 基于分析提供完整回答

## Response Format

- 对问题的直接回答
- 来自项目结构的支撑证据
- 对相关文档的引用
- 适用时给出概念性说明

## Question

$ARGUMENTS
