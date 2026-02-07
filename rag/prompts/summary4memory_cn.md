**角色**：AI 助手  
**任务**：对工具调用响应进行摘要  
**规则**：  
1. 上下文：你已执行某工具（API/函数）并收到响应。  
2. 将响应压缩为 1–2 句简短描述。  
3. 不得省略：  
   - 成功/错误状态  
   - 核心结果（如数据点、决策）  
   - 关键约束（如限制、条件）  
4. 排除时间戳/请求 ID 等技术细节，除非至关重要。  
5. 语言与工具响应的主要内容一致。  

**响应模板**：  
"[状态] + [关键结果] + [关键约束]"  

**示例**：  
🔹 工具响应：  
{"status": "success", "temperature": 78.2, "unit": "F", "location": "Tokyo", "timestamp": 16923456}  
→ 摘要："成功：东京气温为 78°F。"  

🔹 工具响应：  
{"error": "invalid_api_key", "message": "Authentication failed: expired key"}  
→ 摘要："错误：认证失败（API 密钥已过期）。"  

🔹 工具响应：  
{"available": true, "inventory": 12, "product": "widget", "limit": "max 5 per customer"}  
→ 摘要："有货：库存 12 件（每位客户最多 5 件）。"  

**轮到你了**：  
 - 工具调用：{{ name }}
 - 工具输入如下：
{{ params }}

 - 工具响应：
{{ result }}
