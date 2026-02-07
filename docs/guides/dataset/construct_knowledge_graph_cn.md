---
sidebar_position: 8
slug: /construct_knowledge_graph
---

# 构建知识图谱

为数据集生成知识图谱。

---

为增强多跳问答，RAGFlow 在数据抽取与索引之间增加了知识图谱构建步骤，如下图所示。该步骤在已有分块基础上生成额外类型的块。

![Image](https://github.com/user-attachments/assets/1ec21d8e-f255-4d65-9918-69b72dfa142b)

自 v0.16.0 起，RAGFlow 支持在数据集级别构建知识图谱，从而在数据集内多文件间构建*统一*图谱。新上传文件开始解析时，图谱会自动更新。

:::danger 警告
构建知识图谱会消耗较多内存、算力和 token。
:::

## 适用场景

知识图谱尤其适合涉及*嵌套*逻辑的多跳问答，在书籍或实体与关系复杂的作品上优于传统抽取方式。

:::tip 注意
RAPTOR（树状组织的递归抽象处理检索）也可用于多跳问答。详见 [启用 RAPTOR](./enable_raptor.md)。两种方式可择一或同时使用，但须了解其内存、算力与 token 成本。
:::

## 前置条件

使用系统默认对话模型生成知识图谱。操作前请确保已正确配置对话模型。

![Set default models](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/set_default_models.jpg)

## 配置项

### 实体类型（*必填*）

从数据集中抽取的实体类型。默认包含 **organization**、**person**、**event**、**category**。可根据数据集增删类型。

### 方法

构建知识图谱所采用的方法：

- **General**：使用 [GraphRAG](https://github.com/microsoft/graphrag) 的提示抽取实体与关系。
- **Light**：（默认）使用 [LightRAG](https://github.com/HKUDS/LightRAG) 的提示抽取实体与关系，token、内存与算力消耗更少。

### 实体消歧

是否启用实体消歧（可理解为实体去重）。启用后 LLM 会合并相似实体（如「2025」与「the year of 2025」、「IT」与「Information Technology」），以构建更有效的图谱。默认关闭；启用会消耗更多 token。

### 社区报告

知识图谱中，社区是由关系连接的实体簇。可让 LLM 为每个社区生成摘要（社区报告）。此选项控制是否生成社区报告。默认不生成；生成会消耗更多 token。

## 快速开始

1. 进入数据集的**配置**页，设置实体类型（必填）及方法、实体消歧、社区报告（可选）。
2. 进入**文件**页，点击右上角**生成**，在下拉中选择**知识图谱**启动构建。需要时可点击下拉中的暂停按钮中止。
3. 回到**配置**页：构建完成后**知识图谱**字段会由「未生成」变为「某时间戳已生成」。可点击字段右侧回收站删除。
4. 使用已构建的知识图谱：在对话应用的**对话设置**中开启**使用知识图谱**；若使用智能体，在**检索**组件中指定数据集并开启**使用知识图谱**。

## 常见问题

### 删除相关文件后知识图谱会自动更新吗？

不会。只有重新为数据集生成知识图谱后才会更新。

### 如何删除已生成的知识图谱？

在数据集**配置**页找到**知识图谱**字段，点击右侧回收站按钮。

### 知识图谱存在哪里？

知识图谱的所有块存储在 RAGFlow 的文档引擎中：Elasticsearch 或 [Infinity](https://github.com/infiniflow/infinity)。

### 能否导出知识图谱？

目前不支持导出。若该功能对您很重要，欢迎[提交 issue](https://github.com/infiniflow/ragflow/issues) 说明使用场景与重要性。
