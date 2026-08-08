# 如何設計針對性重試？

重試應包含原始輸入、失敗輸出和具體錯誤，例如：

```text
validation_error:
- field: invoice_date
- 值: "31/31/2026"
- expected: ISO 8601 calendar date
- instruction: correct only invalid fields; preserve validated fields
```

具體回饋比「格式錯了，重做」更容易修復，也能保留已驗證欄位。

重試還必須有次數與成本上限。若同一欄位連續失敗，應改為回 `null`、要求人工確認或
改善上游抽取規則，避免同一錯誤在迴圈中反覆消耗預算。
