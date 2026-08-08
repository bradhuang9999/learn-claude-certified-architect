# 如何實作安全的工具呼叫迴圈？

```python
for turn in range(MAX_TURNS):
    response = client.messages.create(
        model=MODEL,
        max_tokens=1200,
        messages=messages,
        tools=tools,
    )
    messages.append({"role": "assistant", "content": response.content})

    if response.stop_reason == "end_turn":
        break
    if response.stop_reason != "tool_use":
        raise RuntimeError(f"Unhandled stop reason: {response.stop_reason}")

    results = execute_validated_calls(response.content)
    messages.append({"role": "user", "content": results})
else:
    raise RuntimeError("Agent exceeded turn budget")
```

除了輪次上限，還需要詞元、時間、成本、重複呼叫和無進展偵測。每輪都應驗證工具輸入與停止原因；工具失敗時回傳結構化結果，讓模型或編排器決定重試、改走替代路徑或交由人處理。

把步驟畫成流程後，為每項工具定義輸入、輸出、授權與停止條件；只有下一步需依實際結果調整時才加入代理迭代，並限制回合、時間和成本。
