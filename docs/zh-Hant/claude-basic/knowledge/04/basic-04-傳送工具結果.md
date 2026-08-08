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

把步驟畫成流程後，為每項工具定義輸入、輸出、授權與停止條件；只有下一步需依實際結果調整時才加入代理迭代，並限制回合、時間和成本。
