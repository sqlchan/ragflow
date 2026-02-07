---
sidebar_position: 32
slug: /chunker_token_component
---

# Token 分块器组件

按最大 token 限制并利用分隔符寻找最佳断点，将文本切分为块。

---

**Token 分块器**在建议的最大 token 长度内、在分隔符处切分，生成语义合理的块，将长文本切成合适大小。

## 使用场景

**Token 分块器**为可选，通常紧接在 **Parser** 或 **标题分块器**之后。

## 配置项

### Recommended chunk size（建议块大小）

每个块的建议最大 token 数。在分隔符处切块；若在遇到分隔符前已达该限制，则在该处切块。

### Overlapped percent（重叠比例 %）

块与块之间的重叠比例。适当重叠有助于语义连贯，同时避免为 LLM 产生过多冗余。默认 0，最大 30%。

### Delimiters（分隔符）

默认 `\n`。可点击右侧回收站删除，或 **+ Add** 添加分隔符。

### Output（输出）

**Token 分块器**输出的全局变量名，供流水线后续组件引用。默认：`chunks`，类型：`Array<Object>`。
