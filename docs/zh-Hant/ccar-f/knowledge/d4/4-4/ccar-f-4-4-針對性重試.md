# 針對性重試是什麼？

重試應包含原始輸入、失敗輸出和具體錯誤，例如：

```text
validation_error:
- field: invoice_date
- 值: "31/31/2026"
- expected: ISO 8601 calendar date
- instruction: correct only invalid fields; preserve validated fields
```

具體回饋比「格式錯了，重做」更容易修復，也能保留已驗證欄位。
