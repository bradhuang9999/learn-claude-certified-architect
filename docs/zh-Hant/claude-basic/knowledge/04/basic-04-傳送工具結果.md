# 傳送工具結果是什麼？

概念結構：

```python
messages.append({"role": "assistant", "content": response.content})
messages.append(
    {
        "role": "user",
        "content": [
            {
                "type": "tool_result",
                "tool_use_id": tool_block.id,
                "content": result_text,
            }
        ],
    }
)
```

工具失敗時不要假裝成功。回傳結構化、可理解的錯誤，區分可重試、需修正參數、權限不足
與永久失敗。

採用前先確認它適用的工作範圍、可觀察的成功條件與失敗時的處理方式；若涉及外部狀態、機密資料或高影響決策，仍要加入權限檢查與人工覆核。
