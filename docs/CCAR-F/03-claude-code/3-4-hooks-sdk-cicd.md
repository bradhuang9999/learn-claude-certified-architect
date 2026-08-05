# 3.4 Hooks、Agent SDK 與 CI/CD

> 教學來源：官方備考課程 §11.7（Hook 生命週期）與 §12（12.1–12.5）。
> 對應考試指南目標 3.6（非互動 Claude Code 與 CI/CD），並涵蓋 Hook 這個確定性控制層。

Hook 是 Claude Code 的**確定性控制層**——在生命週期事件觸發、無法被提示覆寫。本章講 Hook 的生命週期
事件與阻擋機制、實作與陷阱、真實應用，以及 Claude Agent SDK 與把 Claude Code 整合進 CI/CD。

## Hook 是什麼：確定性控制層

**Hook 是你註冊的命令，在特定生命週期事件自動執行**。與 `CLAUDE.md` 指示或系統提示規則的根本差異是：
**在 shell 層級執行、完全位於 Claude 的上下文視窗之外**——Claude 看不到、無法覆寫、不能透過提示要求
停用。它在事件發生時**確定性地執行**，不論 Claude 決定做什麼。提示指示可能被影響、改寫繞過、或工作
階段中途遺忘；已註冊的 Hook 在每一次符合條件的事件觸發、一次也不例外——這正是它對安全強制與政策自動化
可靠的原因，也是一道硬性架構邊界。

**阻擋機制完全取決於 exit code**（最高頻的陷阱）：

- **exit 0**：繼續，Claude Code 讀取 Hook 的結構化輸出後照常進行。
- **exit 2**：**阻擋訊號**——停止該動作、把 stderr 傳回 Claude 作為停止原因（僅對可阻擋的 Hook）。
- **其他非零碼（含 1）**：**不阻擋的錯誤**——記錄但工具**仍執行**。

**要強制阻擋必須明確用 exit 2**；回傳 1 卻期待阻擋是最常見的錯誤；反之，記錄用的 Hook 意外用 exit 2 會
默默阻擋它觸發的每個工具呼叫，看起來像 Claude 拒絕行動但真因是 exit code 設錯。

## Hook 生命週期事件

Claude 對約 30 個生命週期事件觸發 Hook；用**觸發頻率（cadence）**分組最好記——由外到內、由慢到快
巢狀，每個事件的核心問題是「**能阻擋動作，還是只能觀察？**」：

| Cadence | 事件 | 能阻擋? | 用途 |
|---|---|---|---|
| 每工作階段一次 | **session start / session end** | 只能觀察 | setup（載入專案 context）/ teardown（清理），是書擋不是閘門 |
| 每回合一次 | **user prompt submit / stop** | **能阻擋** | prompt submit 可拒絕或重塑提示；stop 可阻止代理停止、促其繼續 |
| 每次工具呼叫 | **pre-tool use / post-tool use** | pre 能、post 不能 | 見下方對比 |
| 特定時刻 | **pre-compact**（能阻擋）、**notification**（只觀察）、**permission**（能拒絕） | 視事件 | pre-compact 保護內容不被摘要捨棄；notification 路由警示 |

**pre-tool use vs post-tool use 是最重要的對比（別弄反）**：**pre-tool use 在工具執行前觸發、能阻擋
呼叫**（以 exit 2）——這是你的**閘門**，要防範風險命令、封鎖工具、驗證參數的**唯一選項**；**post-tool
use 在工具成功執行後觸發、不能阻擋**（工具已執行完、沒有剩下的動作可停）——用來記錄結果、檢查輸出、
觸發後續動作。**pre-tool 防護、post-tool 回應。** stop hook 名字聽起來像結束工作階段但**不是**——它在
Claude 完成某回合、準備交還控制權時觸發（每回合一次），適合回合結束清理、最終驗證、摘要記錄。

**notification hook 最常被誤解**：它把警示事件**路由**到外部系統（Slack、PagerDuty、郵件 webhook），
**不能修改或阻擋** Claude 的執行流程。考試陷阱:問「如何阻擋動作」答案永遠是 pre-tool use（不是
notification）；問「如何把警示呈現給外部系統」答案是 notification hook。

## 實作 Hook

**Hook 在 Claude Code 的設定檔註冊**（不是 `CLAUDE.md`、系統提示或工具描述）：每個項目命名事件並提供
命令（簡短內嵌 shell 或外部腳本路徑）。同一事件可註冊多個 Hook、**平行執行**（不要依賴先後順序），
內容相同的處理程式會去重。**超過一行就強烈建議用外部腳本**（可獨立測試、加版本控制、團隊檢閱；內嵌
命令適合快速記錄但邏輯成長成維護問題）。pre-tool use 腳本從**標準輸入接收 JSON payload**（工作階段
ID、工作目錄、事件名稱、工具名稱、工具輸入），套用政策後以 exit code 表達決定。

三個常見陷阱**都默默失敗**（危險之處）：**意外退出**（某程式路徑在不該的情況下 `exit 2`→默默阻擋所有
符合的呼叫；或用 exit 1 期待阻擋卻不阻擋，看起來像 Claude 沒回應）、**速度緩慢的 Hook**（呼叫外部 API
或慢速資料庫檢查→每次工具呼叫都等到 **Hook 逾時**、工作階段停滯）、**錯誤的事件類型**（註冊 post-tool
use 卻想阻止動作——太晚了）。三種安全模式：**允許清單**（未知即阻擋，保守預設）、**阻擋清單**（只拒絕
已知危險值，預設安全性較弱）、**試跑模式（dry-run）**（記錄原本會阻擋什麼但不實際阻擋，確認邏輯後再
啟用強制）。**部署前測試不可妥協**（尤其 pre-tool use）：手動用範例輸入跑每條退出路徑、用試跑模式看
真實工作階段、每次阻擋性退出在 stderr 加明確診斷訊息（否則阻擋看起來和 Claude 拒絕行動完全一樣）。

## Hook 的真實應用

六種模式，各對應特定 Hook 類型（**把模式配對到正確的生命週期事件**是最需內化的概念）：

| 模式 | Hook 類型 | 說明 |
|---|---|---|
| **自動格式化** | PostToolUse | 檔案寫入後執行 Black/Prettier——檔案已在磁碟，格式化已儲存的檔案 |
| **安全網（阻擋危險命令）** | **PreToolUse** | 檢查 Bash 命令字串比對危險模式（`rm -rf`、`DROP TABLE`），相符則 exit 2 阻擋——PostToolUse 無用，預防必須用 PreToolUse |
| **稽核記錄** | PreToolUse / PostToolUse | Pre 記錄意圖（含被阻擋的動作，偵測政策違規）；Post 記錄結果（實際成功的操作與副作用）；許多團隊兩者都跑 |
| **完成通知** | Stop | 回合結束時呼叫 Slack webhook，含任務名、經過時間、成功/錯誤——長時間批次工作把注意力與執行時間解耦 |
| **測試執行** | PostToolUse | 寫入後檢查路徑（限 `src`/`lib`）決定是否跑 Pytest/Jest，關閉「寫程式碼→確認運作」的回饋迴路 |
| **成本追蹤** | PostToolUse | 解析使用量記錄模型名、時間戳、token 數，追加到成本檔——自動化管線在失控帳單前偵測 |

## Claude Agent SDK

**Claude Agent SDK（前稱 Claude Code SDK）是程式化介面**，讓你從自己的程式碼控制工作階段——不必輸入
終端機，而是呼叫 SDK 方法啟動工作階段、注入提示、處理輸出。SDK 與 CLI 暴露相同的底層功能，差異是**誰在
驅動**：CLI 有人類參與、適合一次性與探索性工作；SDK 由你的程式碼掌舵（腳本、管線步驟、長時間背景服務）。

**SDK vs 直接 API**（常混淆的決策）：**SDK 適合代理式工作階段**——管理完整代理迴圈、多步驟工具使用、
檔案編輯、shell 命令、串流輸出，你只提供提示、中間工作它處理；**直接 API 適合單次模型呼叫**——傳提示
取完成結果，沒有工作階段狀態或內建工具編排（除非自建）。需要代理迴圈用 SDK、需要單次呼叫用 API；建構
自訂代理框架自行管理編排也用 API。

建立工作階段：實例化工作階段物件（設模型、允許的工具類別、工作目錄、環境變數），以字串傳提示，SDK 處理
迴圈——可嵌入 Python 腳本、Node.js 服務、CI 執行器。可在不同時間點**注入上下文**（建立時傳系統提示設
角色/語氣/限制、注入檔案內容、設工具權限；工作階段進行中附加後續提示重新導向而不重啟）。**串流**是對
正式環境最實用的功能——不阻塞等待完成而是即時接收事件（工具呼叫事件、逐步抵達的輸出區塊、立即呈現的
錯誤事件），決定應用程式是保持回應還是無聲卡住。主要使用情境：程式碼審查機器人、文件產生器、把 Claude
Code 工作階段當作 CI/CD 管線步驟（用結構化退出碼讓管線其他部分反應）。

## Claude Code 在 CI/CD：非互動模式與 `-p`

**`-p` 旗標（print mode）把代理切換為非互動操作**：接受提示、執行任務、把結果印到標準輸出、正常結束——
不開互動提示、不等更多輸入。**忘記 `-p` 是 CI/CD 卡住的原因**——CI 執行器沒有真人回答互動提示，Claude
Code 預設互動模式會開工作階段等待，在無終端機的執行器環境這個等待永不結束、卡住消耗執行器分鐘數直到
逾時。`-p` 告訴它以非互動方式執行**完整代理迴圈**（讀提示、跨多回合呼叫工具、寫標準輸出、以管線可判斷
的狀態碼結束）。

`-p` 通常搭配一小組旗標讓無頭執行可預期：**`--output-format json`**（結構化結果供下一步解析，另有
`stream-json` 即時逐一輸出事件）、**`--allowedTools`**（精確限定允許的工具，無人監看時很重要）、
**`--resume`/`--continue`**（接續指定或最近的工作階段）。契約:輸出寫標準輸出、退出碼 0 成功、非零表示
問題。**四項任務規劃原則**：**原子性**（一任務一結果，別在同次呼叫要求 lint 又更新文件）、**完整自足的
提示**（除非明確包含否則代理不記得過去的管線執行）、**要求結構化輸出**（JSON 讓下一步解析，不靠脆弱的
文字比對）、**冪等性**（管線失敗會重試，同任務跑兩次結果應相同）。

**GitHub Actions** 官方提供整合（優先採用）：Claude Code action 工作流程，執行 `install github app`
設定，之後在 issue/PR 提及 Claude 觸發或直接把提示傳給 action；API key 存為 GitHub Actions secret。
（在 action 步驟直接跑 `claude -p` 只是一般 Agent SDK 自動化在 CI 執行，不是官方 GitHub Actions 整合。）
**權限範圍控制在自動化中是安全要求不只最佳實務**：只授予最低必要權限（只需讀檔就不給寫、純檔案任務就
停用網路工具、只操作一個目錄就限定該目錄）——因為管線無人看管，狹窄權限限制異常行為的損害。**輸出解析
與錯誤處理**（實務常在此失效）：立即把標準輸出擷取到變數或檔案、別假設總回傳結構化資料（出錯可能回純
文字）、每次呼叫後檢查退出碼（非零應讓管線步驟失敗）、要求 JSON 就先驗證結構、務必設逾時（卡住的任務
會讓整條管線停到全域逾時）。

## 情境判斷

- 要防止 Claude 執行 `rm -rf` 之類的破壞性命令：用 **PreToolUse** hook 比對危險模式、相符則 exit 2；
  PostToolUse 太晚（動作已執行）。
- 想把 Claude 的警示送到 Slack：用 **notification** hook 路由；它不能阻擋流程。
- 記錄用的 hook 讓所有工具呼叫都被擋、像 Claude 拒絕行動：某程式路徑意外 exit 2——記錄用 hook 應 exit 0。
- 把程式碼審查機器人接進 PR 流程、無人介入：用 **Agent SDK** 啟動工作階段、串流分析、發佈 GitHub 評論。
- CI 工作卡住直到逾時：忘了 `-p`——加上它把代理變成可組合的管線步驟，並搭配 `--output-format json`、
  `--allowedTools` 與逾時。

## 本章摘要

Hook 是在 shell 層執行、無法被提示覆寫的確定性控制層，阻擋完全取決於 exit code（0 繼續、2 阻擋、其他
非零不阻擋）。按 cadence 記事件、問「能阻擋還是只能觀察」：pre-tool use 防護、post-tool use 回應、stop
處理回合結束、notification 只路由。實作在設定檔註冊、超過一行用外部腳本、部署前測試每條退出路徑（設錯
會默默失敗）。真實應用把六種模式配對到正確事件。Agent SDK 給程式化的代理式工作階段控制（需要代理迴圈
時用它、單次呼叫用 API），串流對正式環境最實用。CI/CD 靠 `-p` 把代理變成非互動的可組合管線步驟，搭配
結構化輸出、最小權限、退出碼檢查與逾時。

## 官方來源

- [Claude Code hooks](https://code.claude.com/docs/en/hooks)
- [Hooks reference](https://code.claude.com/docs/en/hooks-reference)
- [Claude Agent SDK overview](https://platform.claude.com/docs/en/agent-sdk/overview)
- [Claude Code in CI/CD（headless）](https://code.claude.com/docs/en/headless)
- [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions)

[返回領域 3 概覽](3-0-overview.md)｜[上一章：命令、技能與子代理](3-3-commands-skills-subagents.md)｜[下一領域：提示與結構化輸出](../04-prompt-structured-output/4-0-overview.md)
