# 数据迁移指南

常见场景是在高性能实例（如带 GPU）上处理大规模数据，再将整个 RAGFlow 服务迁移到另一生产环境（如仅 CPU 服务器）。本指南说明如何使用提供的迁移脚本安全备份与恢复数据。

## 数据所在位置

默认 RAGFlow 使用 Docker 卷存储所有持久化数据（数据库、上传文件、检索索引等）。可执行：

```bash
docker volume ls
```

输出中会看到类似 `docker_esdata01`、`docker_minio_data`、`docker_mysql_data`、`docker_redis_data` 等卷，这些即待迁移数据。

## 步骤 1：停止 RAGFlow 服务

在**源机器**上迁移前必须先停止所有 RAGFlow 服务。在项目根目录执行：

```bash
docker-compose -f docker/docker-compose.yml down
```

**注意：** 不要使用 `-v`（如 `docker-compose down -v`），否则会删除数据卷。迁移脚本会检查并在服务仍在运行时阻止执行。

## 步骤 2：备份数据

我们提供脚本将数据卷打包为单个备份目录。查看用法：

```bash
bash docker/migration.sh help
```

在项目根目录执行以下命令创建备份：

```bash
bash docker/migration.sh backup
```

将在项目根目录生成 `backup/` 文件夹，内含压缩后的数据卷。也可指定备份目录名：

```bash
bash docker/migration.sh backup my_ragflow_backup
```

## 步骤 3：传输备份目录

将整个备份目录（如 `backup/` 或 `my_ragflow_backup/`）从源机器复制到**目标机器**的 RAGFlow 项目目录，可使用 scp、rsync 或物理介质。

## 步骤 4：恢复数据

在**目标机器**上确保 RAGFlow 服务未运行，然后使用迁移脚本从备份恢复。若备份目录名为 `backup/`：

```bash
bash docker/migration.sh restore
```

若使用了自定义名称：

```bash
bash docker/migration.sh restore my_ragflow_backup
```

脚本会自动创建所需 Docker 卷并解压数据。若目标机器上已存在同名卷，脚本会提示恢复将覆盖现有数据并询问确认。

## 步骤 5：启动 RAGFlow 服务

恢复完成后在目标机器上启动服务：

```bash
docker-compose -f docker/docker-compose.yml up -d
```

若目标机器上此前已用 docker-compose 建过服务，可能需要先按上述步骤在目标机做一次备份，再执行：

```bash
# 请先用 `sh docker/migration.sh backup backup_dir_name` 备份后再执行下一行。
# !!! 下一行的 -v 会删除原有 Docker 卷
docker-compose -f docker/docker-compose.yml down -v
docker-compose -f docker/docker-compose.yml up -d
```

完成后 RAGFlow 将使用从源机器迁移的数据运行。
