---
sidebar_position: 7
slug: /enable_raptor
---

# 启用 RAPTOR

一种用于长上下文知识检索与摘要的递归抽象方法，在整体语义理解与细节之间取得平衡。

---

RAPTOR（Recursive Abstractive Processing for Tree Organized Retrieval）来自[2024 年论文](https://arxiv.org/html/2401.18059v1)，是一种增强的文档预处理技术。针对多跳问答，RAPTOR 对文档块进行递归聚类与摘要，构建层次化树结构，从而在长文档上实现更贴合上下文的检索。RAGFlow 自 v0.6.0 起在数据抽取与索引之间集成了 RAPTOR 文档聚类，作为数据预处理流水线的一部分，如图所示。

![document_clustering](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/document_clustering_as_preprocessing.jpg)

结合 RAPTOR 检索与内置分块和/或其他 RAG 方法，可进一步提升需要多步推理的问答准确率。

:::danger 警告
启用 RAPTOR 会消耗较多内存、算力和 token。
:::

## 基本原理

文档被分块后，按语义相似度（而非原文顺序）对块进行聚类，再由系统默认对话模型将每个簇摘要为更高层的块。该过程递归进行，自底向上形成多级摘要的树结构。初始块为叶节点（图中蓝色），最终汇总为根节点（图中橙色）。递归聚类与摘要同时提供整体理解（根节点）与细粒度信息（叶节点），满足多跳问答需求。

## 适用场景

涉及复杂、多步推理的多跳问答中，问题与答案之间常存在语义鸿沟，仅用问句搜索往往无法召回构成正确答案的相关块。RAPTOR 通过为对话模型提供更丰富、更贴合上下文的块进行摘要，在保留细节的同时获得整体理解。

:::tip 注意
知识图谱也可用于多跳问答。详见 [构建知识图谱](./construct_knowledge_graph.md)。两种方式可择一或同时使用，但须了解其内存、算力与 token 成本。
:::

## 前置条件

使用系统默认对话模型对聚类内容进行摘要。操作前请确保已正确配置对话模型。

## 配置项

RAPTOR 默认关闭。在数据集的**配置**页手动开启**使用 RAPTOR 增强检索**即可启用。

### Prompt

以下提示将*递归*用于簇摘要，`{cluster_content}` 为内部参数。建议暂时保持默认，后续会更新设计。

### Max token

每个摘要块的最大 token 数。默认 256，上限 2048。

### Threshold

RAPTOR 按语义相似度聚类。**Threshold** 为块被分到同一簇所需的最小相似度。默认 0.1，上限 1。值越大每簇块越少，越小则越多。

### Max cluster

最大簇数量。默认 64，上限 1024。

### Random seed

随机种子。点击 **+** 可更改种子值。

## 快速开始

1. 进入数据集**配置**页，按需设置 Prompt、Max token、Threshold、Max cluster（均为可选）。
2. 进入**文件**页，点击右上角**生成**，在下拉中选择 **RAPTOR** 启动构建。需要时可点击暂停按钮中止。
3. 回到**配置**页：构建完成后 **RAPTOR** 字段会由「未生成」变为「某时间戳已生成」。可点击右侧回收站删除。
4. RAPTOR 树结构生成后，对话助手与**检索**智能体组件会默认使用其进行检索。
