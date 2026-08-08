# 沒有 MCP 時是什麼？

假設三個 AI 主機都要連接 Jira、GitHub 和公司文件：

```text
Host A → Jira 專用整合
Host A → GitHub 專用整合
Host A → Docs 專用整合
Host B → 再寫三套
Host C → 再寫三套
```

每套整合有不同能力探索、結構描述、身分驗證和生命週期，維護成本快速增加。

Host 處理使用者體驗與政策，Client 處理與特定 Server 的協定互動，Server 保護它連接的後端；互通協定不會自動標準化各組織的商業規則或安全責任。
