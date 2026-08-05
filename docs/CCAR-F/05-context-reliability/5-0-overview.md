# 領域 5：上下文管理與可靠性（概覽）

> 官方領域名稱：Context Management & Reliability（上下文管理與可靠性）。
> CCAR-F 領域 5，考試權重 **15%**。
> 對應考試指南目標 5.1–5.6。
> 教學來源：官方備考課程第 16–19 章講稿；官方文件查核日期：2026-07-29。

本領域把前面所有主題收攏到「如何讓系統在真實負載與長時間執行下仍然可靠」：上下文視窗的機制與經濟學、
摘要為何遺失事實、持久事實與記憶工具、工具輸出膨脹與修剪、錯誤升級與傳播、靜默失敗的消歧，以及信心
校準與引用歸屬。

## 學習成果

完成本領域後，你應能：

- 說明上下文視窗如何計費與退化、做刻意的上下文預算、選對模型層級；
- 用先擷取模式與持久事實區塊防止摘要遺失事實、用記憶工具跨工作階段持久化；
- 診斷工具輸出膨脹並用過濾/摘要/參照三種修剪策略處理；
- 設計升級觸發與交接承載、決定錯誤在本地復原還是向上傳遞、設計傳播契約；
- 消除「存取失敗 vs 空結果」的歧義、用狀態列舉與工具包裝器防止靜默假陰性；
- 用每欄位信心、校準、分層抽樣、審查佇列與宣告–來源對應設計可信賴的擷取與綜合。

## 本領域子章

| 子章 | 主題 | 對應課程 |
|---|---|---|
| [5.1 上下文視窗管理](5-1-context-window.md) | 視窗機制與經濟學、context rot 與 lost-in-the-middle、摘要遺失事實、持久事實區塊、記憶工具、工具輸出膨脹與修剪 | §16 |
| [5.2 錯誤升級與傳播](5-2-error-propagation.md) | 升級觸發設計、交接承載、本地復原 vs 向上傳遞、傳播契約、靜默錯誤消歧與工具包裝器紀律 | §17 |
| [5.3 Scratchpad 與委派](5-3-scratchpad-delegation.md) | Scratchpad 模式、健康的 scratchpad、為何委派探索給子代理、委派機制、長對話一致性與壓縮、伺服器端壓縮 | §18 |
| [5.4 信心與引用](5-4-confidence-citation.md) | 每欄位信心、以驗證集校準、分層抽樣、低信心審查佇列、宣告–來源對應、衝突標註 | §19 |

## 官方來源

- [CCAR-F 考試指南](../README.md#官方來源)
- [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)

[返回 CCAR-F 索引](../README.md)｜[上一領域：結構化輸出與評估](../04-prompt-structured-output/4-3-structured-output-eval.md)｜[下一章：上下文視窗管理](5-1-context-window.md)
