# 工具結構描述是什麼？

```python
tools = [
    {
        "name": "get_order",
        "description": (
            "Read one order by exact order ID after the application has "
            "verified the customer. Use only for order status questions."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "Exact order ID, for example ORD-1234",
                }
            },
            "required": ["order_id"],
            "additionalProperties": False,
        },
    }
]
```

說明要說明用途、前置條件和不應使用的情境。名稱過度通用或結構描述欄位無說明，
會增加選錯工具或參數的機率。

採用前先確認它適用的工作範圍、可觀察的成功條件與失敗時的處理方式；若涉及外部狀態、機密資料或高影響決策，仍要加入權限檢查與人工覆核。
