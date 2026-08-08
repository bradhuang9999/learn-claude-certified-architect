# 系統提示詞是什麼？

系統提示詞適合放持續適用的角色、行為與輸出原則：

```python
message = client.messages.create(
    model="YOUR_SUPPORTED_MODEL_ID",
    max_tokens=800,
    system=(
        "你是雲端架構 reviewer。區分已知事實、假設與建議。"
        "資料不足時明確標示未知，不自行發明數字。"
    ),
    messages=[{"role": "user", "content": architecture_text}],
)
```

系統提示詞不是授權邊界。付款、刪除、身份與權限規則仍應由程式強制。

採用前先確認它適用的工作範圍、可觀察的成功條件與失敗時的處理方式；若涉及外部狀態、機密資料或高影響決策，仍要加入權限檢查與人工覆核。
