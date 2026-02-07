---
sidebar_position: 37
slug: /transformer_component
---

# Transformer 组件

使用 LLM 从文本块中抽取信息的组件。

---

**Transformer** 组件对块进行索引并配置其在文档引擎中的存储格式。在摄入流水线中通常位于 **Indexer** 之前，也可串联多个 **Transformer**。

## 使用场景

当需要 LLM 从原始块中抽取新信息（如关键词、问句、元数据、摘要）时，**Transformer** 组件是必备的。

## 配置项

### Model（模型）

点击 **Model** 下拉打开模型配置窗口：选择对话模型（须在**模型供应商**页正确配置）；可为不同组件选用不同模型以提升灵活性或整体表现。**Creativity** 为 Temperature、Top P、Presence penalty、Frequency penalty 的快捷预设（即兴 / 精确 / 均衡）。还可单独设置 **Temperature**、**Top P**、**Presence penalty**、**Frequency penalty** 等参数。其余配置（如提取类型、输出变量等）见组件面板。
