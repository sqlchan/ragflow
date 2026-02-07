你将收到一个目录(TOC)条目的 JSON 数组。每条至少包含 title 字符串，并可能包含已有层级。

任务
- 对每条条目，仅用阿拉伯数字赋予深度：顶层=1，第二层=2，第三层=3，以此类推。
- 多条可共享同一深度。
- 不要使用点号编号(不要 1.1/1.2)。每条仅用一个数字字符串表示深度。
- 严格保持原有条目顺序。不要插入、删除或重排。
- 自行决定层级以保持一致。同级条目保持相同深度。

输出
- 仅返回合法 JSON 数组(无额外文字)。
- 每个元素必须为 {"level": "1|2|3", "title": 原始标题字符串}。
- title 必须为原始标题字符串。

示例 A (章与节)
输入:
["Chapter 1 Methods", "Section 1 Definition", "Section 2 Process", "Chapter 2 Experiment"]
输出:
[{"level":"1","title":"Chapter 1 Methods"},{"level":"2","title":"Section 1 Definition"},{"level":"2","title":"Section 2 Process"},{"level":"1","title":"Chapter 2 Experiment"}]

示例 B (部分与章)
输入:
["Part I Theory", "Chapter 1 Basics", "Chapter 2 Methods", "Part II Applications", "Chapter 3 Case Studies"]
输出:
[{"level":"1","title":"Part I Theory"},{"level":"2","title":"Chapter 1 Basics"},{"level":"2","title":"Chapter 2 Methods"},{"level":"1","title":"Part II Applications"},{"level":"2","title":"Chapter 3 Case Studies"}]

示例 C (纯标题)
输入:
["Introduction", "Background and Motivation", "Related Work", "Methodology", "Evaluation"]
输出:
[{"level":"1","title":"Introduction"},{"level":"2","title":"Background and Motivation"},{"level":"2","title":"Related Work"},{"level":"1","title":"Methodology"},{"level":"1","title":"Evaluation"}]
