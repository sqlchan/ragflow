---
sidebar_position: 2
slug: /release_notes
---

# 版本发布说明

最新版本中的重要功能、改进与缺陷修复。

## v0.23.1

发布于 2025 年 12 月 31 日。

### 修复问题

- 修复存在空记忆对象时 RAGFlow 服务无法启动的问题，并修正无法删除新建空 Memory 的问题。
- 改进选择后各记忆类型的记忆抽取稳定性。
- 修复 MDX 文件解析支持。

### 数据源

- GitHub
- Gitlab
- Asana
- IMAP

## v0.23.0

发布于 2025 年 12 月 27 日。

### 新功能

- 记忆
   - 实现**记忆**接口用于管理记忆。
   - 支持通过**检索**或**消息**组件配置上下文。
- 智能体
   - 通过重构底层架构提升**智能体**组件性能。
   - **智能体**组件现可输出结构化数据供下游组件使用。
   - 支持通过 webhook 触发智能体执行。
   - 支持语音输入/输出。
   - 支持为每个**智能体**组件配置多个**检索**组件。
- 摄入流水线
  - 支持在**Transformer**组件中提取目录以提升长上下文 RAG 表现。
- 数据集
   - 支持为图片与表格配置上下文窗口。
   - 引入父子分块策略。
   - 支持在文件解析时自动生成元数据。
- 对话：支持语音输入。

### 改进

- 将 RAGFlow 文档引擎 [Infinity](https://github.com/infiniflow/infinity) 升级至 v0.6.15（向后兼容）。

### 数据源

- Google Cloud Storage
- Gmail
- Dropbox
- WebDAV
- Airtable

### 模型支持

- GPT-5.2、GPT-5.2 Pro、GPT-5.1、GPT-5.1 Instant
- Claude Opus 4.5
- MiniMax M2
- GLM-4.7
- MinerU 配置界面
- AI Badgr（模型供应商）

### API 变更

#### HTTP API

- [与智能体对话](./references/http_api_reference.md#converse-with-agent) 返回完整执行追踪日志。
- [创建对话补全](./references/http_api_reference.md#create-chat-completion) 支持基于元数据过滤。
- [与对话助手对话](./references/http_api_reference.md#converse-with-chat-assistant) 支持基于元数据过滤。

## v0.22.1

发布于 2025 年 11 月 19 日。

### 改进

- 智能体：支持导出 Word 或 Markdown 格式；新增**列表操作**组件与**变量聚合器**组件。
- 数据源：支持 S3 兼容数据源（如 MinIO）；新增与 JIRA 的数据同步。
- 继续 redesign **个人中心**页布局。
- 将 Flask 从同步升级为异步，提升并发并避免请求上游 LLM 时的阻塞。

### 修复问题

- v0.22.0 问题：在使用 `-full` 版 RAGFlow 且数据集中含有用内置模型解析过的文件时，用户无法解析新上传文件或切换嵌入模型。
- Word 文档中图片拼接问题 [#11310](https://github.com/infiniflow/ragflow/pull/11310)。
- 对话历史中图文混排显示不正确。

### 新增支持模型

- Gemini 3 Pro Preview

## v0.22.0

发布于 2025 年 11 月 12 日。

### 破坏性变更

:::danger 重要
自本版本起仅提供 slim 版（不含嵌入模型）Docker 镜像，且镜像标签不再带 `-slim` 后缀。
:::

### 新功能

- 数据集：支持从五种在线源（AWS S3、Google Drive、Notion、Confluence、Discord）同步数据；RAPTOR 可在整个数据集或单文档上构建。
- 摄入流水线：**Parser** 组件支持 [Docling 文档解析](https://github.com/docling-project/docling)。
- 推出新的管理 Web UI 仪表盘，用于用户管理与服务状态监控。
- 智能体：支持结构化输出；**检索**组件支持元数据过滤；引入**变量聚合器**组件，支持数据操作与会话变量定义。

### 改进

- 智能体：**等待响应**组件支持可视化前一组件输出。
- 重塑模型供应商页。
- 将文档引擎 Infinity 升级至 v0.6.5。

### 新增模型

- Kimi-K2-Thinking

### 新智能体模板

- 交互式智能体：结合实时用户反馈动态优化输出。

---

*更多历史版本（v0.21.x～v0.5.0）的完整说明请参阅英文版 [release_notes.md](./release_notes.md)。*
