# 領域 2：工具設計與 MCP 整合（概覽）

> 官方領域名稱：Tool Design & MCP Integration（工具設計與 MCP 整合）。
> CCAR-F 領域 2，考試權重 **18%**。
> 對應考試指南目標 2.1–2.5。
> 教學來源：官方備考課程第 6–8 章講稿；官方文件查核日期：2026-07-29。

領域 1 建立了「工具使用填補行動–環境落差」的觀念；本領域深入工具本身：如何設計讓 Claude 正確
路由的工具、如何用結構描述與嚴格模式保證輸入有效、如何回傳有用的錯誤，以及如何用 MCP（Model
Context Protocol）把工具、資源與提示以標準協定暴露給模型與代理。

## 學習成果

完成本領域後，你應能：

- 撰寫能正確路由的工具描述，並用結構描述（schema）、列舉與嚴格工具使用保證輸入精確；
- 為工具設計有用的結構化錯誤、冪等重試與部分成功回應；
- 依代理角色設定最小工具集，並用 `tool_choice` 與工具搜尋控制大型目錄的選擇；
- 說明 MCP 的三個原語（工具、資源、提示）與它為何存在；
- 在 Python 建立 MCP 伺服器並暴露工具與資源，選擇 STDIO 或 StreamableHTTP 傳輸；
- 判斷何時使用內建工具、何時自訂，並套用最小權限與正式環境可靠性原則。

## 本領域子章

| 子章 | 主題 | 對應課程 |
|---|---|---|
| [2.1 工具設計與選擇](2-1-tool-design.md) | 描述如何驅動路由、輸入結構描述、必要/選用/列舉、嚴格工具使用、有用錯誤、重試與部分成功、工具範圍、`tool_choice`、工具搜尋 | §6 |
| [2.2 MCP 基礎](2-2-mcp-fundamentals.md) | MCP 是什麼與為何存在、三個原語、用 Python 建立伺服器、暴露工具與資源、提示模板、實作用戶端 | §7 |
| [2.3 MCP 傳輸與正式環境](2-3-mcp-transport-production.md) | STDIO 與 StreamableHTTP 傳輸、取樣、通知與進度、存取範圍與最小權限、認證/版本/可靠性、內建 vs 自訂工具 | §8 |

## 官方來源

- [CCAR-F 考試指南](../README.md#官方來源)
- [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [Model Context Protocol 文件](https://modelcontextprotocol.io/)
- [Claude Code MCP](https://code.claude.com/docs/en/mcp)

[返回 CCAR-F 索引](../README.md)｜[上一領域：可靠性與升級](../01-agentic-architecture/1-4-reliability-escalation.md)｜[下一章：工具設計與選擇](2-1-tool-design.md)
