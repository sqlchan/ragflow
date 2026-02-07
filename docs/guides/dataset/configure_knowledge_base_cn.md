---
sidebar_position: -10
slug: /configure_knowledge_base
---

# 配置数据集

RAGFlow 中大部分对话助手与智能体都基于数据集。每个数据集作为知识来源，将本地上传的文件以及 RAGFlow 文件系统中的文件引用*解析*为可供后续 AI 对话使用的“知识”。本指南介绍数据集功能的基本用法，包括：

- 创建数据集
- 配置数据集
- 搜索数据集
- 删除数据集

## 创建数据集

使用多个数据集可以构建更灵活、多样的问答。创建第一个数据集：

![create dataset](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/create_knowledge_base.jpg)

_每次创建数据集时，会在 **根目录/.knowledgebase** 下生成同名文件夹。_

## 配置数据集

下图是数据集的配置页。正确配置数据集对后续 AI 对话至关重要；例如选错嵌入模型或分块方式会导致语义损失或答非所问。

![dataset configuration](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/configure_knowledge_base.jpg)

本节涉及：

- 选择分块方式
- 选择嵌入模型
- 上传文件
- 解析文件
- 干预解析结果
- 运行检索测试

### 选择分块方式

RAGFlow 提供多种内置分块模板，适配不同版式与格式并尽量保持语义完整。在**解析类型**下的**内置**分块方式下拉框中选择与文件版式、格式匹配的模板。下表为各模板说明及兼容格式：

| **模板**   | 说明                                                                 | 文件格式                                                                                             |
|------------|----------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| General    | 按预设块 token 数连续分块。                                          | MD, MDX, DOCX, XLSX, XLS (Excel 97-2003), PPT, PDF, TXT, JPEG, JPG, PNG, TIF, GIF, CSV, JSON, EML, HTML |
| Q&A        | 针对问题检索相关信息并生成答案。                                      | XLSX, XLS (Excel 97-2003), CSV/TXT                                                                   |
| Resume     | 仅企业版，也可在 demo.ragflow.io 试用。                               | DOCX, PDF, TXT                                                                                       |
| Manual     |                                                                      | PDF                                                                                                  |
| Table      | 表格模式使用 TSI 技术进行高效数据解析。                               | XLSX, XLS (Excel 97-2003), CSV/TXT                                                                   |
| Paper      |                                                                      | PDF                                                                                                  |
| Book       |                                                                      | DOCX, PDF, TXT                                                                                       |
| Laws       |                                                                      | DOCX, PDF, TXT                                                                                       |
| Presentation |                                                                     | PDF, PPTX                                                                                            |
| Picture    |                                                                      | JPEG, JPG, PNG, TIF, GIF                                                                            |
| One        | 每个文档整体作为一块。                                               | DOCX, XLSX, XLS (Excel 97-2003), PDF, TXT                                                            |
| Tag        | 数据集作为其他数据集的标签集使用。                                    | XLSX, CSV/TXT                                                                                        |

也可在**文件**页为单个文件更换分块方式。

![change chunking method](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/change_chunking_method.jpg)

<details>
  <summary>自 v0.21.0 起，RAGFlow 支持通过摄入流水线自定义数据摄入与清洗流程。</summary>
   
  使用自定义数据流水线：

  1. 在**智能体**页点击 **+ 创建智能体** > **从空白创建**。
  2. 在弹窗中选择**摄入流水线**并命名，点击**保存**进入流水线画布。
  3. 配置完成后点击画布右上角**保存**。
  4. 进入数据集的**配置**页，在**摄入流水线**中选择**选择流水线**。
     
     *已保存的流水线会出现在下方下拉列表中。*

</details>

### 选择嵌入模型

嵌入模型将文本块转为向量。数据集一旦已有块则无法更换嵌入模型；要更换必须先删除该数据集中所有已有块，以保证同一数据集内文件使用*同一*嵌入模型（在同一向量空间比较）。

:::danger 重要
部分嵌入模型针对特定语言优化，用于其他语言时效果可能下降。
:::

### 上传文件

- RAGFlow 文件系统支持将同一文件关联到多个数据集，每个目标数据集仅保存文件引用。
- 在**知识库**中也可从本机向数据集单文件或批量上传（文件夹），此时数据集内保存的是文件副本。

虽然直接上传到数据集更省事，我们*强烈建议*先上传到 RAGFlow 文件系统再关联到目标数据集，这样在删除数据集或部分解析结果时不会误删原始文件。

### 解析文件

解析是数据集配置中的核心环节。在 RAGFlow 中，解析包含两方面：按文件版式分块，以及为这些块构建嵌入与全文（关键词）索引。选定分块方式与嵌入模型后即可解析：

![parse file](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/parse_file.jpg)

- 如上所示，可为单个文件选用不同的分块方式。
- 可为单个文件启用或禁用，从而更精细地控制基于数据集的 AI 对话。

### 干预解析结果

RAGFlow 支持查看分块结果并人工干预。步骤：

1. 点击已完成解析的文件查看分块结果（进入**块**页）。
2. 悬停每个块可快速预览。
3. 双击块文本可添加关键词、问句、标签或*手动*修改。
4. 在检索测试的**测试文本**中输入问句，验证配置是否达到预期。

（详见原文中的图片与说明。）

### 运行检索测试

RAGFlow 在对话中同时使用全文检索与向量检索的多路召回。在配置 AI 对话前，建议调整以下参数，确保目标信息能出现在答案中：

- 相似度阈值：低于该值的块会被过滤，默认 0.2。
- 向量相似度权重：向量相似度在总分数中的占比，默认 0.3。

详见 [运行检索测试](./run_retrieval_test.md)。

## 搜索数据集

截至 RAGFlow v0.23.1，搜索功能仍较基础，仅支持按数据集名称搜索。

![search dataset](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/search_datasets.jpg)

## 删除数据集

可以删除数据集。悬停目标数据集卡片上的三点菜单即可看到**删除**。删除后 **根目录/.knowledge** 下对应文件夹会**自动移除**。结果是：

- 直接上传到该数据集的文件会丢失；
- 通过文件系统创建的文件引用会消失，但引用所指向的原始文件仍保留。

![delete dataset](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/delete_datasets.jpg)
