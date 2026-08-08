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

採用前先確認它適用的工作範圍、可觀察的成功條件與失敗時的處理方式；若涉及外部狀態、機密資料或高影響決策，仍要加入權限檢查與人工覆核。
