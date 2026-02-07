---
sidebar_position: 1
slug: /start_chat
---

# 开始 AI 对话

使用已配置的对话助手发起 AI 对话。

---

RAGFlow 中的对话基于一个或多个数据集。创建数据集、完成解析并[进行检索测试](../dataset/run_retrieval_test.md)后，即可开始 AI 对话。

## 开始 AI 对话

通过创建助手开始对话。

1. 点击页面中上方的 **Chat** 标签 **>** **创建助手**，打开**下一次对话**的**对话配置**弹窗。

   > RAGFlow 允许为每次对话选择不同的对话模型，同时可在**系统模型设置**中设置默认模型。

2. 配置助手相关设置：

   - **助手名称**：对话助手名称。每个助手对应一套唯一的“数据集 + 提示 + 混合检索配置 + 大模型设置”组合。
   - **空回复**：
     - 若希望 RAGFlow **仅基于**数据集作答，在此填写内容；当未检索到答案时会**统一**返回此处设置的内容。
     - 若希望未从数据集中检索到答案时由模型**自由发挥**，可留空，但可能产生幻觉。
   - **显示引用**：RAGFlow 的重要特性，默认开启。回复会清晰展示所依据的信息来源。
   - 选择对应数据集。可多选，但须保证使用相同嵌入模型，否则会报错。

3. 配置提示相关设置：

   - **系统**：填写发给 LLM 的系统提示，初期可保留默认。
   - **相似度阈值**：每条文本块的相似度“门槛”，默认 0.2。低于该分数的块不会进入最终回复。
   - **向量相似度权重**：默认 0.3。RAGFlow 使用混合分数评估相关性，该值表示向量相似度在混合分数中的权重。
     - 若**重排序模型**为空，混合分数由关键词相似度与向量相似度组成，关键词相似度默认权重为 1-0.3=0.7。
     - 若选择了**重排序模型**，混合分数由关键词相似度与重排序分数组成，重排序分数默认权重为 1-0.7=0.3。
   - **Top N**：送入 LLM 的文本块**最多**数量；即使检索到更多，也只取前 N 个。
   - **多轮优化**：利用多轮对话中的已有上下文优化用户问句，默认开启。开启会多消耗 LLM token 并明显增加回答时间。
   - **使用知识图谱**：检索时是否使用指定数据集中的知识图谱进行多跳问答。开启后会进行实体、关系、社区报告等迭代检索，检索时间显著增加。
   - **推理**：是否通过 Deepseek-R1/OpenAI o1 等推理流程生成答案。开启后，对话模型在遇到未知主题时会自动启用 Deep Research，动态搜索外部知识并通过推理生成最终答案。
   - **重排序模型**：选择使用的重排序模型，默认为空。
     - 为空时混合分数使用关键词相似度与向量相似度，向量相似度默认权重 1-0.7=0.3。
     - 选择后混合分数使用关键词相似度与重排序分数，重排序分数默认权重 1-0.7=0.3。
   - [跨语言搜索](../../references/glossary.mdx#cross-language-search)：可选。从下拉中选择一个或多个目标语言，系统默认对话模型会将查询翻译成所选语言，以提升跨语言语义匹配效果。
     - 选择目标语言时请确保数据集中包含该语言，以保证检索有效。
     - 不选择时仅在查询语言下检索，可能漏掉其他语言的相关信息。
   - **变量**：系统提示中使用的变量（键）。`{knowledge}` 为保留变量。点击**添加**可为系统提示增加更多变量。
      - 若不熟悉**变量**逻辑，可保持默认。
      - 自 v0.17.2 起，若在此添加了自定义变量，传入其值的**唯一**方式为调用：
         - HTTP 接口 [与对话助手对话](../../references/http_api_reference.md#converse-with-chat-assistant)，或
         - Python 接口 [与对话助手对话](../../references/python_api_reference.md#converse-with-chat-assistant)。

4. 配置模型相关设置：

   - **模型**：选择对话模型。即使已在**系统模型设置**中选了默认对话模型，仍可为当前对话选择其他模型。
   - **创造性**：对应 **Temperature**、**Top P**、**Presence penalty**、**Frequency penalty** 的快捷预设，表示模型自由度。**即兴**、**精确**、**均衡** 对应不同组合。
      - **即兴**：回答更随机、有创意。
      - **精确**：（默认）回答更保守、稳定。
      - **均衡**：介于两者之间。
   - **Temperature**：输出随机程度，默认 0.1。值越低越确定，越高越多样；为 0 时相同提示得到相同输出。
   - **Top P**：核采样，减少重复与不自然文本，默认 0.3。
   - **Presence penalty**：鼓励回复中使用更多样的 token，默认 0.4。
   - **Frequency penalty**：抑制重复用词，默认 0.7。

5. 开始对话：

   ![chat_thermal_solution](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/chat_thermal_solution.jpg)

:::tip 注意

1. 点击答案上方的灯泡图标可查看展开后的系统提示：

   ![prompt_display](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/prompt_display.jpg)

   *灯泡图标仅对当前对话可用。*

2. 在展开的提示中向下滚动可查看各步骤耗时：

   ![time_elapsed](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/time_elapsed.jpg)
:::

## 更新已有对话助手设置

![chat_setting](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/chat_setting.jpg)

## 将对话能力集成到应用或网页

RAGFlow 提供 HTTP 与 Python API，便于将能力集成到您的应用中。可参阅：

- [获取 RAGFlow API Key](../../develop/acquire_ragflow_api_key.md)
- [HTTP API 参考](../../references/http_api_reference.md)
- [Python API 参考](../../references/python_api_reference.md)

也可通过 iframe 将已创建的对话助手嵌入第三方网页：

1. 操作前须先[获取 API Key](../../develop/acquire_ragflow_api_key.md)，否则会报错。
2. 悬停目标对话助手 **>** **编辑**，在**iframe** 窗口中复制嵌入代码。
3. 将 iframe 代码嵌入您的网页。

![chat-embed](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/embedded_chat_app.jpg)
