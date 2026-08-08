# 結構化資料是什麼？

如果下游程式需要 JSON，不要只在提示詞說「請回傳 JSON」。使用目前支援的結構化
輸出或嚴格工具結構描述，並在應用端再次驗證：

```json
{
  "type": "object",
  "properties": {
    "risk_level": {"type": "string", "enum": ["low", "medium", "high"]},
    "reasons": {
      "type": "array",
      "items": {"type": "string"}
    }
  },
  "required": ["risk_level", "reasons"],
  "additionalProperties": false
}
```

結構描述保證形狀，不保證欄位內容在商業上正確。解析成功後仍要做業務驗證。
