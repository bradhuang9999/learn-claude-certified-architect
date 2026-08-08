# 將工具提供給 Claude 是什麼？

客戶端將 MCP 工具的：

- 名稱；
- 說明；
- 輸入結構描述

轉為 Claude API 的工具定義。Claude 回傳 `tool_use` 後，主機根據工具名稱找到
對應 MCP 客戶端，呼叫伺服器，再將結果包成 `tool_result`。
