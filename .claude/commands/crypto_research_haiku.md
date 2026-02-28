---
allowed-tools: Bash(date:*), Bash(mkdir:*), Task, Write
argument-hint: [crypto_ticker_symbol]
description: 使用 haiku 代理执行轻量级加密货币研究
---

# 加密研究 Haiku 命令（Crypto Research Haiku Command）

并行调用仅 haiku 版本的加密分析代理，执行轻量级加密货币研究。

## Variables

- **TICKER**：$ARGUMENTS
  - 要分析的加密货币代码（例如 BTC、ETH、SOL）
  - 使用方：`crypto-coin-analyzer-haiku` 代理

## Agents

### 全部 Haiku 代理
- @agent-crypto-market-agent-haiku
- @agent-crypto-coin-analyzer-haiku（分析 TICKER）
- @agent-macro-crypto-correlation-scanner-haiku
- @agent-crypto-investment-plays-haiku

## Execution Instructions

1. 运行 `date +"%Y-%m-%d_%H-%M-%S"` 获取可读时间戳（例如 `2025-01-08_14-30-45`）
2. 创建基础输出目录：`outputs/<timestamp>/haiku/`
3. 将 TICKER 设置为目标币种（例如 BTC、ETH、SOL）
4. 并行调用上述全部 4 个 haiku 代理
5. 币种分析代理（`crypto-coin-analyzer-haiku`）接收 TICKER 参数进行定向分析
6. 每个代理根据其专用提示词执行分析
7. 重要：将每个代理的完整、未经修改输出写入其指定文件
8. 按以下目录结构写入输出：
   - `outputs/<timestamp>/haiku/crypto_market/crypto-market-agent-haiku.md`：市场代理
   - `outputs/<timestamp>/haiku/crypto_analysis/crypto-coin-analyzer-haiku.md`：币种分析代理
   - `outputs/<timestamp>/haiku/crypto_macro/macro-crypto-correlation-scanner-haiku.md`：宏观相关性代理
   - `outputs/<timestamp>/haiku/crypto_plays/crypto-investment-plays-haiku.md`：投资策略代理

## Output Format

重要：将每个代理的完整响应原样写入对应文件，禁止任何修改、总结或改写。必须保留每个代理返回的原始内容。

每个代理输出都写入其对应文件。目录结构示例：

```
outputs/
└── 2025-01-08_14-30-45/    # 示例时间戳
    └── haiku/
        ├── crypto_market/
        │   └── crypto-market-agent-haiku.md
        ├── crypto_analysis/
        │   └── crypto-coin-analyzer-haiku.md
        ├── crypto_macro/
        │   └── macro-crypto-correlation-scanner-haiku.md
        └── crypto_plays/
            └── crypto-investment-plays-haiku.md
```

## Report
全部代理完成后：根据各自输出文件是否存在，汇报 `outputs/<timestamp>/haiku/` 目录路径以及成功数/总代理数。
