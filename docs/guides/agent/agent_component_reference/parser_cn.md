---
sidebar_position: 30
slug: /parser_component
---

# Parser 组件

为数据集设置解析规则的组件。

---

**Parser** 组件会出现在摄入流水线画布上，且为所有摄入流水线所必需。类似传统 ETL 的**抽取**阶段，**Parser** 定义各类文件如何被解析为结构化数据。点击组件可打开配置面板，在其中为不同文件类型设置解析规则。

## 配置项

在配置面板中可添加多个解析器、设置对应解析规则或删除不需要的解析器。请确保解析器集合覆盖所需全部文件类型，否则在数据集**文件**页选择该流水线时会报错。

**Parser** 支持的文件类型包括：PDF；表格（XLSX, XLS, CSV）；图片（PNG, JPG, JPEG, GIF, TIF）；邮件（EML）；文本与标记（TXT, MD, MDX, HTML, JSON）；Word（DOCX）；PowerPoint（PPTX, PPT）；音频（MP3, WAV）；视频（MP4, AVI, MKV）。

### PDF 解析器

PDF 解析器输出为 `json`。在 PDF 解析器中可选择：DeepDoc（默认，对复杂 PDF 执行 OCR、TSR、DLR，可能较耗时）；Naive（若全部为纯文本可跳过上述任务）；MinerU、Docling（实验性）；或第三方视觉模型。自 v0.22.0 起 RAGFlow 作为 MinerU 的远程客户端调用其 API，使用前需配置 MinerU 服务与相关环境变量。详见 [选择 PDF 解析器](../../dataset/select_pdf_parser.md)。
