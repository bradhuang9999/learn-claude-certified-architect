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

採用前先確認它適用的工作範圍、可觀察的成功條件與失敗時的處理方式；若涉及外部狀態、機密資料或高影響決策，仍要加入權限檢查與人工覆核。
