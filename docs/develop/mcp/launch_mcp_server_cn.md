---
sidebar_position: 1
slug: /launch_mcp_server
---

# 启动 RAGFlow MCP 服务

从源码或通过 Docker 启动 MCP 服务。

---

RAGFlow 的模型上下文协议（MCP）服务作为独立组件，与 RAGFlow 服务配合使用。请注意，MCP 服务必须与正常运行中的 RAGFlow 服务一同使用。

MCP 服务可以自托管模式（默认）或托管模式启动：

- **自托管模式**：  
  在自托管模式下启动 MCP 服务时，必须提供 API Key，以便 MCP 服务向 RAGFlow 服务认证。在此模式下，MCP 服务*仅能*访问 RAGFlow 服务器上指定租户的数据集。
- **托管模式**：  
  在托管模式下，每个 MCP 客户端可访问其在 RAGFlow 服务器上自己的数据集。但每个客户端请求必须携带有效的 API Key，以便客户端向 RAGFlow 服务认证。

连接建立后，MCP 服务通过 MCP HTTP+SSE（服务器发送事件）模式与客户端通信，将 RAGFlow 服务器的响应实时单向推送给客户端。

## 前置条件

1. 确保 RAGFlow 已升级至 v0.18.0 或更高版本。
2. 准备好 RAGFlow API Key。参见 [获取 RAGFlow API Key](../acquire_ragflow_api_key.md)。

:::tip 说明
若希望在不升级 RAGFlow 的情况下试用 MCP 服务，社区贡献者 [yiminghub2024](https://github.com/yiminghub2024) 👏 分享了推荐步骤，见[此处](#launch-an-mcp-server-without-upgrading-ragflow)。
:::

## 启动 MCP 服务

可从源码或通过 Docker 启动 MCP 服务。

### 从源码启动

1. 确保 RAGFlow 服务 v0.18.0+ 已正常运行。
2. 启动 MCP 服务：

```bash
# 以自托管模式启动 MCP 服务，可任选其一执行
uv run mcp/server/server.py --host=127.0.0.1 --port=9382 --base-url=http://127.0.0.1:9380 --api-key=ragflow-xxxxx
# uv run mcp/server/server.py --host=127.0.0.1 --port=9382 --base-url=http://127.0.0.1:9380 --mode=self-host --api-key=ragflow-xxxxx

# 若要以托管模式启动 MCP 服务，请改为执行：
# uv run mcp/server/server.py --host=127.0.0.1 --port=9382 --base-url=http://127.0.0.1:9380 --mode=host
```

参数说明：

- `host`：MCP 服务监听地址。
- `port`：MCP 服务监听端口。
- `base_url`：运行中的 RAGFlow 服务地址。
- `mode`：启动模式。
  - `self-host`：（默认）自托管模式。
  - `host`：托管模式。
- `api_key`：自托管模式下必填，用于 MCP 服务向 RAGFlow 服务认证。获取方式见[此处](../acquire_ragflow_api_key.md)。

### 传输方式

RAGFlow MCP 服务支持两种传输：传统 SSE 传输（路径 `/sse`，2024 年 11 月 5 日引入，2025 年 3 月 26 日弃用）和可流式 HTTP 传输（路径 `/mcp`）。默认启用传统 SSE 传输和带 JSON 响应的可流式 HTTP 传输。禁用某一传输可使用 `--no-transport-sse-enabled` 或 `--no-transport-streamable-http-enabled`；禁用可流式 HTTP 的 JSON 响应可使用 `--no-json-response`。

### 通过 Docker 启动

#### 1. 启用 MCP 服务

MCP 服务为可选组件，默认关闭。启用步骤：

1. 打开 **docker/docker-compose.yml**。
2. 取消 `services.ragflow.command` 段的注释，例如：

```yaml {6-13}
  services:
    ragflow:
      ...
      image: ${RAGFLOW_IMAGE}
      # 启用 MCP 服务示例配置：
      command:
        - --enable-mcpserver
        - --mcp-host=0.0.0.0
        - --mcp-port=9382
        - --mcp-base-url=http://127.0.0.1:9380
        - --mcp-script-path=/ragflow/mcp/server/server.py
        - --mcp-mode=self-host
        - --mcp-host-api-key=ragflow-xxxxxxx
        # RAGFlow MCP 服务可选传输开关。
        # 若将 mcp-mode 设为 host，必须添加 --no-transport-streamable-http-enabled，因托管模式尚不支持可流式 HTTP 传输。
        # 默认启用传统 SSE 传输与带 JSON 响应的可流式 HTTP 传输。
        # 禁用某一传输或可流式 HTTP 的 JSON 响应时使用对应参数：
        #   - --no-transport-sse-enabled # 禁用传统 SSE 端点 (/sse)
        #   - --no-transport-streamable-http-enabled # 禁用可流式 HTTP 传输 (/mcp)
        #   - --no-json-response # 禁用可流式 HTTP 的 JSON 响应
```

参数说明：

- `mcp-host`：MCP 服务监听地址。
- `mcp-port`：MCP 服务监听端口。
- `mcp-base-url`：运行中的 RAGFlow 服务地址。
- `mcp-script-path`：MCP 服务主脚本路径。
- `mcp-mode`：启动模式。
  - `self-host`：（默认）自托管模式。
  - `host`：托管模式。
- `mcp-host-api_key`：自托管模式下必填，用于 MCP 服务向 RAGFlow 服务认证。获取方式见[此处](../acquire_ragflow_api_key.md)。

:::tip 说明
若将 `mcp-mode` 设为 `host`，必须添加 `--no-transport-streamable-http-enabled`，因托管模式尚不支持可流式 HTTP 传输。
:::

#### 2. 启动带 MCP 服务的 RAGFlow

执行 `docker compose -f docker-compose.yml up` 即可同时启动 RAGFlow 与 MCP 服务。

*以下 ASCII 输出表示启动成功：*

```bash
  docker-ragflow-cpu-1  | Starting MCP Server on 0.0.0.0:9382 with base URL http://127.0.0.1:9380...
  ...
```

#### 不升级 RAGFlow 启动 MCP 服务

:::info 致谢
本节由社区贡献者 [yiminghub2024](https://github.com/yiminghub2024) 贡献。👏
:::

1. 准备 MCP 相关文件与目录。  
   i. 将 [mcp/](https://github.com/infiniflow/ragflow/tree/main/mcp) 目录复制到本地工作目录。  
   ii. 本地复制 [docker/docker-compose.yml](https://github.com/infiniflow/ragflow/blob/main/docker/docker-compose.yml)。  
   iii. 本地复制 [docker/entrypoint.sh](https://github.com/infiniflow/ragflow/blob/main/docker/entrypoint.sh)。  
   iv. 使用 `uv` 安装依赖：  
       - 执行 `uv add mcp` 或
       - 本地复制 [pyproject.toml](https://github.com/infiniflow/ragflow/blob/main/pyproject.toml) 后执行 `uv sync --python 3.12`。
2. 编辑 **docker-compose.yml** 以启用 MCP（默认关闭）。
3. 启动 MCP 服务：

```bash
docker compose -f docker-compose.yml up -d
```

### 查看 MCP 服务状态

执行以下命令查看 RAGFlow 与 MCP 服务日志：

```bash
docker logs docker-ragflow-cpu-1
```

## 安全说明

MCP 技术仍处于早期阶段，尚无官方认证与鉴权最佳实践。RAGFlow 目前使用 [API Key](./acquire_ragflow_api_key.md) 对前述操作进行身份校验。在公网环境中，该临时方案可能使 MCP 服务暴露于网络攻击。因此，在本地运行 SSE 服务时，建议仅绑定 localhost（`127.0.0.1`），不要绑定所有接口（`0.0.0.0`）。

更多说明请参阅 [MCP 官方文档](https://modelcontextprotocol.io/docs/concepts/transports#security-considerations)。

## 常见问题

### 何时使用 API Key 认证？

是否使用 API Key 取决于 MCP 服务的运行模式。

- **自托管模式**（默认）：  
  在自托管模式下启动 MCP 服务时，应在启动时提供 API Key，以便向 RAGFlow 服务认证：  
  - 从源码启动时，在命令中包含 API Key。  
  - 从 Docker 启动时，在 **docker/docker-compose.yml** 中配置 API Key。
- **托管模式**：  
  若 RAGFlow MCP 服务以托管模式运行，应在客户端请求的 `headers` 中包含 API Key，以便客户端向 RAGFlow 服务认证。示例见[此处](https://github.com/infiniflow/ragflow/blob/main/mcp/client/client.py)。
