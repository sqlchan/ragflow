---
sidebar_position: -3
slug: /select_pdf_parser
---

# 选择 PDF 解析器

为 PDF 解析选择视觉模型。

---

RAGFlow 并非一刀切，支持更深度定制以应对复杂场景。自 v0.17.0 起，RAGFlow 将 **PDF 文件**的 DeepDoc 数据抽取与分块方式解耦，便于您根据需求在 OCR（光学字符识别）、TSR（表格结构识别）、DLR（文档版式识别）等任务上自主选择视觉模型，在速度与效果间取得平衡。若 PDF 仅含纯文本，可选择 **Naive** 跳过上述任务以缩短解析时间。

![data extraction](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/data_extraction.jpg)

## 前置条件

- 仅当选择支持 PDF 的分块方式时才会出现 PDF 解析器下拉框，包括：**General**、**Manual**、**Paper**、**Book**、**Laws**、**Presentation**、**One**。
- 使用第三方视觉模型解析 PDF 时，须在**模型供应商**页的**设置默认模型**中配置默认 VLM。

## 快速开始

1. 在数据集的**配置**页选择分块方式（如 **General**），**PDF 解析器**下拉框会出现。
2. 选择最符合场景的选项：

- **DeepDoc**：（默认）对 PDF 执行 OCR、TSR、DLR 的默认视觉模型，可能较耗时。
- **Naive**：若 PDF *全部*为纯文本，可跳过 OCR、TSR、DLR。
- [MinerU](https://github.com/opendatalab/MinerU)：（实验性）将 PDF 转为机器可读格式的开源工具。
- [Docling](https://github.com/docling-project/docling)：（实验性）面向 Gen AI 的文档处理开源工具。
- 来自某模型供应商的第三方视觉模型。

:::danger 重要
自 v0.22.0 起，RAGFlow 将 MinerU（≥ 2.6.3）作为多后端可选的 PDF 解析器。RAGFlow 仅作为 MinerU 的*远程客户端*，调用 MinerU API 解析文档并读取返回文件。使用方式：
:::

1. 准备可访问的 MinerU API 服务（FastAPI 服务）。
2. 在 **.env** 或界面**模型供应商**页中配置 RAGFlow 为 MinerU 客户端：
   - `MINERU_APISERVER`：MinerU API 地址（如 `http://mineru-host:8886`）。
   - `MINERU_BACKEND`：MinerU 后端（如 `"pipeline"`（默认）、`"vlm-http-client"` 等，见原文）。
   - `MINERU_SERVER_URL`：（可选）下游 vLLM HTTP 服务地址，当 `MINERU_BACKEND` 为 `"vlm-http-client"` 时使用。
   - `MINERU_OUTPUT_DIR`：（可选）摄入前存放 MinerU 输出（zip/JSON）的本地目录。
   - `MINERU_DELETE_OUTPUT`：使用临时目录时是否删除临时输出（1 删除，0 保留）。
3. 在 Web 界面进入数据集**配置**页的**摄入流水线**：若使用**内置**分块方式，确保支持 PDF 后在下拉框中选择 **MinerU**；若使用自定义摄入流水线，则在 **Parser** 组件的 **PDF 解析器**处选择 **MinerU**。

:::note
所有 MinerU 环境变量均为可选。设置后会在首次使用时为租户自动配置 MinerU OCR 模型。若不想自动配置，可不设环境变量，仅在界面**模型供应商**页配置 MinerU。
:::

:::caution 警告
第三方视觉模型标记为**实验性**，因我们尚未对上述数据抽取任务做完整测试。
:::

## 常见问题

### 何时选 DeepDoc、何时选第三方视觉模型？

若 PDF 包含版式化或图像中的文字而非纯文本，应使用视觉模型做抽取。DeepDoc 为默认视觉模型但可能较慢；可根据需求与硬件选择更轻量或更高性能的 VLM。

### 能否用视觉模型解析 DOCX？

不能。该下拉框仅针对 PDF。需要此功能时请先将 DOCX 转为 PDF。
