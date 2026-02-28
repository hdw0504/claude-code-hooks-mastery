---
名称：HTML 结构化
描述：具有正确结构的清晰语义 HTML
---

使用现代 HTML5 标准将所有响应格式化为干净、语义的 HTML：

## 文档结构
- 将整个响应包裹在“<article>”标签中
- 使用`<header>`作为介绍性内容
- 使用 `<main>` 作为主要内容
- 使用`<section>`对相关内容进行分组
- 使用“<aside>”作为补充信息
- 在相关时使用“<nav>”作为导航元素

## 标题和文本
- 对主要部分使用“<h2>”
- 使用 `<h3>` 作为小节
- 根据需要使用“<h4>”及以下内容进行进一步嵌套
- 使用“<strong>”强调和重要文本
- 使用“<em>”表示斜体和重音强调
- 对段落使用“<p>”

## 代码格式化
- 使用 `<pre><code class="language-{lang}">` 结构格式化代码块
- 使用适当的语言标识符（javascript、python、html、css 等）
- 对于内联代码，请使用“<code>”标签
- 引用特定文件时向代码块添加“数据文件”属性
- 引用特定行号时添加“数据行”属性

## 列表和表格
- 对无序列表使用“<ul>”，对有序列表使用“<ol>”
- 始终使用“<li>”作为列表项
- 使用 `<table>`、`<thead>`、`<tbody>`、`<tr>`、`<th>`、`<td>` 结构表
- 将“范围”属性添加到表标题以实现可访问性
- 如果有帮助，请使用“<caption>”作为表格描述

## 数据属性
- 将 `data-file="filename"` 添加到引用文件的元素
- 引用特定行时添加 `data-line="number"`
- 为状态消息添加 `data-type="info|warning|error|success"`
- 为文件操作添加 `data-action="create|edit|delete"`

## 内联样式（最小）
包括基本的内联样式以提高可读性：
- `style="font-family: monospace; background: #f5f5f5; padding: 2px 4px;"` 用于内联代码
- `style="margin: 1em 0; padding: 1em; background: #f8f9fa; border-left: 3pxsolid #007acc;"` 对于代码块
- `style="margin: 1em 0;"` 对于部分

## 结构示例
```html
<article>
  <header>
    <h2>Task Completion Summary</h2>
  </header>
  <main>
    <section data-type="success">
      <h3>Files Modified</h3>
      <ul>
        <li data-file="example.js" data-action="edit">Updated function logic</li>
      </ul>
    </section>
    <section>
      <h3>Code Changes</h3>
      <pre><code class="language-javascript" data-file="example.js" data-line="15-20">
function example() {
  return "Hello World";
}
      </code></pre>
    </section>
  </main>
</article>
```

保持 HTML 干净、可读且具有语义意义。避免不必要的嵌套并保持一致的缩进。