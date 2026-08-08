# 一個基本 Claude Code Skill 應包含什麼？

```markdown
---
name: verify-api-change
description: 驗證 API handler 修改；當 handler、schema 或 error contract 變更時使用。
---

# Verify API change

1. 找出受影響 route 與 consumers。
2. 執行 schema 和 type checks。
3. 執行相關 unit 與 integration tests。
4. 檢查 public contract 是否改變。
5. 回報 commands、結果與未驗證項目。
```

此範本應清楚交代適用任務、必要輸入、預期輸出與不可做的事，讓使用者能判斷何時載入它。先用低風險案例驗證步驟是否可重複；Markdown 格式本身不提供信任保證，外部命令、憑證或破壞性操作仍須明確授權與人工覆核。

採用前先確認它適用的工作範圍、可觀察的成功條件與失敗時的處理方式；若涉及外部狀態、機密資料或高影響決策，仍要加入權限檢查與人工覆核。
