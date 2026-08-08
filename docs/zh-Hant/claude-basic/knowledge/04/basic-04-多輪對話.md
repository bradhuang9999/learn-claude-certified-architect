# 多輪對話是什麼？

訊息 API 不替客戶端保存一般對話狀態。應用程式要保存需要的訊息，下一輪重新傳回：

```python
messages = [
    {"role": "user", "content": "我的系統每天處理十萬份文件。"},
]

first = client.messages.create(
    model="YOUR_SUPPORTED_MODEL_ID",
    max_tokens=500,
    messages=messages,
)
messages.append({"role": "assistant", "content": first.content})
messages.append(
    {"role": "user", "content": "剛才需求下，batch 與同步 API 如何取捨？"}
)

second = client.messages.create(
    model="YOUR_SUPPORTED_MODEL_ID",
    max_tokens=500,
    messages=messages,
)
```

保存助理的完整內容，而不是只保存顯示文字。工具使用時尤其需要原始區塊 ID。

應記錄請求、回應狀態、用量與失敗原因，再用可重複案例驗證行為；模型產生的文字不是系統正確性或安全性的證明。
