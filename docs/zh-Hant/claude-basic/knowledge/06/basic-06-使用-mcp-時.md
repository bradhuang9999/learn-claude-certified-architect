# 什麼情況適合使用 MCP？

```text
AI Host
  ├─ MCP Client → Jira MCP Server
  ├─ MCP Client → GitHub MCP Server
  └─ MCP Client → Docs MCP Server
```

伺服器以共同協定宣告能力；不同主機可用相同方式能力探索和呼叫。它適合跨多個 AI 應用程式重用工具、資源或提示詞；若只有單一應用程式內的簡單函式呼叫，直接 API 通常更容易部署與除錯，仍要比較授權、連線與維運成本。

採用前先確認它適用的工作範圍、可觀察的成功條件與失敗時的處理方式；若涉及外部狀態、機密資料或高影響決策，仍要加入權限檢查與人工覆核。
