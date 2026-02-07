---
sidebar_position: 2
slug: /launch_ragflow_from_source
---

# 从源码启动服务

本文说明如何从源码搭建 RAGFlow 服务，便于使用源码进行调试。

## 适用对象

已新增功能或修改现有代码、并希望使用源码调试的开发者，*前提是*本机已具备目标部署环境。

## 前置条件

- CPU ≥ 4 核
- 内存 ≥ 16 GB
- 磁盘 ≥ 50 GB
- Docker ≥ 24.0.0，Docker Compose ≥ v2.26.1

:::tip 注意
若本机（Windows、Mac 或 Linux）尚未安装 Docker，请参阅 [安装 Docker Engine](https://docs.docker.com/engine/install/)。
:::

## 从源码启动服务

按以下步骤从源码启动 RAGFlow 服务：

### 克隆 RAGFlow 仓库

```bash
git clone https://github.com/infiniflow/ragflow.git
cd ragflow/
```

### 安装 Python 依赖

1. 安装 uv：
   
   ```bash
   pipx install uv
   ```

2. 安装 RAGFlow 服务的 Python 依赖：

   ```bash
   uv sync --python 3.12 --frozen
   ```
   *将创建名为 `.venv` 的虚拟环境，所有 Python 依赖会安装到该环境中。*

   若需对 RAGFlow 服务运行测试，请安装测试依赖：

   ```bash
   uv sync --python 3.12 --group test --frozen && uv pip install sdk/python --group test
   ```

### 启动第三方服务

以下命令使用 Docker Compose 启动“基础”服务（MinIO、Elasticsearch、Redis、MySQL）：

```bash
docker compose -f docker/docker-compose-base.yml up -d
```

### 更新第三方服务的 host 与 port

1. 在 `/etc/hosts` 中添加以下行，使 **docker/service_conf.yaml.template** 中所有主机名解析为 `127.0.0.1`：

   ```
   127.0.0.1       es01 infinity mysql minio redis
   ```

2. 在 **docker/service_conf.yaml.template** 中，将 mysql 端口改为 `5455`、es 端口改为 `1200`（与 **docker/.env** 一致）。

### 启动 RAGFlow 后端服务

1. 在 **docker/entrypoint.sh** 中注释掉 `nginx` 行：

   ```
   # /usr/sbin/nginx
   ```

2. 激活 Python 虚拟环境：

   ```bash
   source .venv/bin/activate
   export PYTHONPATH=$(pwd)
   ```

3. **可选**：若无法访问 HuggingFace，可设置 HF_ENDPOINT 使用镜像站：
 
   ```bash
   export HF_ENDPOINT=https://hf-mirror.com
   ```

4. 检查 **conf/service_conf.yaml** 中的配置，确认所有 host 与 port 正确。
   
5. 运行 **entrypoint.sh** 启动后端服务：

   ```shell
   JEMALLOC_PATH=$(pkg-config --variable=libdir jemalloc)/libjemalloc.so;
   LD_PRELOAD=$JEMALLOC_PATH python rag/svr/task_executor.py 1;
   ```
   ```shell
   python api/ragflow_server.py;
   ```

### 启动 RAGFlow 前端服务

1. 进入 `web` 目录并安装前端依赖：

   ```bash
   cd web
   npm install
   ```

2. 将 **.umirc.ts** 中的 `proxy.target` 改为 `http://127.0.0.1:9380`：

   ```bash
   vim .umirc.ts
   ```

3. 启动 RAGFlow 前端服务：

   ```bash
   npm run dev 
   ```

   *将显示前端服务的 IP 与端口信息：*  

   ![](https://github.com/user-attachments/assets/0daf462c-a24d-4496-a66f-92533534e187)

### 访问 RAGFlow 服务

在浏览器中访问 `http://127.0.0.1:<PORT>/`，端口号与上述截图一致。

### 开发结束后停止服务

1. 停止 RAGFlow 前端服务：
   ```bash
   pkill npm
   ```

2. 停止 RAGFlow 后端服务：
   ```bash
   pkill -f "docker/entrypoint.sh"
   ```
