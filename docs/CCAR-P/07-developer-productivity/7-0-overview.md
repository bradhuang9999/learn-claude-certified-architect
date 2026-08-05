# 領域 7：開發人員生產力與營運賦能（概覽）

> 官方領域名稱：Developer Productivity & Operational Enablement（開發人員生產力與營運賦能）。
> CCAR-P 領域 7，考試權重 **7%**（七大領域中最低）。
> 對應考試指南目標 7.1–7.3。
> 教學來源：官方備考課程第 16 章講稿；官方文件查核日期：2026-07-29。

前六個領域談的是為客戶建置系統；本領域談的是**讓自己的團隊能用 Claude 工具高效工作**。
權重最低，但它是專業級架構師與個人開發者最直接的分野：
你要塑造的是**一個共享環境，而不是許多私人環境**。

貫穿本領域的一條界線是：**共享設定，絕不共享憑證。**
另一條是：**記憶引導模型，權限與 Hook 才強制執行**——
真正不可談判的規則，要放在會被強制執行的位置。

## 學習成果

完成本領域後，你應能：

- 以專案層級的共享設定推出 Claude Code，避免設定漂移；
- 說明設定的優先順序鏈，並把每條規則放到真正能約束它的層級；
- 用 allow／deny 規則與 Hook 把團隊政策編碼成可強制執行的內容；
- 選擇 MCP 伺服器範圍，並依組織既有的身分、稽核與成本邊界選擇部署路徑；
- 用探索–規劃–執行迴圈提升開發者工作流程品質；
- 用 Claude 做根因除錯，並把它接進營運分流與監控。

## 本領域子章

| 子章 | 主題 | 對應課程 |
|---|---|---|
| [7.1 團隊推行、共用設定與權限政策](7-1-team-rollout-shared-config.md) | 設定漂移、專案層級設定、安全預設、分階段推行、優先順序鏈、allow／deny 與 Hook、MCP 範圍、企業部署選擇、憑證與模型固定 | §16.1–16.3 |
| [7.2 開發者工作流程、除錯與營運分流](7-2-dev-workflow-triage.md) | 探索–規劃–執行迴圈、規模化與自動化、根因除錯、營運分流與監控 | §16.4–16.8 |

## 情境判斷

領域 7 的考題常給你一個「團隊各自設定、結果不一致」的情境。
兩個高頻正解方向：

1. **把該共享的提交到儲存庫**（專案設定、`CLAUDE.md`、MCP 定義、權限規則），
   把個人偏好留在被 gitignore 的本機檔案，**憑證永遠留在憑證庫**；
2. **把不可談判的規則放進 deny 規則、Hook 或受管理設定**，
   而不是寫在 `CLAUDE.md` 裡祈求模型遵守。

## 官方來源

- [CCAR-P 考試指南](../README.md#官方來源)
- [Claude Code overview](https://platform.claude.com/docs/en/claude-code/overview)
- [Claude Code settings](https://platform.claude.com/docs/en/claude-code/settings)
- [Claude Code hooks](https://platform.claude.com/docs/en/claude-code/hooks)
- [Claude Code MCP](https://platform.claude.com/docs/en/claude-code/mcp)

[返回 CCAR-P 索引](../README.md)｜[下一章：團隊推行、共用設定與權限政策](7-1-team-rollout-shared-config.md)
