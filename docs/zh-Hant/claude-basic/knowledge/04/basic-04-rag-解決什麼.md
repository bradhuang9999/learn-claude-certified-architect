# RAG 解決哪些問題？

檢索增強生成在回答前檢索外部知識，讓系統使用最新、私有或可追溯資料。
完整流程：

```text
ingest → parse → chunk → enrich metadata → index
query → retrieve → filter／rerank → compose context → generate → cite
```

RAG 不是「把所有文件塞進提示詞」，也不是自動保證事實正確。

採用前先確認它適用的工作範圍、可觀察的成功條件與失敗時的處理方式；若涉及外部狀態、機密資料或高影響決策，仍要加入權限檢查與人工覆核。
