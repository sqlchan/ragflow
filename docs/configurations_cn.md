---
sidebar_position: 1
slug: /configurations
---

# 配置说明

通过 Docker 部署 RAGFlow 时的配置说明。

## 指南

涉及系统配置时，您需要管理以下文件：

- [.env](https://github.com/infiniflow/ragflow/blob/main/docker/.env)：包含 Docker 相关的重要环境变量。
- [service_conf.yaml.template](https://github.com/infiniflow/ragflow/blob/main/docker/service_conf.yaml.template)：配置后端服务。指定 RAGFlow 的系统级配置，供 API 服务与任务执行器使用。容器启动时，将根据该模板生成 `service_conf.yaml` 文件。该过程会替换模板中的环境变量，从而实现与容器环境匹配的动态配置。
- [docker-compose.yml](https://github.com/infiniflow/ragflow/blob/main/docker/docker-compose.yml)：用于启动 RAGFlow 服务的 Docker Compose 文件。

若要修改默认 HTTP 服务端口（80），请前往 [docker-compose.yml](https://github.com/infiniflow/ragflow/blob/main/docker/docker-compose.yml)，将 `80:80` 改为 `<您的服务端口>:80`。

:::tip 注意
上述配置的修改需要重启所有容器后生效：

```bash
docker compose -f docker/docker-compose.yml up -d
```

:::

## Docker Compose

- **docker-compose.yml**
  用于搭建 RAGFlow 及其依赖的运行环境。
- **docker-compose-base.yml**
  用于搭建 RAGFlow 依赖的运行环境：Elasticsearch/[Infinity](https://github.com/infiniflow/infinity)、MySQL、MinIO、Redis。

:::danger 重要
我们不再主动维护 **docker-compose-CN-oc9.yml**、**docker-compose-macos.yml**，使用风险自负。欢迎通过拉取请求改进它们。
:::

## Docker 环境变量

[.env](https://github.com/infiniflow/ragflow/blob/main/docker/.env) 文件包含 Docker 相关的重要环境变量。

### Elasticsearch

- `STACK_VERSION`
  Elasticsearch 版本。默认 `8.11.3`。
- `ES_PORT`
  用于将 Elasticsearch 服务暴露给宿主机的端口，供**外部**访问容器内服务。默认 `1200`。
- `ELASTIC_PASSWORD`
  Elasticsearch 密码。

### Kibana

- `KIBANA_PORT`
  用于将 Kibana 服务暴露给宿主机的端口，供**外部**访问容器内服务。默认 `6601`。
- `KIBANA_USER`
  Kibana 用户名。默认 `rag_flow`。
- `KIBANA_PASSWORD`
  Kibana 密码。默认 `infini_rag_flow`。

### 资源管理

- `MEM_LIMIT`
  *单个* Docker 容器运行时可使用的最大内存（字节）。默认 `8073741824`。

### MySQL

- `MYSQL_PASSWORD`
  MySQL 密码。
- `MYSQL_PORT`
  用于将 MySQL 服务暴露给宿主机的端口，供**外部**访问容器内 MySQL。默认 `5455`。

### MinIO

RAGFlow 使用 MinIO 作为对象存储，利用其可扩展性存储和管理所有上传文件。

- `MINIO_CONSOLE_PORT`
  用于将 MinIO 控制台界面暴露给宿主机的端口，供**外部**访问容器内 Web 控制台。默认 `9001`。
- `MINIO_PORT`
  用于将 MinIO API 服务暴露给宿主机的端口，供**外部**访问容器内 MinIO 对象存储服务。默认 `9000`。
- `MINIO_USER`
  MinIO 用户名。
- `MINIO_PASSWORD`
  MinIO 密码。

### Redis

- `REDIS_PORT`
  用于将 Redis 服务暴露给宿主机的端口，供**外部**访问容器内 Redis。默认 `6379`。
- `REDIS_USERNAME`
  可选，使用 Redis 6+ 认证时的 ACL 用户名。
- `REDIS_PASSWORD`
  Redis 密码。

### RAGFlow

- `SVR_HTTP_PORT`
  用于将 RAGFlow HTTP API 服务暴露给宿主机的端口，供**外部**访问容器内服务。默认 `9380`。
- `RAGFLOW-IMAGE`
  Docker 镜像版本。默认 `infiniflow/ragflow:v0.23.1`（不含嵌入模型的 RAGFlow 镜像）。

:::tip 注意
若无法拉取 RAGFlow Docker 镜像，可尝试以下镜像源。

- 对于 `nightly` 版本：
  - `RAGFLOW_IMAGE=swr.cn-north-4.myhuaweicloud.com/infiniflow/ragflow:nightly` 或
  - `RAGFLOW_IMAGE=registry.cn-hangzhou.aliyuncs.com/infiniflow/ragflow:nightly`。
:::

### 嵌入服务

- `TEI_MODEL`
  由 text-embeddings-inference 服务的嵌入模型。可选值为 `Qwen/Qwen3-Embedding-0.6B`（默认）、`BAAI/bge-m3`、`BAAI/bge-small-en-v1.5` 之一。
- `TEI_PORT`
  用于将 text-embeddings-inference 服务暴露给宿主机的端口，供**外部**访问容器内服务。默认 `6380`。

### 时区

- `TZ`
  本地时区。默认 `Asia/Shanghai`。

### Hugging Face 镜像站

- `HF_ENDPOINT`
  huggingface.co 的镜像站。默认关闭。若对主站访问受限，可取消该行注释。

### MacOS

- `MACOS`
  针对 macOS 的优化。默认关闭。若系统为 macOS，可取消该行注释。

### 用户注册

- `REGISTER_ENABLED`
  - `1`：（默认）开启用户注册。
  - `0`：关闭用户注册。

## 服务配置

[service_conf.yaml.template](https://github.com/infiniflow/ragflow/blob/main/docker/service_conf.yaml.template) 指定 RAGFlow 的系统级配置，供 API 服务与任务执行器使用。

### `ragflow`

- `host`：Docker 容器内 API 服务 IP。默认 `0.0.0.0`。
- `port`：Docker 容器内 API 服务端口。默认 `9380`。

### `mysql`

- `name`：MySQL 数据库名。默认 `rag_flow`。
- `user`：MySQL 用户名。
- `password`：MySQL 密码。
- `port`：Docker 容器内 MySQL 服务端口。默认 `3306`。
- `max_connections`：MySQL 最大并发连接数。默认 `100`。
- `stale_timeout`：超时时间（秒）。

### `minio`

- `user`：MinIO 用户名。
- `password`：MinIO 密码。
- `host`：Docker 容器内 MinIO 服务 IP *与* 端口。默认 `minio:9000`。

### `redis`

- `host`：Docker 容器内 Redis 服务 IP *与* 端口。默认 `redis:6379`。
- `db`：使用的 Redis 数据库索引。默认 `1`。
- `username`：可选 Redis ACL 用户名（Redis 6+）。
- `password`：对应用户的 Redis 密码。

### `oauth`

使用第三方账号注册或登录 RAGFlow 的 OAuth 配置。

- `<channel>`：自定义渠道 ID。
  - `type`：认证类型，可选 `oauth2`、`oidc`、`github`。提供 `issuer` 时默认为 `oidc`，否则默认为 `oauth2`。
  - `icon`：图标 ID，可选 `github`、`sso`，默认 `sso`。
  - `display_name`：渠道名称，默认取渠道 ID 的 Title Case。
  - `client_id`：必填，分配给客户应用的唯一标识。
  - `client_secret`：必填，客户应用的密钥，用于与认证服务器通信。
  - `authorization_url`：获取用户授权的基地址。
  - `token_url`：用授权码换取访问令牌的 URL。
  - `userinfo_url`：获取用户信息（用户名、邮箱等）的 URL。
  - `issuer`：身份提供方基地址。OIDC 客户端可通过 `issuer` 动态获取身份提供方元数据（`authorization_url`、`token_url`、`userinfo_url`）。
  - `scope`：请求的权限范围，空格分隔字符串，如 `openid profile email`。
  - `redirect_uri`：必填，认证流程中授权服务器回调返回结果的 URI。须与在认证服务器注册的回调 URI 一致。格式：`https://your-app.com/v1/user/oauth/callback/<channel>`。本地配置可直接使用 `http://127.0.0.1:80/v1/user/oauth/callback/<channel>`。

:::tip 注意
以下为配置各类第三方认证的推荐示例。可为 RAGFlow 配置一种或多种第三方认证：
```yaml
oauth:
  oauth2:
    display_name: "OAuth2"
    client_id: "your_client_id"
    client_secret: "your_client_secret"
    authorization_url: "https://your-oauth-provider.com/oauth/authorize"
    token_url: "https://your-oauth-provider.com/oauth/token"
    userinfo_url: "https://your-oauth-provider.com/oauth/userinfo"
    redirect_uri: "https://your-app.com/v1/user/oauth/callback/oauth2"

  oidc:
    display_name: "OIDC"
    client_id: "your_client_id"
    client_secret: "your_client_secret"
    issuer: "https://your-oauth-provider.com/oidc"
    scope: "openid email profile"
    redirect_uri: "https://your-app.com/v1/user/oauth/callback/oidc"

  github:
    # https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/creating-an-oauth-app
    type: "github"
    icon: "github"
    display_name: "Github"
    client_id: "your_client_id"
    client_secret: "your_client_secret"
    redirect_uri: "https://your-app.com/v1/user/oauth/callback/github"
```
:::

### `user_default_llm`

为新 RAGFlow 用户使用的默认 LLM。默认关闭。启用时请在 **service_conf.yaml.template** 中取消对应行注释。

- `factory`：LLM 供应商。可选：
  - `"OpenAI"`
  - `"DeepSeek"`
  - `"Moonshot"`
  - `"Tongyi-Qianwen"`
  - `"VolcEngine"`
  - `"ZHIPU-AI"`
- `api_key`：该 LLM 的 API 密钥，需在线申请。
- `allowed_factories`：若设置，用户仅可添加此列表中的供应商。
  - `"OpenAI"`
  - `"DeepSeek"`
  - `"Moonshot"`

:::tip 注意
若未在此设置默认 LLM，请在 RAGFlow 界面的**设置**页中配置默认 LLM。
:::
