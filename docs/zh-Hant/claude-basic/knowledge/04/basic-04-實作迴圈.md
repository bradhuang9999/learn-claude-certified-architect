# 如何實作迴圈？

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

除了輪次上限，還需要詞元、時間、成本、重複呼叫和無進展偵測。
