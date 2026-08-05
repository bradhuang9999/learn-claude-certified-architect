# 領域 3：Claude Code 設定與工作流程（概覽）

> 官方領域名稱：Claude Code Configuration & Workflow（Claude Code 設定與工作流程）。
> CCAR-F 領域 3，考試權重 **20%**。
> 對應考試指南目標 3.1–3.6。
> 教學來源：官方備考課程第 9–12 章講稿；官方文件查核日期：2026-07-29。

Claude Code 是 Anthropic 的代理式命令列工具（agentic CLI）——它在終端機自主地規劃、選工具、執行、
觀察並循環，直到任務完成。本領域涵蓋它如何運作、工具系統與權限、`CLAUDE.md` 三層階層與設定、
自訂命令/技能/子代理/計畫模式，以及 Hooks、Agent SDK 與 CI/CD 整合。

## 學習成果

完成本領域後，你應能：

- 說明 Claude Code 的規劃迴圈、工具系統與上下文視窗行為，並用 `/init` 上手一個程式碼庫；
- 設定 `CLAUDE.md` 三層階層與範圍、理解串接與衝突解決、用子目錄檔案做範圍限定；
- 用 `settings.json` 的拒絕規則排除機密與大型檔案，並選對權限模式；
- 建立可重用的自訂斜線命令、Agent Skills 與子代理，並決定何時用計畫模式；
- 設計 Hook 攔截工具事件，並把 Claude Code 以非互動模式整合進 CI/CD。

## 本領域子章

| 子章 | 主題 | 對應課程 |
|---|---|---|
| [3.1 Claude Code 基礎](3-1-claude-code-basics.md) | 是什麼與規劃迴圈、工具系統（Read/Bash/Edit/Web/Agent）、上手程式碼庫與 `/init`、上下文管理、權限模式 | §9 |
| [3.2 CLAUDE.md 階層與設定](3-2-claude-md-hierarchy.md) | 三層（+local）階層、優先順序與衝突解決、子目錄範圍限定、排除檔案、指令設計、團隊模式 | §10 |
| [3.3 命令、技能與子代理](3-3-commands-skills-subagents.md) | 自訂斜線命令、命令設計與團隊散布、Agent Skills、自訂子代理、計畫模式與迭代 | §11 |
| [3.4 Hooks、SDK 與 CI/CD](3-4-hooks-sdk-cicd.md) | 四種 Hook 事件、實作與陷阱、真實應用、Claude Agent SDK、非互動模式與 `-p` | §12 |

## 官方來源

- [CCAR-F 考試指南](../README.md#官方來源)
- [Claude Code 文件](https://code.claude.com/docs/)
- [CLAUDE.md memory](https://code.claude.com/docs/en/memory)
- [Claude Code settings](https://code.claude.com/docs/en/settings)

[返回 CCAR-F 索引](../README.md)｜[上一領域：MCP 傳輸與正式環境](../02-tools-mcp/2-3-mcp-transport-production.md)｜[下一章：Claude Code 基礎](3-1-claude-code-basics.md)
