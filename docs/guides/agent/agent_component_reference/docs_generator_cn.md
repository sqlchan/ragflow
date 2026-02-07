---
sidebar_position: 35
slug: /docs_generator
---

# Docs Generator 组件

将 Markdown 风格内容转换为可下载的 PDF、DOCX 或 TXT 文档的组件，支持完整 Unicode。

---

**Docs Generator** 组件可在智能体工作流中直接生成规范文档。它接受 Markdown 格式文本并转为可下载文件，适合生成报告、摘要或任意结构化文档输出。

## 主要特性

- **多种输出格式**：PDF、DOCX、TXT
- **完整 Unicode**：对中日韩、阿拉伯语、希伯来语等非拉丁文自动切换字体
- **丰富格式**：标题、列表、表格、代码块等
- **可定制样式**：字体、边距、纸张、方向
- **文档附加**：Logo、水印、页码、时间戳
- **直接下载**：在对话界面生成下载按钮

## 前置条件

- 有待转换为文档的内容（通常来自**智能体**或其他文本生成组件）。

## 示例

可将**智能体**与 **Docs Generator** 串联：智能体根据用户查询生成内容，**Docs Generator** 转为可下载文件。将输出连到 **Message** 组件即可在对话中显示下载按钮。典型流程：Begin → Agent → Docs Generator → Message。在 **Message** 中引用 **Docs Generator** 的 `download` 输出变量以显示下载按钮。

## 配置项

### Content（内容）

文档主文本，支持 Markdown（加粗、列表、表格、代码块等）。详见组件面板中的格式说明与其余选项（输出格式、样式、页眉页脚等）。
