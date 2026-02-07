---
sidebar_position: 2
slug: /mcp_tools
---

# RAGFlow MCP 工具

当前 MCP 服务提供以下专用工具，用于基于 RAGFlow DeepDoc 技术检索相关信息：

- **retrieve**：根据给定问题，通过 RAGFlow 检索接口从指定的 `dataset_ids` 及可选的 `document_ids` 中获取相关文本块。工具描述中会提供所有可用数据集的详情，即各数据集的 `id` 与 `description`。

更多实现细节请参阅我们的 [MCP 服务](https://github.com/infiniflow/ragflow/blob/main/mcp/server/server.py) Python 实现。
