# 領域 1：代理式架構與編排

> 官方領域名稱：Agentic Architecture & Orchestration。  
> CCAR-F Domain 1，考試權重 27%。  
> 對應 Exam Guide objectives 1.1–1.7。  
> 官方文件查核日期：2026-07-29。

本領域討論的不是「如何讓 Claude 回答問題」，而是如何把 Claude 放進一個能觀察環境、
選擇行動、呼叫工具、處理結果並安全停止的系統。架構師需要知道何時應使用固定
workflow，何時需要 agent；也必須能設計多代理分工、錯誤傳遞、人工接手與 session
延續。

## 學習成果

完成本章後，你應能：

- 以 `stop_reason` 和 content blocks 實作完整 agentic loop；
- 比較 workflow、single agent 與 multi-agent 的適用情境；
- 設計 coordinator–subagent 的分解、委派、context passing 與合併流程；
- 判斷哪些規則可由 prompt 引導，哪些必須以程式或 hook 強制；
- 為長時間任務設計 checkpoint、resume、fork 與 stale-context 處理；
- 在成本、延遲、可靠性和自主性之間作出可辯護的架構決策。

## 1.1 設計並實作 agentic loop

### Workflow 與 agent 的控制權差異

Anthropic 將 agentic systems 分成兩大類。Workflow 的控制流程由開發者預先寫在程式中；
模型只在指定步驟內完成任務。Agent 則由模型根據目標、目前 context 與工具結果，動態
決定下一步。

例如，固定執行「分類來信、查詢訂單、產生回覆」是 workflow。若系統需要先判斷問題
類型，再自行決定查訂單、讀政策、要求補充資料或轉人工，而且步驟數事前未知，就具有
agent 的特徵。

這不是二選一的產品分類，而是控制權的光譜。生產系統常把兩者結合：外層以 deterministic
workflow 保護身份驗證、付款和核准等關鍵階段，內層讓 agent 處理需要推理與適應的工作。

### Augmented LLM 與四階段迴圈

Agent 的基本元件是 augmented LLM，也就是加上 retrieval、tools 與 memory 的語言模型。
其執行可以理解為四個重複階段：

1. **Perception**：讀取使用者目標、歷史、工具定義與外部狀態。
2. **Reasoning and planning**：判斷目前缺少什麼資訊，以及下一個行動。
3. **Action**：要求呼叫工具，或產生完成回覆。
4. **Observation**：應用程式執行工具，把結果送回模型，成為下一輪的新證據。

模型不會自行執行 client-side tool。它只產生結構化 `tool_use` request；你的應用程式
負責驗證參數、執行實際操作，然後以 `tool_result` 回傳 observation。

### 以結構化停止原因控制迴圈

典型控制流程如下：

```text
送出 messages 與 tools
  → 接收 Claude response
  → 保存完整 response content
  → 檢查 stop_reason
      ├─ tool_use：執行工具並追加 tool_result，再呼叫模型
      ├─ end_turn：交付最終回答
      └─ 其他原因：依原因恢復、截斷處理或安全終止
```

程式應保存 assistant response 的完整 content blocks，而不是只複製文字。這是因為下一輪
需要原始 `tool_use` block 與對應識別碼，才能正確配對 `tool_result`。不能用「回覆中是否
出現完成兩字」判斷任務結束，也不能把固定迭代次數當成主要成功條件。

迭代上限仍然重要，但它是安全預算，不是完成證據。可靠的 loop 同時具備：

- 由 `stop_reason` 驅動的正常控制；
- 最大 turn、token、時間與成本預算；
- 重複 tool call 或無進展偵測；
- 工具參數驗證與權限檢查；
- 對截斷、拒絕、API error 和未知狀態的明確處理；
- 高風險行動前的人工核准點。

### 常見失敗模式

第一種失敗是只保留 response 中的文字，遺失 tool-use 結構，導致下一輪對話格式錯誤。
第二種是工具失敗後仍回傳一般文字，讓模型誤以為取得成功 observation。第三種是無條件
重試；若原因是權限不足或參數違反 business rule，再試十次也不會成功。

### 情境判斷

如果客服 agent 已完成身份驗證並查得訂單，但模型仍要求再次查詢相同訂單，正確方向
不是單純增加最大迭代次數，而是檢查 observation 是否完整加入 context、工具結果是否
可理解，以及系統是否偵測重複呼叫和無進展。

## 1.2 以 coordinator–subagent 模式編排多代理

### Coordinator 的責任

Coordinator–subagent 是 hub-and-spoke 架構。Coordinator 不是單純轉送訊息，而是承擔
全域責任：

1. 理解整體目標與成功條件；
2. 把目標拆成範圍清楚的子任務；
3. 選擇需要的 subagents 及其工具；
4. 傳遞完成任務所需的 context；
5. 收集、驗證和合併結果；
6. 發現 coverage gaps、衝突與錯誤；
7. 決定補查、降級、終止或人工升級。

Subagent 則在獨立 context 中完成一個受限任務。隔離可防止大量搜尋結果、測試 log 或
檔案內容污染主 context，也能實施 least privilege。但隔離意味著 subagent 不知道主對話
已經發生什麼；必要事實必須在委派訊息中明確提供。

### 何時值得使用多代理

多代理適合可分成相對獨立支線、需要不同工具或專長，以及單一 context 無法容納全部
資料的任務。廣泛研究是典型案例：不同 subagents 可同時調查市場、法規與技術來源，
再由 coordinator 綜合。

若任務高度循序、所有步驟需要相同 context，或多個 agents 會修改同一狀態，多代理通常
增加協調成本而沒有收益。Anthropic 公開的 research system 經驗顯示，agents 的 token
使用量約為一般 chat 的四倍，multi-agent system 約為十五倍。這是概念性量級，不是每個
系統的固定帳單，但提醒架構師不能把並行視為免費。

### 動態分解與 coverage

固定 pipeline 會在每次請求都啟動相同 workers；動態 orchestration 則讓 coordinator
根據查詢複雜度決定數量和角色。後者較適合開放問題，但必須限制 fan-out，否則 coordinator
可能為簡單問題啟動過多 agents。

分解品質比單一 subagent 的能力更重要。假設研究「亞洲三個市場的監管差異」，但
coordinator 只建立日本與新加坡兩個任務。兩個 subagents 即使都完美完成，最終報告仍然
不完整。Coordinator 因此需要在 synthesis 前比較原始目標和已完成範圍。

### 合併與衝突

聚合時不能只把文字接在一起。Coordinator 應檢查：

- 每個子任務是否達到成功條件；
- 來源與證據是否保留；
- 是否有重複、空白或未覆蓋範圍；
- 不同來源是否互相矛盾；
- 某個 worker 失敗時，partial result 是否仍可安全使用。

對衝突資料，可靠做法是保留雙方數值與 attribution，解釋可信度差異，而不是無聲挑選
其中一個答案。

## 1.3 設定 subagent invocation、context passing 與 spawning

### 一份完整的委派契約

有效的 subagent assignment 至少應包含：

- 子任務目標及它與總目標的關係；
- 已知事實、必要來源與不可違反的限制；
- 允許使用的工具和權限；
- 不在本次任務範圍內的工作；
- 期望輸出 schema；
- 完成條件、時間或 token budget；
- 無法完成時應回傳的錯誤資訊。

「研究資料庫市場」太模糊；「比較台灣與日本 2025 年企業向量資料庫採用情況，僅使用
官方或具日期的產業來源，輸出 claim、evidence、source URL、publication date 和
unresolved gaps」才是可驗證的委派。

### Context passing 的最小充分原則

把完整主對話複製給每個 worker 會浪費 tokens，也可能洩漏與任務無關的敏感資料；傳得
太少則使 worker 重做探索或錯解目標。正確原則是最小但充分：只傳完成子任務所需的事實、
限制、artifact reference 與輸出契約。

高容量結果可寫入檔案或外部 artifact store，再回傳引用和摘要。這能降低多層轉述造成的
資訊損失，也避免大段結果反覆穿過 coordinator context。

### Sequential 與 parallel spawning

互相獨立的子任務可以在同一輪並行啟動，以降低 wall-clock latency。若 B 需要 A 的輸出，
就必須循序。判斷標準不是「看起來可以同時做」，而是分支之間是否存在資料依賴、共享
寫入或互斥資源。

並行完成後還需要 fan-in：等待或設定 timeout、收集成功與失敗、驗證 schema、調解衝突，
然後才形成總結。任何失敗分支都不能被靜默丟棄。

### Session fork 的用途

Fork 適合從相同分析基線探索互斥方案，例如比較事件驅動與同步 API architecture。
每個分支擁有共同歷史，但之後獨立發展；原 session 不被修改。Fork 不是一般工作的預設
並行方式，因為分支越多，成本與結果合併越複雜。

## 1.4 以 enforcement 與 handoff 實作多步驟 workflow

### Prompt guidance 不等於保證

System prompt 可以要求「退款前必須完成身份驗證」，但模型行為具有機率性。遇到長
context、衝突指令或 adversarial input 時，單靠 prompt 不能提供強制保證。

凡是涉及金額、權限、個資、外部通訊、刪除或法規義務的 prerequisite，都應在執行層
驗證。例如 refund tool 的 authorization layer 必須檢查 `identity_verified` 和退款上限；
條件不符時直接拒絕 tool call。Prompt 解釋政策，程式碼執行政策。

### 混合架構

生產流程通常採三層控制：

1. Prompt 引導模型採取合理行為並說明何時應升級。
2. Pre-execution gate 驗證身份、權限、參數與風險門檻。
3. Post-execution validation 確認副作用真的發生且結果符合預期。

這種設計保留 agent 的適應性，同時把不可妥協的規則放在 deterministic boundary。

### 自足的人工 handoff

人工 reviewer 不應被迫重讀整段對話。Handoff 至少包含：

- 使用者身份與需求；
- 目前 case state 和已確認事實；
- 已執行的工具與結果；
- 失敗、例外或衝突證據；
- 涉及的金額、權限和風險；
- 明確需要人類作出的決定；
- agent 的建議、替代方案與後果。

好的 handoff 讓人類可以直接作出判斷，也讓系統在核准後從中斷點恢復。

## 1.5 使用 hooks 攔截工具與正規化資料

### Hook 在架構中的角色

Hook 是 agent lifecycle 特定事件上的程式化攔截點。它可以在工具執行前檢查請求，
或在結果回到模型前正規化資料。Hook 適合 deterministic control、記錄與資料轉換；
需要語意判斷的工作仍可能交給模型或人工。

Pre-tool hook 的常見用途包括：

- 阻擋超出 agent authority 的工具；
- 驗證身份、金額、路徑或允許的網域；
- 對不可逆動作要求人工核准；
- 追加 correlation ID 或 audit metadata。

Post-tool hook 的常見用途包括：

- 將不同服務的時間格式、status 或欄位名稱正規化；
- 移除不應進入模型 context 的秘密；
- 驗證結果 schema；
- 記錄 latency、error category 與 side effect。

### Hook、prompt 與工具本身如何分工

如果規則是「偏好先使用低成本搜尋」，可放在 prompt。如果規則是「禁止讀取某個敏感
目錄」，應由 permission 或 pre-tool hook 強制。如果規則屬於工具自身的 business
contract，例如退款不可超過帳戶上限，工具後端仍需自行驗證，不能只依賴 agent hook。

多層控制不是重複浪費，而是避免任何單一層失效就造成不可逆後果。

## 1.6 為複雜 workflow 設計任務拆解

### 三種主要模式

Sequential decomposition 適合明確依賴鏈，例如先抽取資料、再驗證、最後產生報告。
Parallel decomposition 適合互相獨立的市場或文件。Adaptive decomposition 則適合步驟
取決於中間發現的研究、除錯與 legacy modernization。

選擇模式時依序詢問：

1. 下一步是否需要前一步結果？
2. 分支是否會寫入同一狀態？
3. 任務範圍能否在執行前完整預測？
4. 聚合是否有明確 schema 與成功條件？
5. 額外 tokens 和協調成本是否值得？

### 分解粒度

子任務太大，worker 仍會遭遇 attention dilution；太小則使 handoff 與協調成本超過工作
本身。良好邊界通常對應一個可獨立驗證的責任、資料來源或 artifact。

大型 code review 可採 multi-pass：

1. 建立 repository map、entry points 和 dependency relationships。
2. 對每個相關檔案執行 local pass，記錄具位置和證據的 findings。
3. 執行 cross-file pass，檢查資料流、權限、transaction 與 integration issues。
4. 去重、排序風險並驗證建議不互相衝突。

一次把十四個檔案塞進單一 prompt，容易讓模型對中間檔案投入較少注意；但完全切開又會
漏掉跨檔案問題。Local 加 integration 的兩階段結構能兼顧兩者。

### Goal drift 與無限分解

Adaptive agent 可能隨新發現不斷擴張範圍。Coordinator 必須保留原始目標、成功標準和
budget，每次 replan 都說明原因。若新問題不影響本次交付，應記為後續事項而非立刻追查。

## 1.7 管理 session state、resumption 與 forking

### Session 不只是聊天紀錄

可恢復的 session 至少需要保存：

- 原始目標與成功條件；
- 目前計畫和已完成階段；
- 重要工具結果及其版本；
- 已發生的外部 side effects；
- 未解決問題、pending approval 與下一步；
- 相關 artifacts、correlation IDs 和錯誤紀錄。

只保存對話文字不足以保證恢復，因為外部世界可能已改變。重新開始前，系統要確認檔案、
資料庫紀錄、API 資源和權限仍符合先前假設。

### Resume、fresh start 與 fork

**Resume** 適合大部分 prior context 仍有效，而且需要延續同一任務。恢復訊息應指出
中斷後有哪些檔案、需求或外部狀態改變。

**Fresh start** 適合舊 context 大量失效、錯誤假設已污染歷史，或新任務只需少量既有
成果。此時注入經驗證的 structured summary，通常比攜帶全部舊對話可靠。

**Fork** 適合從共同基線探索替代方案。分支必須有不同 session identity，避免結果、
工具副作用或 artifacts 意外混用。

### Stale context 與 idempotency

Resume 前應重新讀取易變狀態。若先前已送出付款或建立 ticket，不能因恢復 session 而
重複執行。具副作用的工具應使用 idempotency key 或外部狀態檢查，確保重試和恢復不會
產生重複操作。

Context 越舊，越應從 source of truth 重新取得證據。摘要是導覽，不是永遠正確的資料庫。

## 架構選型總表

| 問題特徵 | 建議起點 | 主要理由 |
|---|---|---|
| 步驟固定、稽核要求高 | Deterministic workflow | 容易測試、預測與追蹤。 |
| 路徑未知但共享 context 很重 | Single agent | 保留適應性，避免協調開銷。 |
| 多個獨立支線、資料量很大 | Coordinator + subagents | 可並行並隔離 context。 |
| 高風險不可逆動作 | Workflow gate + human approval | 不把安全保證交給機率式 prompt。 |
| 從共同基線比較互斥方案 | Forked sessions | 保留基線並隔離後續探索。 |

文字結論是：先採用最簡單、可驗證的架構；只有當任務的不確定性、資料廣度或 context
隔離需求帶來明確價值時，才增加 agent 和 multi-agent 複雜度。

## 本章摘要

Agentic architecture 的核心不是「讓模型多想幾步」，而是建立完整的 observation-action
loop，並用工具契約、budget、validation 和 human control 管理自主性。多代理能提高廣度
與並行速度，但會帶來明顯 token 和協調成本。可靠系統會把適應性留給模型，把不可妥協
的身份、權限和風險規則放進 deterministic enforcement，並持久化足以安全恢復的 state。

## 官方來源

- [CCAR-F Exam Guide](README.md#官方來源)
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Claude Agent SDK overview](https://platform.claude.com/docs/en/agent-sdk/overview)
- [Claude Agent SDK session browser：fork and resume](https://platform.claude.com/cookbook/claude-agent-sdk-05-building-a-session-browser)
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)

[返回 CCAR-F 索引](README.md)｜[下一領域：Tool Design 與 MCP](02-tools-mcp.md)
