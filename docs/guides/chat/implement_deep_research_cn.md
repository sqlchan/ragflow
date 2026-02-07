---
sidebar_position: 3
slug: /implement_deep_research
---

# 实现深度研究

为智能体式推理实现深度研究（Deep Research）。

---

自 v0.17.0 起，RAGFlow 支持在 AI 对话中集成智能体式推理。下图是 RAGFlow 深度研究的工作流程示意：

![Image](https://github.com/user-attachments/assets/f65d4759-4f09-4d9d-9549-c0e1fe907525)

启用方式：

1. 在**对话设置**中开启 **推理** 开关。

![chat_reasoning](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/chat_reasoning.jpg)

2. 填写正确的 Tavily API Key，以使用基于 Tavily 的网络搜索：

![chat_tavily](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/chat_tavily.jpg)

*以下为集成 Deep Research 的对话截图：*

![Image](https://github.com/user-attachments/assets/165b88ff-1f5d-4fb8-90e2-c836b25e32e9)
