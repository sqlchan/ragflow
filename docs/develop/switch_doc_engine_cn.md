---
sidebar_position: 3
slug: /switch_doc_engine
---

# 切换文档引擎

将文档引擎从 Elasticsearch 切换为 Infinity。

---

RAGFlow 默认使用 Elasticsearch 存储全文与向量。若要切换为 [Infinity](https://github.com/infiniflow/infinity/)，请按以下步骤操作：

:::caution 警告
在 Linux/arm64 机器上切换至 Infinity 尚未官方支持。
:::

1. 停止所有运行中的容器：

   ```bash
   $ docker compose -f docker/docker-compose.yml down -v
   ```

:::caution 警告
`-v` 会删除 Docker 容器卷，现有数据将被清空。
:::

2. 在 **docker/.env** 中将 `DOC_ENGINE` 设为 `infinity`。

3. 启动容器：

   ```bash
   $ docker compose -f docker-compose.yml up -d
   ```
