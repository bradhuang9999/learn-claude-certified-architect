# RAG 解決哪些問題？

檢索增強生成在回答前檢索外部知識，讓系統使用最新、私有或可追溯資料。
完整流程：

```text
ingest → parse → chunk → enrich metadata → index
query → retrieve → filter／rerank → compose context → generate → cite
```

RAG 不是「把所有文件塞進提示詞」，也不是自動保證事實正確。

對「RAG 解決哪些問題」要分別測量找回率、排序品質與答案是否忠於證據；回答品質變差時，先判斷是文件切分、查詢、排序還是生成規則造成。
