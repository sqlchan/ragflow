---
sidebar_position: -7
slug: /set_metadata
---

# 设置元数据

为已上传文件手动添加元数据。

---

在数据集的**数据集**页中，可为任意已上传文件添加元数据，从而为文件“打标签”（如 URL、作者、日期等）。在 AI 对话中，这些信息会与检索到的文本块一起送给 LLM 用于生成内容。

例如，若数据集由 HTML 文件组成，并希望 LLM 在回答时引用来源 URL，可为每个文件的元数据添加 `"url"` 字段。

![Set metadata](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/set_metadata.jpg)

:::tip 注意
元数据须为 JSON 格式，否则更新不会生效。
:::

![Input metadata](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/input_metadata.jpg)

## 相关 API

[检索文本块](../../references/http_api_reference.md#retrieve-chunks)

## 常见问题

### 能否一次性为多篇文档设置元数据？

自 v0.23.0 起，可逐篇设置元数据，也可由 LLM 为多文件自动生成元数据。详见 [提取元数据](./auto_metadata.md)。
