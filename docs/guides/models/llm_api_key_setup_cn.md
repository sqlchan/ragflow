---
sidebar_position: 1
slug: /llm_api_key_setup
---

# 配置模型 API Key

RAGFlow 与在线 AI 模型交互需要 API Key。本指南说明如何在 RAGFlow 中配置模型 API Key。

## 获取模型 API Key

RAGFlow 支持多数主流 LLM，完整列表请参阅 [支持的模型](../../references/supported_models.mdx)。您需要到对应厂商处申请 API Key；多数厂商会为新账号提供试用额度或限时免费额度。若您使用的在线 LLM 不在列表中，欢迎[提交功能请求](https://github.com/infiniflow/ragflow/issues/new?assignees=&labels=feature+request&projects=&template=feature_request.yml&title=%5BFeature+Request%5D%3A+)；若有自建或本地部署模型，可通过 [Ollama、Xinference 或 LocalAI 绑定](./deploy_local_llm.mdx)。

## 配置模型 API Key

有两种方式：

- 在启动 RAGFlow 前于 **service_conf.yaml.template** 中配置。
- 登录 RAGFlow 后在**模型供应商**页配置。

### 在启动前配置

1. 打开 **./docker/ragflow**（或项目内对应 docker 配置目录）。
2. 找到 **user_default_llm** 条目：填写 `factory`（所选 LLM）、`api_key`（您的 Key）；若通过代理访问远程服务，填写 `base_url`。
3. 重启系统使配置生效。
4. 登录 RAGFlow 后，在**模型供应商**页的**已添加模型**中应能看到所选模型。

### 登录后配置

:::caution 警告
登录 RAGFlow 后，通过 **service_conf.yaml.template** 修改模型 API Key 将不再生效。
:::

登录后*仅能*在**模型供应商**页配置：

1. 点击页面右上角 Logo **>** **模型供应商**。
2. 在**待添加模型**中找到对应模型卡片，点击**添加模型**。
3. 粘贴 API Key；若使用代理，填写 base URL。
4. 点击 **OK** 保存。
