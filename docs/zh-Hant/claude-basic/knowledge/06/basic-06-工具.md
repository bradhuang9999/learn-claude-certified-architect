# MCP 工具呼叫的結果應如何處理？

- `search_documents(query)`：搜尋；
- `update_document(name, content)`：經授權寫入；
- `create_review_request(name)`：建立人工審查。

實務上，先在可回復、低風險的案例確認這個做法是否符合預期，再把結果與限制記錄下來；它不能取代輸入驗證、權限控制或人工覆核。
