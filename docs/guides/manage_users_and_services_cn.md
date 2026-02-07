---
sidebar_position: 6
slug: /manage_users_and_services
---

# 管理 CLI 与管理服务

管理 CLI（Admin CLI）与管理服务（Admin Service）构成 RAGFlow 系统管理的客户端-服务端套件。Admin CLI 作为交互式命令行界面，接收指令并实时展示 Admin Service 的执行结果。二者共同实现系统运行状态的实时监控，可查看 RAGFlow 服务及 MySQL、Elasticsearch、Redis、MinIO 等依赖组件的状态。在管理员模式下，还提供用户管理能力：查看用户并执行创建用户、修改密码、启用/停用、彻底删除用户数据等操作——即使对应 Web 功能被关闭也可使用。

## 启动管理服务

### 从源码启动

1. 启动 Admin Service 前，请确保 RAGFlow 系统已启动。

2. 从源码启动：

   ```bash
   python admin/server/admin_server.py
   ```

   服务将在配置的端口上监听来自 CLI 的连接。

### 使用 Docker 镜像

1. 启动前在 `docker_compose.yml` 中启用 admin server：

   ```bash
   command:
     - --enable-adminserver
   ```

2. 启动容器后，服务将在配置的端口上监听来自 CLI 的连接。

## 使用管理 CLI

1. 确保 Admin Service 已运行。

2. 安装 ragflow-cli：

   ```bash
   pip install ragflow-cli==0.23.1
   ```

3. 启动 CLI 客户端：

   ```bash
   ragflow-cli -h 127.0.0.1 -p 9381
   ```

   按提示输入超级用户密码登录。默认密码为 admin。

   **参数说明：**
    - -h：RAGFlow 管理服务主机地址
    - -p：RAGFlow 管理服务端口

## 默认管理员账号

- 用户名：admin@ragflow.io
- 密码：admin

## 支持的命令

命令不区分大小写，必须以分号(;)结尾。

### 服务管理命令

`LIST SERVICES;`

- 列出 RAGFlow 系统内所有可用服务。
- [示例](#example-list-services)

`SHOW SERVICE <id>;`

- 显示指定 **id** 对应服务的详细状态。
- [示例](#example-show-service)

`SHOW VERSION;`

- 显示 RAGFlow 版本。
- [示例](#example-show-version)

### 用户管理命令

`LIST USERS;`

- 列出系统已知所有用户。
- [示例](#example-list-users)

`SHOW USER <username>;`

- 显示指定**邮箱**对应用户的详情与权限。用户名须用单引号或双引号包裹。
- [示例](#example-show-user)

`CREATE USER <username> <password>;`

- 按用户名和密码创建用户。用户名与密码须用单引号或双引号包裹。
- [示例](#example-create-user)

`DROP USER <username>;`

- 从系统中移除指定用户。请谨慎使用。
- [示例](#example-drop-user)

`ALTER USER PASSWORD <username> <new_password>;`

- 修改指定用户密码。
- [示例](#example-alter-user-password)

`ALTER USER ACTIVE <username> <on/off>;`

- 将指定用户设为启用或停用。
- [示例](#example-alter-user-active)

### 数据与智能体命令

`LIST DATASETS OF <username>;`

- 列出指定用户关联的数据集。
- [示例](#example-list-datasets-of-user)

`LIST AGENTS OF <username>;`

- 列出指定用户关联的智能体。
- [示例](#example-list-agents-of-user)

### 元命令

- \? 或 \help：显示可用命令的帮助信息。
- \q 或 \quit：退出 CLI。
- [示例](#example-meta-commands)

### 示例

<span id="example-list-services"></span>

- 列出所有可用服务。

（输出表格示例见原文。）

<span id="example-show-service"></span>

- 查看 ragflow_server、mysql、minio、elasticsearch、infinity、redis 等服务的详细状态。

（各服务示例输出见原文。）

<span id="example-show-version"></span>

- 显示 RAGFlow 版本。

<span id="example-list-users"></span>

- 列出所有用户。

<span id="example-show-user"></span>

- 显示指定用户详情。

<span id="example-create-user"></span>

- 创建新用户。

<span id="example-alter-user-password"></span>

- 修改用户密码。

<span id="example-alter-user-active"></span>

- 修改用户启用状态（关闭）。

<span id="example-drop-user"></span>

- 删除用户（同时删除其数据）。

<span id="example-list-datasets-of-user"></span>

- 列出指定用户的数据集。

<span id="example-list-agents-of-user"></span>

- 列出指定用户的智能体。

<span id="example-meta-commands"></span>

- 显示帮助信息、退出 CLI。

（完整命令列表与示例输出见原文。）
