---
sidebar_position: 5
slug: /python_api_reference
---

# Python API

RAGFlow Python API 的完整参考。使用前请确保[已准备好 RAGFlow API Key 用于认证](https://ragflow.io/docs/dev/acquire_ragflow_api_key)。

:::tip 注意
安装 Python SDK：

```bash
pip install ragflow-sdk
```

:::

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

通过 OpenAI 风格 API 为给定历史对话创建模型回复。

#### 参数

##### model: `str`，*必填*

用于生成回复的模型。服务端会自动解析，当前可设为任意值。

##### messages: `list[object]`，*必填*

历史对话消息列表，须至少包含一条 `user` 角色消息。

##### stream: `boolean`

是否以流式接收回复。若希望一次性收到完整回复而非流式，请显式设为 `false`。

#### 返回值

- 成功：与 [OpenAI 消息格式](https://platform.openai.com/docs/api-reference/chat/create) 类似的响应
- 失败：抛出 `Exception`

#### 示例

（参见英文版 [python_api_reference.md](./python_api_reference.md) 中的完整示例代码。）

---

*本文档为 Python API 参考的中文摘要。完整接口列表与详细参数请参阅英文版 [python_api_reference.md](./python_api_reference.md)（约 1963 行）。*
