# 發出請求是什麼？

最小訊息 API 呼叫包含 `model`、`max_tokens` 和 `messages`：

```python
message = client.messages.create(
    model="YOUR_SUPPORTED_MODEL_ID",
    max_tokens=600,
    messages=[
        {
            "role": "user",
            "content": "用三點解釋 workflow 與 agent 的差異。",
        }
    ],
)

print(message.content[0].text)
```

不要在教材或正式程式中把某個模型 ID 當永久常數。透過設定管理，並在升級前重跑評估。
