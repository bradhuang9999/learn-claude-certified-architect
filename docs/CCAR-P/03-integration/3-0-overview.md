# 領域 3：整合（概覽）

> 官方領域名稱：Integration（整合）。
> CCAR-P 領域 3，考試權重 **19%**（七大領域中權重最高）。
> 對應考試指南目標 3.1–3.7。
> 教學來源：官方備考課程第 6–8 章講稿；官方文件查核日期：2026-07-29。

整合是 CCAR-P 權重最高的領域，因為這裡同時承載三種完全不同的風險：
**成本風險**（工具目錄與檢索管線在你還沒開始工作前就已計價）、
**安全風險**（權杖範圍、傳輸設定、被污染的工具結果）、
以及**正確性風險**（薄弱的檢索層會讓強大的模型自信地建構錯誤答案）。

## 學習成果

完成本領域後，你應能：

- 診斷能力膨脹（capability bloat），並用整合、命名空間、精簡回傳與延後載入四步修正它；
- 用最小權限設計工具範圍，並知道 allow／deny 規則、權限模式與人工確認各自的位置；
- 說明 MCP 的授權模型如何**依傳輸方式**分歧：遠端 HTTP 走 OAuth 2.1＋PKCE，
  本機 stdio 從環境讀取憑證；
- 用「範圍、傳輸、輸入、可見性」四步找出代理的安全漏洞；
- 設計 RAG 的分塊、脈絡化檢索、索引與嵌入向量、混合搜尋、重排序與檢索品質量測；
- 判斷何時**不該**用 RAG，以及檢索與即時系統整合的分界；
- 選擇整合路徑（API、MCP、事件、批次），並區分 MCP 與代理對代理（A2A）；
- 用 OpenTelemetry 的跨度階層追蹤代理，並在規模化下控制追蹤成本。

## 本領域子章

| 子章 | 主題 | 對應課程 |
|---|---|---|
| [3.1 工具面、最小權限與整合邊界](3-1-tool-surface-least-privilege.md) | 能力膨脹診斷、工具適當配置、最小權限與權限模式、OAuth／權杖／MCP 驗證、安全漏洞分析、準確度與延遲取捨、設定決策的辯護 | §6.1–6.7 |
| [3.2 RAG 分塊、檢索與索引設計](3-2-rag-chunking-retrieval.md) | 分塊策略、脈絡化檢索、索引與嵌入向量、何時跳過 RAG、密集／稀疏／混合搜尋、重排序與排名融合、檢索品質量測 | §6.8–6.9、§7.1–7.5 |
| [3.3 整合路徑、MCP 與 A2A](3-3-integration-path-mcp-a2a.md) | 選擇整合路徑、平台進入點、MCP vs 代理對代理、漸進式工具探索、以 MCP 執行程式碼 | §7.6、§8.1、§8.5、§8.6 |
| [3.4 追蹤與可觀測性](3-4-tracing-observability.md) | OpenTelemetry 追蹤代理、跨度階層與工作階段、規模化下的取樣與成本 | §8.2–8.4 |

## 情境判斷

領域 3 的考題最常在兩個地方設陷阱：

1. **把有效憑證當成已解決授權**——已驗證的代理仍可能持有遠超任務所需的範圍。
2. **用 RAG 回答正式運行的營運狀態**——餘額、庫存、案例狀態要從來源系統查詢，
   不是從每日匯出的向量索引。

## 官方來源

- [CCAR-P 考試指南](../README.md#官方來源)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector)

[返回 CCAR-P 索引](../README.md)｜[下一章：工具面、最小權限與整合邊界](3-1-tool-surface-least-privilege.md)
