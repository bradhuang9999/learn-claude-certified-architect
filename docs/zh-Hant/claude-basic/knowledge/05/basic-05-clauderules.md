# `.claude/rules/`是什麼？

將只對某路徑或檔案類型適用的規則放在規則，避免所有工作階段都載入：

```markdown
---
paths:
  - "src/api/**/*.ts"
---

# API rules

- 所有 handler 必須驗證 request schema。
- 錯誤使用既有 error envelope。
```

採用前先確認它適用的工作範圍、可觀察的成功條件與失敗時的處理方式；若涉及外部狀態、機密資料或高影響決策，仍要加入權限檢查與人工覆核。
