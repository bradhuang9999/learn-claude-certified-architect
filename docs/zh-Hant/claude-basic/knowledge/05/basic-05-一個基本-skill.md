# 一個基本 Skill是什麼？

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
