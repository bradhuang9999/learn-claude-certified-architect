# 串流回應是什麼？

串流讓應用在完整回答完成前收到事件，改善首詞元延遲。你需要：

1. 處理訊息開始；
2. 追蹤內容區塊開始；
3. 累積文字或其他增量；
4. 處理區塊停止與訊息停止；
5. 最後保存完整、組裝後的助理訊息；
6. 在連線中斷時明確標記輸出不完整。

Python SDK 可提供串流輔助方法：

```python
with client.messages.stream(
    model="YOUR_SUPPORTED_MODEL_ID",
    max_tokens=800,
    messages=[{"role": "user", "content": "解釋 RAG 的完整資料流。"}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    final_message = stream.get_final_message()
```

串流改善使用者感受，不會縮短模型真正完成工作的時間，也不免除最終驗證。
