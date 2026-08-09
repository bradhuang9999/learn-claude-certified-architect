# CCAR-F Domain 1 第二批草稿

本批依 `curriculum-blueprints/zh-Hant/ccar-f.md` 的 Domain 1 故事樹順序，涵蓋 Objective 1.3、1.4、1.5、1.7。每個檔案第一行是故事樹的候選問題，正文為可獨立閱讀的教材草稿；這些是候選稿，不代表已發布知識點，也不是私有課程逐頁翻譯。

## 檔案對照

| 檔案 | Objective | 概念群 | 問題 |
|---|---|---|---|
| `001.md` | 1.3 | A：定義子代理 | 子代理定義必須說明哪些角色、工具與限制？ |
| `002.md` | 1.3 | A：定義子代理 | 如何使用 Agent（考綱稱 Task）工具建立子代理？ |
| `003.md` | 1.3 | B：傳遞足夠脈絡 | 一份完整的委派契約應包含什麼？ |
| `004.md` | 1.3 | B：傳遞足夠脈絡 | 上下文傳遞的最小充分原則是什麼？ |
| `005.md` | 1.3 | B：傳遞足夠脈絡 | 如何保留完整發現、結構化中繼資料與來源歸屬？ |
| `006.md` | 1.3 | C：讓交接可驗證 | 代理間訊息結構描述如何避免缺漏、格式不一致與隱含假設？ |
| `007.md` | 1.3 | C：讓交接可驗證 | 傳送端如何確認接收端已取得繼續工作所需的內容？ |
| `008.md` | 1.3 | C：讓交接可驗證 | 子代理如何以結構化狀態回報成功、部分成功或失敗？ |
| `009.md` | 1.3 | D：安排建立方式 | 子代理何時應依序建立，何時可在同一回合平行建立？ |
| `010.md` | 1.4 | A：從提示指引走向強制控制 | 為何提示詞指引不等於程式保證？ |
| `011.md` | 1.4 | A：從提示指引走向強制控制 | 先決條件閘門如何阻擋條件未滿足的工具呼叫？ |
| `012.md` | 1.4 | B：追蹤多事項流程 | 如何分別追蹤多事項請求的先決條件與處理狀態？ |
| `013.md` | 1.4 | C：交給人工繼續決策 | 什麼資訊能讓人工在沒有完整對話逐字稿時仍可接手？ |
| `014.md` | 1.4 | 綜合判斷 | 高風險多步驟流程如何組合提示、程式閘門與執行後驗證？ |
| `015.md` | 1.5 | A：理解攔截時機 | Hook 在代理架構中應負責什麼？ |
| `016.md` | 1.5 | A：理解攔截時機 | 工具執行前與執行後的 Hook 各能控制什麼？ |
| `017.md` | 1.5 | B：整理工具結果 | 如何在工具結果進入模型上下文前正規化異質資料？ |
| `018.md` | 1.5 | B：整理工具結果 | 正規化時如何保留錯誤、來源與欄位語意？ |
| `019.md` | 1.5 | C：分配控制責任 | Hook、提示詞與工具後端各應承擔哪些規則？ |
| `020.md` | 1.7 | A：先決定狀態放在哪裡 | 上下文內狀態與外部記憶如何分工？ |
| `021.md` | 1.7 | A：先決定狀態放在哪裡 | 哪些熱狀態、冷狀態與可重建狀態值得保存？ |
| `022.md` | 1.7 | A：先決定狀態放在哪裡 | 工作階段保存了什麼，又沒有保存什麼？ |
| `023.md` | 1.7 | B：建立可恢復狀態 | 檢查點應保存哪些已完成步驟、輸入與累積結果？ |
| `024.md` | 1.7 | B：建立可恢復狀態 | 檢查點應放在哪些階段邊界？ |
| `025.md` | 1.7 | B：建立可恢復狀態 | Claude Code 與 Agent SDK 如何識別並恢復工作階段？ |
| `026.md` | 1.7 | C：選擇延續方式 | 何時應恢復、重新開始或建立分支？ |
| `027.md` | 1.7 | C：選擇延續方式 | 工作階段分支複製什麼，又隔離什麼？ |
| `028.md` | 1.7 | D：安全恢復與降級 | 恢復時如何指出已變更的檔案並重新分析？ |
| `029.md` | 1.7 | D：安全恢復與降級 | 如何避免過期工具結果與重複副作用？ |
| `030.md` | 1.7 | D：安全恢復與降級 | 狀態不完整時如何優雅降級，而不是完全失敗？ |

## 使用的原始參考檔案

只使用以下 `ref/docs-ori/` 檔案與故事樹；未讀取或使用 `ref/docs-bk/`：

- `curriculum-blueprints/zh-Hant/ccar-f.md`（完整故事樹）
- `ref/docs-ori/CCAR-F/01-agentic-architecture/1-0-overview.md`
- `ref/docs-ori/CCAR-F/01-agentic-architecture/1-1-agent-fundamentals.md`
- `ref/docs-ori/CCAR-F/01-agentic-architecture/1-2-task-decomposition.md`
- `ref/docs-ori/CCAR-F/01-agentic-architecture/1-3-orchestration.md`
- `ref/docs-ori/CCAR-F/01-agentic-architecture/1-4-reliability-escalation.md`
- `ref/docs-ori/CCAR-F/03-claude-code/3-3-commands-skills-subagents.md`
- `ref/docs-ori/CCAR-F/03-claude-code/3-4-hooks-sdk-cicd.md`
- `ref/docs-ori/CCAR-F/05-context-reliability/5-2-error-propagation.md`
- `ref/docs-ori/CCAR-F/05-context-reliability/5-3-scratchpad-delegation.md`

## 需要主審依官方資料復核的版本疑點

- 原文並列「Agent 工具」與考綱名稱「Task」；應依目前 CCAR-F 官方指南與目標 Agent SDK／Claude Code 版本確認正式名稱、呼叫參數與可用能力，不要把別名直接當 API。
- `Claude Agent SDK` 原文註明曾稱 `Claude Code SDK`；SDK 的 session 保存、`--resume`／`--continue`、分支與檢查點範圍，以及 CLI 與 SDK 的對應關係會隨版本更新，需以目標版本官方文件核對。
- Hooks 的事件名稱、可阻擋事件與退出碼（原文以 `exit 0`、`exit 2`、其他非零描述）屬實作契約；需依目前 Claude Code Hooks reference 複核，尤其 PreToolUse／PostToolUse 的阻擋語意。
- 原文以 session checkpoint、環境雜湊、branch 與 resume 描述通用設計原則；這些不是自動保證的產品功能，正式教材需補上目前官方 API 確實支援的保存邊界與恢復行為。
- `partial`、`empty`、`access_failure`、冪等鍵與 schema 版本是可靠性設計建議；若要寫成產品特定行為，需由官方 SDK／工具契約確認欄位名稱與錯誤格式。
