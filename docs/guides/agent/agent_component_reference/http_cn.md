---
sidebar_position: 30
slug: /http_request_component
---

# HTTP 请求组件

用于调用远程服务的组件。

---

**HTTP 请求**组件通过填写 URL 与 HTTP 方法访问远程 API 或服务并接收响应。可自定义请求头、参数、代理与超时，支持 GET、POST、PUT 等方法。

## 前置条件

- 远程 API 或服务可访问。
- 若目标服务需要认证，请在请求头中添加 Token 或凭据。

## 配置项

### Url

必填。完整请求地址，例如 http://api.example.com/data。

### Method

HTTP 方法：GET、POST、PUT。

### Timeout

请求最大等待时间（秒），默认 60。

### Headers

可在此设置自定义 HTTP 头。详见组件面板。
