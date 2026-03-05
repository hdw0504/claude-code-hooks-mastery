通过分析代码库结构和 README，为新代理会话加载上下文
---
allowed-tools: Bash, Read
description: 通过分析代码库结构和 README，为新代理会话加载上下文
---

# 预热（Prime）

该命令通过检查代码库结构并阅读项目 README，为新代理会话加载关键上下文。

## Instructions
- 运行 `git ls-files` 以了解代码库结构和文件组织
- 阅读 `README.md` 以了解项目目标、安装/配置说明和关键信息
- 基于收集到的上下文，提供项目的简要概览

## Context
- 代码库结构（git 可访问）：!`git ls-files`
- 代码库结构（完整树）：!`eza . --tree`
- 项目 README：@README.md
- 文档：
  - @ai_docs/cc_hooks_docs.md
  - @ai_docs/uv-single-file-scripts.md

完成后运行 tts summary agent，并告知用户你已准备好开始构建。
