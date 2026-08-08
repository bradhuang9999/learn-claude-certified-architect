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

把步驟畫成流程後，為每項工具定義輸入、輸出、授權與停止條件；只有下一步需依實際結果調整時才加入代理迭代，並限制回合、時間和成本。
