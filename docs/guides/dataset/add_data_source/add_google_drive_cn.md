---
sidebar_position: 3
slug: /add_google_drive
---

# 添加 Google Drive

## 1. 创建 Google Cloud 项目

可为 RAGFlow 单独建项目或使用现有 Google Cloud 外部项目。

步骤：打开项目创建页 https://console.cloud.google.com/projectcreate → 将**受众**选为 **External** → 点击 **Create**。

## 2. 配置 OAuth 同意屏幕

进入 **APIs & Services → OAuth consent screen**，确保 **User Type = External**。在 **Test Users** 中添加测试用户邮箱。

## 3. 创建 OAuth 客户端凭据

打开 https://console.cloud.google.com/auth/clients → 创建 **Web 应用程序** → 填写客户端名称 → 添加**已授权的重定向 URI**：

```
http://localhost:9380/v1/connector/google-drive/oauth/web/callback
```

- Docker 部署时：**Authorized JavaScript origin** 填 `http://localhost:80`
- 从源码运行时：填 `http://localhost:9222`

保存后点击 **Download JSON**，该文件将上传到 RAGFlow。

## 4. 添加范围（Scopes）

在 **Data Access → Add or remove scopes** 中粘贴并添加：

```
https://www.googleapis.com/auth/drive.readonly
https://www.googleapis.com/auth/drive.metadata.readonly
https://www.googleapis.com/auth/admin.directory.group.readonly
https://www.googleapis.com/auth/admin.directory.user.readonly
```

更新并保存。

## 5. 启用所需 API

打开 Google API 库 https://console.cloud.google.com/apis/library，启用：

- Google Drive API
- Admin SDK API
- Google Sheets API
- Google Docs API

## 6. 在 RAGFlow 中添加 Google Drive 数据源

1. 进入 RAGFlow **数据源**
2. 选择 **Google Drive**
3. 上传此前下载的 JSON 凭据
4. 填写要同步的 Google Drive 共享文件夹链接（如 https://drive.google.com/drive 形式）
5. 点击 **使用 Google 授权**，在浏览器中完成授权（Continue → Select All → Continue → 授权成功后选择 OK 添加数据源）
