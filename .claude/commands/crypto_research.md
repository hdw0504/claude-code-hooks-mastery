---
allowed-tools: Bash(date:*), Bash(mkdir:*), Task, Write
argument-hint: [crypto_ticker_symbol]
description: 使用全部加密代理执行全面的加密货币研究
---

# 加密研究命令（Crypto Research Command）

深入思考，并通过并行调用全部加密分析代理来执行全面的加密货币研究。

## Variables

- **TICKER**：$ARGUMENTS；若未指定则默认 "BTC"
  - 要分析的加密货币代码（例如 BTC、ETH、SOL）
  - 使用方：crypto-coin-analyzer 系列代理

## Agent Groups

### 市场数据代理
- @agent-crypto-market-agent-haiku
- @agent-crypto-market-agent-sonnet
- @agent-crypto-market-agent-opus

### 币种分析代理
- @agent-crypto-coin-analyzer-haiku（分析 TICKER）
- @agent-crypto-coin-analyzer-sonnet（分析 TICKER）
- @agent-crypto-coin-analyzer-opus（分析 TICKER）

### 宏观相关性代理
- @agent-macro-crypto-correlation-scanner-haiku
- @agent-macro-crypto-correlation-scanner-sonnet
- @agent-macro-crypto-correlation-scanner-opus

### 投资策略代理
- @agent-crypto-investment-plays-haiku
- @agent-crypto-investment-plays-sonnet
- @agent-crypto-investment-plays-opus

## Execution Instructions

1. 运行 `date +"%Y-%m-%d_%H-%M-%S"` 获取可读时间戳（例如 `2025-01-08_14-30-45`）
2. 创建基础输出目录：`outputs/<timestamp>/`
3. 将 TICKER 设置为目标币种（例如 BTC、ETH、SOL）
4. 并行调用上述全部 12 个代理
5. 币种分析代理（`crypto-coin-analyzer-haiku`、`crypto-coin-analyzer-sonnet`、`crypto-coin-analyzer-opus`）接收 TICKER 参数进行定向分析
6. 每个代理根据其专用提示词执行分析
7. 重要：将每个代理的完整、未经修改输出写入其指定文件
8. 按以下目录结构写入输出：
   - `outputs/<timestamp>/crypto_market/<agent-name>.md`：市场代理
   - `outputs/<timestamp>/crypto_analysis/<agent-name>.md`：币种分析代理
   - `outputs/<timestamp>/crypto_macro/<agent-name>.md`：宏观相关性代理
   - `outputs/<timestamp>/crypto_plays/<agent-name>.md`：投资策略代理

## Output Format

重要：将每个代理的完整响应原样写入对应文件，禁止任何修改、总结或改写。必须保留每个代理返回的原始内容。

每个代理输出都写入其对应文件。目录结构示例：

```
outputs/
└── 2025-01-08_14-30-45/    # 示例时间戳
    ├── crypto_market/
    │   ├── crypto-market-agent-haiku.md
    │   ├── crypto-market-agent-sonnet.md
    │   └── crypto-market-agent-opus.md
    ├── crypto_analysis/
    │   ├── crypto-coin-analyzer-haiku.md
    │   ├── crypto-coin-analyzer-sonnet.md
    │   └── crypto-coin-analyzer-opus.md
    ├── crypto_macro/
    │   ├── macro-crypto-correlation-scanner-haiku.md
    │   ├── macro-crypto-correlation-scanner-sonnet.md
    │   └── macro-crypto-correlation-scanner-opus.md
    └── crypto_plays/
        ├── crypto-investment-plays-haiku.md
        ├── crypto-investment-plays-sonnet.md
        └── crypto-investment-plays-opus.md
```

## Report
全部代理完成后：根据各自输出文件是否存在，汇报 `outputs/<timestamp>/` 目录路径以及成功数/总代理数。
