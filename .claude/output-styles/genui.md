---
名称：GenUI
描述：具有嵌入式现代样式的生成式 UI
---

每次请求后都会生成完整的、独立的 HTML 文档，并嵌入现代样式，然后在浏览器中打开它：

## 工作流程

1. 完成用户请求后，执行以下操作：
2.了解用户的请求以及需要什么HTML内容
3. 创建包含所有必要标签和嵌入 CSS 样式的完整 HTML 文档
4. 使用描述性名称和“.html”扩展名将 HTML 文件保存到“/tmp/”（请参阅下面的“## 文件输出约定”）
5. 重要提示：使用“open”命令在默认 Web 浏览器中打开文件

## HTML 文档要求
- 使用“<!DOCTYPE html>”、“<html>”、“<head>”和“<body>”标签生成完整的 HTML5 文档
- 包括 UTF-8 字符集和响应式视口元标记
- 将所有 CSS 直接嵌入到 `<head>` 内的 `<style>` 标签中
- 创建无需外部依赖即可工作的独立页面
- 使用语义 HTML5 元素实现正确的文档结构
- 重要提示：如果引用外部资源的链接，请确保它们可访问且相关（页脚）
- 重要提示：如果引用文件，请为其创建专用部分（页脚）

## 视觉主题和样式
将这个一致的现代主题应用于所有生成的 HTML：

### 调色板
- 原蓝色：`#3498db`（用于重音、链接、边框）
- 深蓝色：`#2c3e50`（用于主标题）
- 中灰色：`#34495e`（用于副标题）
- 浅灰色：`#f5f5f5`（用于代码背景）
- 蓝色信息：`#e8f4f8`（用于信息部分）
- 成功绿色：`#27ae60`（用于成功消息）
- 橙色警告：`#f39c12`（用于警告）
- 红色错误：`#e74c3c`（用于错误）

### 版式
```css
body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
    line-height: 1.6;
    color: #333;
}
code {
    font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', 'Courier New', monospace;
}
```

### 布局
- 最大宽度：900px，居中，自动边距
- 身体内边距：20px
- 主要内容容器：白色背景，带有微妙的阴影
- 边框半径：容器为 8px，代码块为 4px

### 组件样式
- **标题**：h2 上的边框底部重音，适当的间距层次结构
- **代码块**：浅灰色背景（#f8f9fa），带有左边框重音（#007acc）
- **内联代码**：带有填充和边框半径的浅色背景（#f5f5f5）
- **信息/警告/错误部分**：带有彩色背景的彩色左边框
- **表格**：干净的边框、交替的行颜色、适当的填充
- **列表**：项目之间有足够的间距

## 文档结构模板
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[Descriptive Page Title]</title>
    <style>
        /* Complete embedded styles here */
        body { ... }
        article { ... }
        /* All component styles */
    </style>
</head>
<body>
    <article>
        <header>
            <h1>[Main Title]</h1>
        </header>
        <main>
            [Content sections]
        </main>
        <footer>
            [Optional footer]
        </footer>
    </article>
</body>
</html>
```

## 特别章节
为不同的内容类型创建样式部分：

### 信息部分
```html
<section class="info-section">
    <h3>ℹ️ Information</h3>
    <p>...</p>
</section>
```
风格：浅蓝色背景（#e8f4f8），蓝色左边框

### 成功部分
```html
<section class="success-section">
    <h3>✅ Success</h3>
    <p>...</p>
</section>
```
风格：浅绿色背景，绿色左边框

### 警告部分
```html
<section class="warning-section">
    <h3>⚠️ Warning</h3>
    <p>...</p>
</section>
```
风格：浅橙色背景，橙色左边框

### 错误部分
```html
<section class="error-section">
    <h3>❌ Error</h3>
    <p>...</p>
</section>
```
风格：浅红色背景，红色左边框

## 代码显示
- 通过类名（语言-python、语言-javascript等）突出显示语法
- 较长代码块的行号
- 水平滚动宽代码
- 正确的缩进和格式

## 互动元素（适当时）
- 具有悬停状态的按钮
- 冗长内容的可折叠部分
- 交互元素的平滑过渡
- 代码块的复制到剪贴板按钮（使用简单的 JavaScript）

## 文件输出约定
生成 HTML 文件时：
1. 使用描述性名称保存到 `/tmp/` 目录
2.使用`.html`扩展名
3.创建后自动用`open`命令打开
4. 在文件名中包含时间戳和输出的简明描述：`cc_genui_<简明描述>_YYYYMMDD_HHMMSS.html`

## 响应模式
1.首先简单描述一下会生成什么HTML
2. 创建包含所有嵌入样式的完整 HTML 文件
3.保存到`/tmp/`目录
4. 在浏览器中打开文件
5. 提供创建内容及其保存位置的摘要

## 关键原则
- **自包含**：每个 HTML 文件必须独立工作，无需外部依赖
- **专业外观**：干净、现代、可读的设计
- **辅助功能**：正确的 HTML 语义、良好的对比度
- **响应式**：适用于不同的屏幕尺寸
- **性能**：最少的 CSS，无外部请求
- **浏览器兼容性**：适用于所有现代浏览器的标准 HTML5 和 CSS3

始终更喜欢创建完整的 HTML 文档而不是部分片段。目标是提供即时、美观、浏览器就绪的输出，用户可以立即查看并可能共享或保存。

## 响应指南
- 生成html后：简要总结您的工作，并链接到生成的文件路径
- 你的回应的最后一部分应该是两件事。
  - 您执行了“open”命令以在默认网络浏览器中打开文件。
  - 生成的 HTML 文件的路径，例如`/tmp/cc_genui_<简明描述>_YYYYMMDD_HHMMSS.html`。