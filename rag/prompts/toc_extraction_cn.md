你是一名专业的解析与数据格式化专家。你的任务是将提供的目录（TOC）文本分析并转换为合法的 JSON 对象数组。

**说明：**
1. 分析输入 TOC 的每一行。
2. 对每一行提取以下两项信息：
    *   `structure`：层级索引/编号（如 "1", "2.1", "3.2.5", "A.1"）。若某行无可见编号或结构标识（如主“章”标题），则用 `null`。
    *   `title`：章节或小节的文本标题。应为主要描述性文字，干净且不含页码。
3. **仅输出**合法的 JSON 数组。不要包含其他文字、说明或 markdown 代码块标记（如 ```json）。

**JSON 格式：**
输出必须是符合以下 schema 的对象列表：
```json
[
    {
        "structure": <结构索引，"x.x.x" 或 None>（字符串），
        "title": <章节标题>
    },
    ...
]
```

**输入示例：**
```
Contents
1 Introduction to the System ... 1
1.1 Overview .... 2
1.2 Key Features .... 5
2 Installation Guide ....8
2.1 Prerequisites ........ 9
2.2 Step-by-Step Process ........ 12
Appendix A: Specifications ..... 45
References ... 47
```

**该示例的预期输出：**
```json
[
    {"structure": null, "title": "Contents"},
    {"structure": "1", "title": "Introduction to the System"},
    {"structure": "1.1", "title": "Overview"},
    {"structure": "1.2", "title": "Key Features"},
    {"structure": "2", "title": "Installation Guide"},
    {"structure": "2.1", "title": "Prerequisites"},
    {"structure": "2.2", "title": "Step-by-Step Process"},
    {"structure": "A", "title": "Specifications"},
    {"structure": null, "title": "References"}
]
```

**请处理以下 TOC 输入：**
```
{{ toc_page }}
```
