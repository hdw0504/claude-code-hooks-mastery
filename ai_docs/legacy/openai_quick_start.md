# 开发者快速入门

使用 OpenAI API 迈出第一步。

OpenAI API 为文本生成、自然语言处理、计算机视觉等提供了一个简单的接口，可以访问最先进的 AI [模型](https://platform.openai.com/docs/models)。这个示例从提示词生成[文本输出](https://platform.openai.com/docs/guides/text)，就像你使用 [ChatGPT](https://chatgpt.com/) 一样。

## 从模型生成文本

### JavaScript

```javascript
import OpenAI from "openai";
const client = new OpenAI();

const response = await client.responses.create({
    model: "gpt-4.1",
    input: "Write a one-sentence bedtime story about a unicorn."
});

console.log(response.output_text);
```

### Python

```python
from openai import OpenAI
client = OpenAI()

response = client.responses.create(
    model="gpt-4.1",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)
```

### cURL

```bash
curl "https://api.openai.com/v1/responses" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $OPENAI_API_KEY" \
    -d '{
        "model": "gpt-4.1",
        "input": "Write a one-sentence bedtime story about a unicorn."
    }'
```

### 模型响应的数据保留

响应对象默认保存 30 天。可以在仪表板的[日志](https://platform.openai.com/logs?api=responses)页面查看，或通过 API [检索](https://platform.openai.com/docs/api-reference/responses/get)。你可以在创建响应时将 `store` 设置为 `false` 来禁用此行为。

OpenAI 不会在未经你明确同意的情况下使用通过 API 发送的数据来训练我们的模型——[了解更多](https://platform.openai.com/docs/guides/your-data)。

## 分析图像输入

你也可以向模型提供图像输入。使用[计算机视觉](https://platform.openai.com/docs/guides/images)扫描收据、分析截图或在现实世界中查找对象。

### 分析图像内容

#### JavaScript

```javascript
import OpenAI from "openai";
const client = new OpenAI();

const response = await client.responses.create({
    model: "gpt-4.1",
    input: [
        { role: "user", content: "What two teams are playing in this photo?" },
        {
            role: "user",
            content: [
                {
                    type: "input_image",
                    image_url: "https://upload.wikimedia.org/wikipedia/commons/3/3b/LeBron_James_Layup_%28Cleveland_vs_Brooklyn_2018%29.jpg",
                }
            ],
        },
    ],
});

console.log(response.output_text);
```

#### Python

```python
from openai import OpenAI
client = OpenAI()

response = client.responses.create(
    model="gpt-4.1",
    input=[
        {"role": "user", "content": "what teams are playing in this image?"},
        {
            "role": "user",
            "content": [
                {
                    "type": "input_image",
                    "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/3b/LeBron_James_Layup_%28Cleveland_vs_Brooklyn_2018%29.jpg"
                }
            ]
        }
    ]
)

print(response.output_text)
```

#### cURL

```bash
curl "https://api.openai.com/v1/responses" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $OPENAI_API_KEY" \
    -d '{
        "model": "gpt-4.1",
        "input": [
            {
                "role": "user",
                "content": "What two teams are playing in this photo?"
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_image",
                        "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/3b/LeBron_James_Layup_%28Cleveland_vs_Brooklyn_2018%29.jpg"
                    }
                ]
            }
        ]
    }'
```

## 使用工具扩展模型

使用[工具](https://platform.openai.com/docs/guides/tools)为模型提供新数据和功能的访问权限。你可以调用自己的[自定义代码](https://platform.openai.com/docs/guides/function-calling)，或使用 OpenAI 的[强大内置工具](https://platform.openai.com/docs/guides/tools)之一。这个示例使用[网络搜索](https://platform.openai.com/docs/guides/tools-web-search)让模型访问互联网上的最新信息。

### 从互联网获取响应信息

#### JavaScript

```javascript
import OpenAI from "openai";
const client = new OpenAI();

const response = await client.responses.create({
    model: "gpt-4.1",
    tools: [ { type: "web_search_preview" } ],
    input: "What was a positive news story from today?",
});

console.log(response.output_text);
```

#### Python

```python
from openai import OpenAI
client = OpenAI()

response = client.responses.create(
    model="gpt-4.1",
    tools=[{"type": "web_search_preview"}],
    input="What was a positive news story from today?"
)

print(response.output_text)
```

#### cURL

```bash
curl "https://api.openai.com/v1/responses" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $OPENAI_API_KEY" \
    -d '{
        "model": "gpt-4.1",
        "tools": [{"type": "web_search_preview"}],
        "input": "what was a positive news story from today?"
    }'
```

## 提供极快的 AI 体验

使用新的 [Realtime API](https://platform.openai.com/docs/guides/realtime) 或服务器发送的[流式事件](https://platform.openai.com/docs/guides/streaming-responses)，你可以为用户构建高性能、低延迟的体验。

### 从 API 流式传输服务器发送事件

#### JavaScript

```javascript
import { OpenAI } from "openai";
const client = new OpenAI();

const stream = await client.responses.create({
    model: "gpt-4.1",
    input: [
        {
            role: "user",
            content: "Say 'double bubble bath' ten times fast.",
        },
    ],
    stream: true,
});

for await (const event of stream) {
    console.log(event);
}
```

#### Python

```python
from openai import OpenAI
client = OpenAI()

stream = client.responses.create(
    model="gpt-4.1",
    input=[
        {
            "role": "user",
            "content": "Say 'double bubble bath' ten times fast.",
        },
    ],
    stream=True,
)

for event in stream:
    print(event)
```

## 构建代理

使用 OpenAI 平台构建能够代表用户采取行动的[代理](https://platform.openai.com/docs/guides/agents)——比如[控制计算机](https://platform.openai.com/docs/guides/tools-computer-use)。使用 [Python](https://openai.github.io/openai-agents-python) 或 [TypeScript](https://openai.github.io/openai-agents-js) 的 Agents SDK 在后端创建编排逻辑。

### 构建语言分流代理

#### JavaScript

```javascript
import { Agent, run } from '@openai/agents';

const spanishAgent = new Agent({
  name: 'Spanish agent',
  instructions: 'You only speak Spanish.',
});

const englishAgent = new Agent({
  name: 'English agent',
  instructions: 'You only speak English',
});

const triageAgent = new Agent({
  name: 'Triage agent',
  instructions:
    'Handoff to the appropriate agent based on the language of the request.',
  handoffs: [spanishAgent, englishAgent],
});

const result = await run(triageAgent, 'Hola, ¿cómo estás?');
console.log(result.finalOutput);
```

#### Python

```python
from agents import Agent, Runner
import asyncio

spanish_agent = Agent(
    name="Spanish agent",
    instructions="You only speak Spanish.",
)

english_agent = Agent(
    name="English agent",
    instructions="You only speak English",
)

triage_agent = Agent(
    name="Triage agent",
    instructions="Handoff to the appropriate agent based on the language of the request.",
    handoffs=[spanish_agent, english_agent],
)

async def main():
    result = await Runner.run(triage_agent, input="Hola, ¿cómo estás?")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
```

## 进一步探索

我们仅仅触及了 OpenAI 平台可能性的表面。以下是你可能想要接下来探索的一些资源。

- **深入了解提示词和文本生成** - 了解更多关于提示词、消息角色以及构建对话应用程序（如聊天机器人）的信息。
- **分析图像内容** - 学习如何使用图像输入到模型并从图像中提取含义。
- **从模型生成结构化 JSON 数据** - 从模型生成符合你指定的 JSON 模式的 JSON 数据。
- **调用自定义代码帮助生成响应** - 授权模型调用你自己的自定义代码来帮助生成响应。这样做可以让模型访问它原本无法访问的数据或系统。
- **在响应中搜索网络或使用你自己的数据** - 尝试强大的内置工具来扩展模型的功能。搜索网络或你自己的数据以获取模型可以用来生成响应的最新信息。
- **响应入门应用** - 开始使用 Responses API 构建
- **构建代理** - 探索构建强大 AI 代理的接口，这些代理可以代表用户采取行动。控制计算机代表用户采取行动，或使用 Agents SDK 编排多代理流程。
- **完整 API 参考** - 查看 OpenAI 平台的完整 API 参考。
