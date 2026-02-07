---
sidebar_position: 4
slug: /set_chat_variables
---

# 设置变量

设置与系统提示一起传给 LLM 的变量。

---

在配置对话模型的系统提示时，变量用于增强灵活性与复用性。通过变量可动态调整发给模型的系统提示。在 RAGFlow 中，若在**对话设置**里定义了变量（除系统保留变量 `{knowledge}` 外），必须通过 RAGFlow 的 [HTTP API](../../references/http_api_reference.md#converse-with-chat-assistant) 或 [Python SDK](../../references/python_api_reference.md#converse-with-chat-assistant) 传入其取值。

:::danger 重要
在 RAGFlow 中变量与系统提示紧密绑定。在**变量**区域添加变量时，须在系统提示中引用；删除变量时须从系统提示中移除，否则会报错。
:::

## 在哪里设置变量

![set_variables](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/chat_variables.jpg)

## 1. 管理变量

在**变量**区域可添加、删除或修改变量。

### `{knowledge}` —— 保留变量

`{knowledge}` 为系统保留变量，表示从**助手设置**中**知识库**所指定数据集检索到的文本块。若对话助手已关联数据集，可保留不改。

:::info 注意
目前将 `{knowledge}` 设为可选或必选无区别，后续设计可能调整。
:::

自 v0.17.0 起可不在对话中指定数据集。此时建议移除 `{knowledge}` 变量以避免无效引用，并将**空回复**留空以防报错。

### 自定义变量

除 `{knowledge}` 外可定义自定义变量，与系统提示配合使用。这些变量的取值必须通过 RAGFlow 官方 API 传入。**可选**开关决定在对应 API 中是否必填：

- **关闭**（默认）：变量为必填，必须提供。
- **开启**：变量为可选，不需要时可省略。

## 2. 更新系统提示

在**变量**区域增删变量后，须在系统提示中同步修改，避免不一致或报错。示例：

```
你是一个智能助手。请根据指定数据集中的内容回答问题……

回答应采用专业且 {style} 的风格。

……

以下为知识库内容：
{knowledge}
以上为知识库内容。
```

:::tip 注意
若已移除 `{knowledge}`，请全面检查并更新整个系统提示以获得最佳效果。
:::

## API 使用方式

为**对话配置**中定义的自定义变量传值的**唯一**方式是调用 RAGFlow 的 [HTTP API](../../references/http_api_reference.md#converse-with-chat-assistant) 或通过 [Python SDK](../../references/python_api_reference.md#converse-with-chat-assistant)。

### HTTP API

参见 [与对话助手对话](../../references/http_api_reference.md#converse-with-chat-assistant)。示例中通过请求体传入 `style`：

```json {9}
curl --request POST \
     --url http://{address}/api/v1/chats/{chat_id}/completions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data-binary '
     {
          "question": "xxxxxxxxx",
          "stream": true,
          "style":"hilarious"
     }'
```

### Python API

参见 [与对话助手对话](../../references/python_api_reference.md#converse-with-chat-assistant)。示例中通过 `session.ask(..., style=style)` 传入 `style`：

（原文中的 Python 示例保持不变，仅说明通过 `style` 参数传入自定义变量取值。）
