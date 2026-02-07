---
sidebar_position: 4
slug: /http_api_reference
---

# HTTP API

RAGFlow RESTful API 的完整参考。使用前请确保[已准备好 RAGFlow API Key 用于认证](https://ragflow.io/docs/dev/acquire_ragflow_api_key)。

---

## 错误码

---

| 代码 | 消息               | 说明               |
|------|--------------------|--------------------|
| 400  | Bad Request        | 请求参数无效       |
| 401  | Unauthorized       | 未授权访问         |
| 403  | Forbidden          | 禁止访问           |
| 404  | Not Found          | 资源未找到         |
| 500  | Internal Server Error | 服务器内部错误 |
| 1001 | Invalid Chunk ID   | 无效的 Chunk ID    |
| 1002 | Chunk Update Failed | Chunk 更新失败   |

---

## OpenAI 兼容 API

---

### 创建对话补全（Create chat completion）

**POST** `/api/v1/chats_openai/{chat_id}/chat/completions`

为给定对话创建模型回复。请求与响应格式与 [OpenAI API](https://platform.openai.com/docs/api-reference/chat/create) 一致。

#### 请求

- 方法：POST
- URL：`/api/v1/chats_openai/{chat_id}/chat/completions`
- Headers：`Content-Type: application/json`，`Authorization: Bearer <YOUR_API_KEY>`
- Body：`model`（string）、`messages`（对象列表）、`stream`（boolean）、`extra_body`（可选对象）

（完整请求示例、参数说明与响应格式见英文版。）

---

*本文档为 HTTP API 参考的中文摘要。完整接口列表与详细说明请参阅英文版 [http_api_reference.md](./http_api_reference.md)（约 5678 行）。*
