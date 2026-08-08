# 分隔指示與資料是什麼？

當輸入很長時，使用 Markdown 標題或 XML 標籤：

```xml
<instructions>
只根據 source_documents 回答。找不到時回答「資料不足」。
</instructions>
<source_documents>
……
</source_documents>
```

這不只是排版。清楚的邊界可降低模型把資料內容誤當成你的指示。

「分隔指示與資料」應把任務動詞、必要背景、輸出格式與不知道時的處理方式講清楚；若結論會影響人或系統，需安排具權限的人在決策點覆核。
