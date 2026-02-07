---
sidebar_position: 3
slug: /mcp_client
---

# RAGFlow MCP 客户端示例

Python 与 curl 的 MCP 客户端示例。

------

## Python MCP 客户端示例

我们在此提供用于测试的*原型* MCP 客户端示例：[client.py](https://github.com/infiniflow/ragflow/blob/main/mcp/client/client.py)。

:::info 重要
若 MCP 服务以托管模式运行，在异步连接时请在客户端的 `headers` 中加入已获取的 API Key：

```python
async with sse_client("http://localhost:9382/sse", headers={"api_key": "YOUR_KEY_HERE"}) as streams:
    # 其余代码...
```

或为符合 [OAuth 2.1 第 5 节](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1-12#section-5)，可*改为*使用以下代码连接 MCP 服务：

```python
async with sse_client("http://localhost:9382/sse", headers={"Authorization": "YOUR_KEY_HERE"}) as streams:
    # 其余代码...
```
:::

## 使用 curl 与 RAGFlow MCP 服务交互

通过 HTTP 与 MCP 服务交互时，需按以下初始化顺序进行：

1. **客户端发送 `initialize` 请求**，携带协议版本与能力。
2. **服务端返回 `initialize` 响应**，包含支持的协议与能力。
3. **客户端发送 `initialized` 通知确认就绪**。  
   _此后客户端与服务端连接建立，可进行后续操作（如列出工具）。_

:::tip 注意
关于该初始化流程的更多说明见[此处](https://modelcontextprotocol.io/docs/concepts/architecture#1-initialization)。
:::

下面按步骤演示完整的工具调用流程。

### 1. 获取会话 ID

每次与 MCP 服务的 curl 请求都需携带会话 ID：

```bash
$ curl -N -H "api_key: YOUR_API_KEY" http://127.0.0.1:9382/sse
```

:::tip 注意
获取 API Key 的方式见[此处](../acquire_ragflow_api_key.md)。
:::

#### 传输

传输会流式返回工具结果、服务端响应及保活 ping。

_服务端返回会话 ID：_

```bash
event: endpoint
data: /messages/?session_id=5c6600ef61b845a788ddf30dceb25c54
```

### 2. 发送 `Initialize` 请求

客户端发送带协议版本与能力的 `initialize` 请求：

```bash
session_id="5c6600ef61b845a788ddf30dceb25c54" && \

curl -X POST "http://127.0.0.1:9382/messages/?session_id=$session_id" \
  -H "api_key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
      "protocolVersion": "1.0",
      "capabilities": {},
      "clientInfo": {
        "name": "ragflow-mcp-client",
        "version": "0.1"
      }
    }
  }' && \
```

#### 传输

_服务端返回 `initialize` 响应，包含支持的协议与能力。_

### 3. 确认就绪

客户端发送 `initialized` 通知确认就绪：

```bash
curl -X POST "http://127.0.0.1:9382/messages/?session_id=$session_id" \
  -H "api_key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "notifications/initialized",
    "params": {}
  }' && \
```

 _此后客户端与服务端连接建立，可进行后续操作（如列出工具）。_

### 4. 列出工具

```bash
curl -X POST "http://127.0.0.1:9382/messages/?session_id=$session_id" \
  -H "api_key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tools/list",
    "params": {}
  }' && \
```

#### 传输

（返回工具列表 JSON。）

### 5. 调用工具

```bash
curl -X POST "http://127.0.0.1:9382/messages/?session_id=$session_id" \
  -H "api_key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "id": 4,
    "method": "tools/call",
    "params": {
      "name": "ragflow_retrieval",
      "arguments": {
        "question": "How to install neovim?",
        "dataset_ids": ["DATASET_ID_HERE"],
        "document_ids": []
      }
    }
  }'
```

#### 传输

（返回工具调用结果 JSON。）

### 完整 curl 示例

（文档中完整多步 curl 示例的步骤 1–4 已在上文给出，此处保留结构说明；实际使用时可按上述 1–5 步组合为完整脚本。）
