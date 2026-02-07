---
sidebar_position: 20
slug: /migrate_to_single_bucket_mode
---

# 从多桶模式迁移到单桶模式

默认情况下，RAGFlow 会为每个知识库（数据集）创建一个桶，并为每个用户文件夹创建一个桶。在以下场景可能带来问题：

- 云厂商按桶计费
- IAM 策略限制创建桶数量
- 希望所有数据集中在一个桶内，通过目录结构组织

**单桶模式**允许将 RAGFlow 配置为使用带目录结构的单个桶，而不是多个桶。

:::info 致谢
本文由社区贡献者 [arogan178](https://github.com/arogan178) 贡献。我们可能不会主动维护本文档。
:::

## 工作原理

### 默认模式（多桶）

```
bucket: kb_12345/
  └── document_1.pdf
bucket: kb_67890/
  └── document_2.pdf
bucket: folder_abc/
  └── file_3.txt
```

### 单桶模式（使用 prefix_path）

```
bucket: ragflow-bucket/
  └── ragflow/
      ├── kb_12345/
      │   └── document_1.pdf
      ├── kb_67890/
      │   └── document_2.pdf
      └── folder_abc/
          └── file_3.txt
```

## 配置

### MinIO 配置

编辑 `service_conf.yaml` 或设置环境变量：

```yaml
minio:
  user: "your-access-key"
  password: "your-secret-key"
  host: "minio.example.com:443"
  bucket: "ragflow-bucket" # 默认桶名
  prefix_path: "ragflow" # 可选前缀路径
```

或使用环境变量：

```bash
export MINIO_USER=your-access-key
export MINIO_PASSWORD=your-secret-key
export MINIO_HOST=minio.example.com:443
export MINIO_BUCKET=ragflow-bucket
export MINIO_PREFIX_PATH=ragflow
```

### S3 配置（已支持）

```yaml
s3:
  access_key: "your-access-key"
  secret_key: "your-secret-key"
  endpoint_url: "https://s3.amazonaws.com"
  bucket: "my-ragflow-bucket"
  prefix_path: "production"
  region: "us-east-1"
```

## IAM 策略示例

使用单桶模式时，只需对一个桶授予权限：

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:*"],
      "Resource": [
        "arn:aws:s3:::ragflow-bucket",
        "arn:aws:s3:::ragflow-bucket/*"
      ]
    }
  ]
}
```

## 从多桶迁移到单桶

若从多桶模式迁移到单桶模式：

1. **设置环境变量**以应用新配置
2. **重启 RAGFlow** 服务
3. **迁移现有数据**（可选）：

```bash
# 使用 mc（MinIO Client）示例
mc alias set old-minio http://old-minio:9000 ACCESS_KEY SECRET_KEY
mc alias set new-minio https://new-minio:443 ACCESS_KEY SECRET_KEY

# 列出所有知识库桶
mc ls old-minio/ | grep kb_ | while read -r line; do
    bucket=$(echo $line | awk '{print $5}')
    # 将每个桶复制到新结构
    mc cp --recursive old-minio/$bucket/ new-minio/ragflow-bucket/ragflow/$bucket/
done
```

## 模式切换

### 启用单桶模式

```yaml
minio:
  bucket: "my-single-bucket"
  prefix_path: "ragflow"
```

### 关闭（使用多桶模式）

```yaml
minio:
  # 将 bucket 和 prefix_path 留空或注释掉
  # bucket: ''
  # prefix_path: ''
```

## 故障排查

### 问题：Access Denied 错误

**解决**：确认 IAM 策略对配置中指定的桶授予了访问权限。

### 问题：切换模式后找不到文件

**解决**：两种模式的路径结构不同，需要迁移现有数据。

### 问题：HTTPS 连接失败

**解决**：确认 MinIO 连接中设置了 `secure: True`（端口 443 时会自动处理）。

## 支持的存储后端

- ✅ **MinIO** - 完整支持单桶模式
- ✅ **AWS S3** - 完整支持单桶模式
- ✅ **阿里云 OSS** - 完整支持单桶模式
- ✅ **Azure Blob** - 使用基于容器的结构（范式不同）
- ⚠️ **OpenDAL** - 取决于底层存储后端

## 性能考虑

- **单桶模式**在列桶操作上可能略优
- **多桶模式**在大规模部署时隔离与组织更好
- 请根据实际需求与基础设施限制选择
