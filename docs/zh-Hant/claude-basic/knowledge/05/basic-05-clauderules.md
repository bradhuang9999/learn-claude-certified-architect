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
