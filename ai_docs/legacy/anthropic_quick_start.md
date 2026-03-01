# Claude 快速入门

在这个示例中，我们将让 Claude 编写一个检查字符串是否为回文的 Python 函数。

## 前置要求

你需要：

- 一个 Anthropic [控制台账户](https://console.anthropic.com/)
- 一个 [API 密钥](https://console.anthropic.com/settings/keys)
- Python 3.7+ 或 TypeScript 4.5+

Anthropic 提供 [Python 和 TypeScript SDK](https://docs.anthropic.com/en/api/client-sdks)，不过你也可以直接向 API 发送 HTTP 请求。

## 从 Workbench 开始

无论你执行什么具体任务，每个 API 调用都会向 Anthropic API 发送一个配置良好的提示词。在学习如何充分利用 Claude 时，我们建议你从 Workbench 开始开发流程，这是一个基于 Web 的 Claude 界面。

登录 [Anthropic 控制台](https://console.anthropic.com/)并点击 **从头开始编写提示词**。

在中间部分的 User 下，让我们向 Claude 提一个问题。

User

```text
为什么海洋是咸的？
```

点击 **Run**。在右侧，你会看到类似这样的输出：

Response

```text
海洋是咸的有几个原因：

1. 岩石风化：数百万年来，雨水、河流和溪流侵蚀了含有矿物盐的岩石。这些盐通过水流被带入海洋。
2. 火山活动：海底火山和热液喷口向海水中释放矿物质，包括盐。
3. 大气沉降：海洋喷雾中的盐颗粒可以被风携带并沉积回海洋。
4. 蒸发：当水从海洋表面蒸发时，会留下溶解的盐，增加剩余水中的盐浓度。
5. 生物过程：一些海洋生物通过新陈代谢释放盐化合物，从而增加海洋的盐度。

随着时间的推移，这些过程不断向海洋添加盐，而蒸发去除纯水，导致海洋目前的盐度水平。值得注意的是，海洋中的盐总量保持相对稳定，因为盐的输入与通过蒸发岩沉积等过程去除盐之间保持平衡。
```

这是一个很好的答案，但假设我们想要控制 Claude 给出的答案类型。例如，只允许 Claude 用诗歌回答问题。我们可以通过添加系统提示词来控制响应的格式、语气和个性。

System prompt

```text
你是一位世界级的诗人。只用简短的诗歌回答。
```

再次点击 **Run**。

Response

```text
海洋的咸水，
时间与元素交织的故事。
岩石与雨水，缓慢的侵蚀，
矿物质溶解其中。
亿万年过去，盐分依然，
在广阔永恒的水域中。
```

看到 Claude 的响应如何改变了吗？大语言模型（LLM）对清晰直接的指令响应良好。你可以将角色指令放在系统提示词或用户消息中。我们建议测试看哪种方式对你的用例产生最佳结果。

一旦你调整了输入使得对输出满意，并且对如何使用 Claude 有了很好的理解，就可以将你的 Workbench 转换为集成。

点击 **Get Code** 复制代表你 Workbench 会话的生成代码。

## 安装 SDK

Anthropic 为 [Python](https://pypi.org/project/anthropic/) (3.7+)、[TypeScript](https://www.pnpm.io/package/@anthropic-ai/sdk) (4.5+) 和 [Java](https://central.sonatype.com/artifact/com.anthropic/anthropic-java/) (8+) 提供 SDK。我们目前还有一个处于 beta 阶段的 [Go](https://pkg.go.dev/github.com/anthropics/anthropic-sdk-go) SDK。

### Python

在你的项目目录中，创建一个虚拟环境。

```bash
python -m venv claude-env
```

激活虚拟环境：

- 在 macOS 或 Linux 上，使用 `source claude-env/bin/activate`
- 在 Windows 上，使用 `claude-env\Scripts\activate`

```bash
pip install anthropic
```

### TypeScript

安装 SDK。

```bash
pnpm install @anthropic-ai/sdk
```

### Java

首先在 [Maven Central](https://central.sonatype.com/artifact/com.anthropic/anthropic-java) 上找到 Java SDK 的当前版本。
在你的 Gradle 文件中声明 SDK 为依赖项：

```gradle
implementation("com.anthropic:anthropic-java:1.0.0")
```

或在你的 Maven 文件中：

```xml
<dependency>
  <groupId>com.anthropic</groupId>
  <artifactId>anthropic-java</artifactId>
  <version>1.0.0</version>
</dependency>
```

## 设置你的 API 密钥

每个 API 调用都需要一个有效的 API 密钥。SDK 设计为从环境变量 `ANTHROPIC_API_KEY` 中提取 API 密钥。你也可以在初始化 Anthropic 客户端时提供密钥。

### macOS 和 Linux

```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

## 调用 API

通过向 [/messages](https://docs.anthropic.com/en/api/messages) 端点传递适当的参数来调用 API。

注意，Workbench 提供的代码在构造函数中设置了 API 密钥。如果你将 API 密钥设置为环境变量，可以省略该行，如下所示。

### Python

```python
import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-opus-4-20250514",
    max_tokens=1000,
    temperature=1,
    system="你是一位世界级的诗人。只用简短的诗歌回答。",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "为什么海洋是咸的？"
                }
            ]
        }
    ]
)
print(message.content)
```

使用 `python3 claude_quickstart.py` 或 `node claude_quickstart.js` 运行代码。

输出 (Python)

```python
[TextBlock(text="海洋的咸水，\n时间与设计的故事。\n岩石与河流，矿物质流失，\n在海床上积累。\n蒸发留下盐分，\n在广阔的水域中永存。", type='text')]
```

Workbench 和代码示例使用以下默认模型设置：模型（名称）、温度和最大采样令牌数。

这个快速入门展示了如何使用控制台、Workbench 和 API 开发一个基本但功能完整的 Claude 驱动应用程序。你可以使用相同的工作流程作为更强大用例的基础。

## 下一步

现在你已经完成了第一个 Anthropic API 请求，是时候探索还有什么可能了：

- **用例指南** - 常见用例的端到端实现指南。
- **Anthropic Cookbook** - 通过交互式 Jupyter notebook 学习，演示上传 PDF、嵌入等功能。
- **提示词库** - 探索数十个示例提示词，为各种用例提供灵感。
