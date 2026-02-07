---
sidebar_position: 20
slug: /sandbox_quickstart
---

# Sandbox 快速开始

为 RAGFlow 及其他需要隔离代码执行环境的应用提供的安全、可插拔代码执行后端。

## 特性

- 与 RAGFlow 无缝集成，开箱即用配合 RAGFlow 的代码组件。
- 高安全性：使用 gVisor 在系统调用层面做沙箱隔离。
- 可定制：可修改 seccomp 配置以调整系统调用限制。
- 可插拔运行时：可扩展支持任意编程语言运行时。
- 便于开发：通过 Makefile 快速搭建。

## 架构

由每种支持语言的独立 Docker 基础镜像组成，由 executor manager 服务管理。Executor manager 使用 gVisor 进行系统调用拦截，并可配合 seccomp 配置增强过滤，在沙箱中执行代码。

## 前置条件

- 支持 gVisor 的 Linux 发行版；gVisor 已安装并配置。
- Docker 25.0 及以上（API 1.44+）。Executor manager 镜像需带 Docker CLI 29.1.0 及以上以兼容最新 Docker 守护进程。
- Docker Compose 2.26.1 及以上（与 RAGFlow 要求一致）。
- 已安装 uv 包管理器。
- （可选）GNU Make 便于命令行管理。

若出现 `client version 1.43 is too old. Minimum supported API version is 1.44`，说明 executor manager 镜像内 Docker CLI 版本低于当前 Docker 守护进程要求的 29.1.0。解决：从 Docker Hub 拉取最新 `infiniflow/sandbox-executor-manager:latest` 或在 `./sandbox/executor_manager` 中重新构建。

## 构建 Docker 基础镜像

手动构建：

```bash
docker build -t sandbox-base-python:latest ./sandbox_base_image/python
docker build -t sandbox-base-nodejs:latest ./sandbox_base_image/nodejs
```

或使用 Makefile 一次性构建所有基础镜像：

```bash
make build
```

然后构建 executor manager 镜像：

```bash
docker build -t sandbox-executor-manager:latest ./executor_manager
```

## 与 RAGFlow 一起运行

1. 确认 gVisor 已正确安装并可运行。
2. 配置 docker/.env：取消沙箱相关环境变量注释；在文件底部启用 sandbox profile。
3. 在 /etc/hosts 中添加 `127.0.0.1 es01 infinity mysql minio redis sandbox-executor-manager` 以便解析 executor manager 服务。
4. 按常规方式启动 RAGFlow 服务。

## 独立运行

### 手动搭建

1. 初始化环境变量：`cp .env.example .env`。
2. 使用 Docker Compose 启动沙箱服务：`docker compose -f docker-compose.yml up`。
3. 测试沙箱：激活虚拟环境并设置 PYTHONPATH，安装 executor_manager 依赖后执行 `uv run tests/sandbox_security_tests_full.py`。

### 使用 Makefile

一条命令完成搭建、构建、启动与测试：`make`。

### 查看日志

跟踪 executor manager 容器日志：`docker logs -f sandbox-executor-manager`，或使用 `make logs`。
