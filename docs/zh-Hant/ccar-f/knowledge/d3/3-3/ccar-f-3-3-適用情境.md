# 何時應使用路徑限定規則？

路徑限定規則適合「規則由檔案類型或路徑決定」的情況，例如：

- `src/api/**/*.ts` 必須驗證輸入並使用標準錯誤結構描述；
- `**/*.test.ts` 遵守測試命名與固定測試資料規則；
- `terraform/**/*` 必須通過 IaC 安全檢查；
- `docs/**/*.{md,mdx}` 遵守文件格式。

範例如下：

```markdown
---
paths:
  - "src/api/**/*.ts"
  - "src/api/**/*.tsx"
---

# API rules

- Validate every external input.
- Use the project error response schema.
```

這段設定的目的不是讓規則永遠載入，而是在 Claude 處理匹配檔案時才加入上下文。
