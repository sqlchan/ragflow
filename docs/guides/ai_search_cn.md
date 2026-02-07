---
sidebar_position: 2
slug: /ai_search
---

# 搜索

进行 AI 搜索。

---

AI 搜索是单轮 AI 对话，使用预定义的检索策略（加权关键词相似度与加权向量相似度的混合搜索）以及系统默认的对话模型。不涉及知识图谱、自动关键词、自动问句等高级 RAG 策略。相关文本块会按相似度分数降序列在对话模型回复下方。

![Create search app](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/create_search_app.jpg)

![Search view](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/search_view.jpg)

:::tip 注意
调试对话助手时，可用 AI 搜索作为参考，验证模型设置与检索策略。
:::

## 前置条件

- 在**模型供应商**页已配置系统默认模型。
- 目标数据集已正确配置，且目标文档已完成解析。

## 常见问题

### AI 搜索与 AI 对话的主要区别？

对话是多轮 AI 交流，可自定义检索策略（混合搜索中可用加权重排序分数替代加权向量相似度）并选择对话模型。在 AI 对话中还可为具体场景配置知识图谱、自动关键词、自动问句等高级 RAG 策略。检索到的文本块不会随答案一起展示。
