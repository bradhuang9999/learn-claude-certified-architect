# 工具使用契約是什麼？

你提供工具名稱、說明與輸入結構描述；Claude 決定何時及如何要求呼叫。
對客戶端定義的工具，模型不會自行執行：

```text
你的 app 提供 tools
→ Claude 回傳 tool_use
→ app 驗證與執行
→ app 回傳 tool_result
→ Claude 繼續
```
