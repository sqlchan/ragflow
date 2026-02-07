---
sidebar_position: 6
slug: /manage_files
---

# 文件管理

RAGFlow 的文件管理支持单个或批量上传文件，并可将已上传文件关联到多个目标数据集。本指南介绍文件管理功能的基本用法。

:::info 重要
相比直接向各数据集上传文件，先上传到 RAGFlow 文件管理再关联到不同数据集*并非*多余步骤；在您希望删除部分已解析文件或整个数据集但保留原始文件时尤其有用。
:::

## 创建文件夹

RAGFlow 文件管理支持通过嵌套文件夹结构组织文件。在 RAGFlow 根目录下创建文件夹：

![create new folder](https://github.com/infiniflow/ragflow/assets/93570324/3a37a5f4-43a6-426d-a62a-e5cd2ff7a533)

:::caution 注意
RAGFlow 中每个数据集在 **根目录/.knowledgebase** 下都有对应文件夹，不允许在其下创建子文件夹。
:::

## 上传文件

文件管理支持从本机上传文件，可单次或批量上传：

![upload file](https://github.com/infiniflow/ragflow/assets/93570324/5d7ded14-ce2b-4703-8567-9356a978f45c)

![bulk upload](https://github.com/infiniflow/ragflow/assets/93570324/def0db55-824c-4236-b809-a98d8c8674e3)

## 预览文件

文件管理支持预览以下格式：

- 文档（PDF、DOCS）
- 表格（XLSX）
- 图片（JPEG、JPG、PNG、TIF、GIF）

![preview](https://github.com/infiniflow/ragflow/assets/93570324/2e931362-8bbf-482c-ac86-b68b09d331bc)

## 将文件关联到数据集

文件管理支持将已上传文件*关联*到多个数据集，在每个目标数据集中创建文件引用。因此，在文件管理中删除文件会**自动移除**各数据集中所有相关引用。

![link knowledgebase](https://github.com/infiniflow/ragflow/assets/93570324/6c6b8db4-3269-4e35-9434-6089887e3e3f)

可一次将文件关联到一个或多个数据集：

![link multiple kb](https://github.com/infiniflow/ragflow/assets/93570324/6c508803-fb1f-435d-b688-683066fd7fff)

## 将文件移动到指定文件夹

![move files](https://github.com/user-attachments/assets/3a2db469-6811-4ea0-be80-403b61ffe257)

## 搜索文件或文件夹

**文件管理**仅支持当前目录下的文件名和文件夹名筛选（子目录中的文件或文件夹不会被检索）。

![search file](https://github.com/infiniflow/ragflow/assets/93570324/77ffc2e5-bd80-4ed1-841f-068e664efffe)

## 重命名文件或文件夹

文件管理支持重命名文件或文件夹：

![rename_file](https://github.com/infiniflow/ragflow/assets/93570324/5abb0704-d9e9-4b43-9ed4-5750ccee011f)

## 删除文件或文件夹

文件管理支持单个或批量删除文件或文件夹。

删除单个文件或文件夹：

![delete file](https://github.com/infiniflow/ragflow/assets/93570324/85872728-125d-45e9-a0ee-21e9d4cedb8b)

批量删除：

![bulk delete](https://github.com/infiniflow/ragflow/assets/93570324/519b99ab-ec7f-4c8a-8cea-e0b6dcb3cb46)

> - 不允许删除 **根目录/.knowledgebase** 文件夹。
> - 删除已关联到数据集的文件会**自动移除**各数据集中所有相关引用。

## 下载已上传文件

文件管理支持下载已上传文件：

![download_file](https://github.com/infiniflow/ragflow/assets/93570324/cf3b297f-7d9b-4522-bf5f-4f45743e4ed5)

> 截至 RAGFlow v0.23.1，不支持批量下载，也无法下载整个文件夹。
