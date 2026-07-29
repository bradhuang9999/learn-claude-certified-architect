# 領域 5：上下文管理與可靠性

> 官方領域名稱：Context Management & Reliability。  
> CCAR-F Domain 5，考試權重 15%。  
> 對應 Exam Guide objectives 5.1–5.6。  
> 官方文件查核日期：2026-07-29。

Context 是模型在當下可以使用的工作記憶，不是永久資料庫。放入更多 tokens 不一定提高
品質；過長、過時、重複或互相衝突的內容會造成 context rot。可靠系統要選擇保留什麼、
何時壓縮、何時重新查證，以及如何把錯誤、來源與人工決策跨越多個 agents 和 sessions
傳遞。

## 學習成果

完成本章後，你應能：

- 區分 active context、structured state、external memory 與 source of truth；
- 使用 compaction、structured notes、retrieval 和 subagents 控制 context；
- 為 ambiguity、escalation 與 human handoff 設計明確路徑；
- 在多代理系統傳遞 structured errors 和 partial results；
- 校準 confidence-based routing，而非相信模型自報信心；
- 保存 claim-level provenance 並誠實呈現來源衝突。

## 5.1 在長互動中保存關鍵 conversation context

### Context window 是工作記憶

Context window 包含 system instructions、messages、tool definitions、tool results、文件、
圖片、thinking 與模型本輪輸出所需空間。它不同於模型訓練資料，也不同於外部持久化
memory。

較大的 context window 可以處理更多資料，但不代表所有資料都應放進去。隨 tokens 增加，
模型對資訊的 recall 和注意力可能下降。重複 log、已完成階段、過時工具結果和無關文件
都會排擠真正重要的內容。

### 四種資料層

可靠架構通常分成：

1. **Active context**：當前步驟需要的 instructions、facts 和 evidence。
2. **Structured task state**：目標、完成進度、pending actions、constraints 和 decisions。
3. **External memory／artifact store**：長期 notes、完整工具輸出、文件與中間成果。
4. **Source of truth**：資料庫、repository、政策系統或權威文件。

摘要與 memory 可以協助導航，但 source of truth 才決定最新狀態。若工具在昨天查得訂單
仍為 pending，今天 resume 時仍應重新查詢，而不是把舊摘要當作現況。

### Compaction

Server-side compaction 是官方目前建議的長對話主要策略。接近設定 threshold 時，系統讓
Claude 將較舊對話濃縮成摘要，再以摘要取代完整歷史。它延長有效工作時程，也保持 active
context 較小。

Compaction 不是無損壓縮。設計 summary instructions 時，應優先保留：

- 原始目標與不可違反限制；
- 已完成步驟和驗證結果；
- 身份、金額、權限和承諾；
- 關鍵 decisions 及理由；
- 尚未解決的 errors、questions 和 next actions；
- artifact、source 和 correlation IDs。

完整 tool output 可留在外部 storage，需要時重新讀取。不要把數千行 log 全部塞進 summary。

### Structured note-taking

長時間 agent 可持續更新 progress file 或 state object，而不是等 context 快滿時才臨時
回想。Structured note 的欄位固定，較容易驗證缺漏，也能讓 fresh session 接手。

例如 customer case state 可包含 `identity_status`、`issue_summary`、`confirmed_facts`、
`actions_taken`、`pending_approval`、`risk_level` 和 `source_refs`。這比自由文字「客戶
好像已驗證」更適合作為 workflow state。

### Prompt caching 的角色

Prompt caching 可降低重複 static prefix 的成本與 latency，例如長 system policy 或固定
tools。它不會增加 context 容量，也不會解決 context rot。穩定內容放前面、動態內容放
後面有利快取，但仍需定期移除不再相關的資訊。

## 5.2 設計 escalation 與 ambiguity resolution

### 先區分可自行解決與必須詢問

Agent 遇到不確定性時，不是全部猜測，也不是全部停下。可用三個維度判斷：

- **Reversibility**：錯了是否容易回復？
- **Impact**：是否涉及金額、權限、個資、對外承諾或法規？
- **Intent dependency**：答案是否只有使用者本人能決定？

低風險、可逆且有明確預設的工作，可以明示假設後繼續。高風險、不可逆或取決於使用者
偏好的工作，應先澄清或升級。

### 明確 escalation triggers

有效 trigger 包含：

- 使用者直接要求人工；
- 超出 agent authority；
- 身份、付款、刪除、發布或外部通訊；
- 政策例外或合規判斷；
- 多個可信來源衝突；
- 必要資料缺失且無安全預設；
- retry budget 用盡或持續無進展。

不要用 sentiment 猜測取代明確人工要求，也不要單靠模型自報 confidence。Confidence
只有經歷史標註資料校準後，才適合作 routing signal。

### 問一個可行動的問題

Clarifying question 應縮小真正阻塞的決策，例如「你要將退款退回原付款方式，還是帳戶
credit？」而不是籠統問「可以提供更多資訊嗎？」如果其他獨立工作仍可進行，非同步
workflow 可先保存 state、排入 review queue，再處理不依賴答案的分支。

### Human handoff

Handoff 要讓 reviewer 不讀完整 transcript 也能決策，包含 context、current state、
decision required、evidence、risk、recommendation 和 timeout。核准回來後從持久化
checkpoint 恢復，並重新確認易變外部狀態。

## 5.3 在多代理系統中傳遞錯誤

### 錯誤是 orchestration data

Subagent failure 不是一段要被隱藏的 log，而是 coordinator 決策所需資料。建議 schema
包含：

- `status`：success、partial 或 failed；
- `error_category` 和 `code`；
- `retryable`；
- `attempts`；
- `partial_results`；
- `coverage_gap`；
- `sources_checked`；
- `recommended_next_action`。

Coordinator 根據全域目標決定是否重試、換工具、換 worker、使用 partial result、降級或
升級。Subagent 不應自行終止整個 workflow。

### Local recovery 與 global recovery

短暫 timeout 可由 subagent 在局部 retry budget 內處理，避免 coordinator 管理每個細節。
若需要改變研究範圍、成本、工具權限或使用 partial result，則屬於全域決策，應交回
coordinator。

### Partial success

Research system 中，一個市場來源失敗不一定要丟棄其他四個市場。若結果仍有用，可交付
partial report，但必須標示未覆蓋範圍、失敗原因和可能影響。Silent omission 會讓讀者
錯把部分資料當成完整結論。

### Retry storm

若 coordinator 和 subagent 都各自做多次重試，總 calls 可能倍增。Retry ownership、
per-layer budget 和 idempotency 必須清楚；否則暫時 rate limit 可能演變成更嚴重負載。

## 5.4 在大型 codebase 探索中管理 context

### Map before depth

不要一開始讀取所有檔案。先建立：

- repository top-level structure；
- build、runtime 和 test entry points；
- 核心 packages／services；
- symbols 和 dependency paths；
- 本次需求可能影響的範圍。

接著使用 Glob 找檔案、Grep 找 symbols、Read 讀必要內容。每輪探索都應回答一個問題，
例如「authorization 在哪裡強制？」而不是無目的收集文字。

### Local 與 integration context 分離

Per-file analysis 需要檔案內詳細 context；cross-file analysis 需要介面、data flow 和
summaries。把兩者同時塞進單次 prompt 容易注意力失衡。可讓 subagents 或 local passes
先產生 structured findings，再由 integration pass 檢查跨檔案關係。

### 保存 map 與 decisions

Repository map、修改計畫、已排除路徑和 design decisions 可放入 progress artifact。
工具的大量原始輸出不必保留在 active context；保存 query、關鍵結果與可重新取得的
reference 即可。

### 失效管理

檔案修改後，先前 analysis 可能 stale。應以 changed files 和 dependency map 做 targeted
re-analysis，而不是假設所有摘要仍有效，也不必每次重讀整個 repository。

## 5.5 設計 human review 與 confidence calibration

### 自報 confidence 的限制

模型輸出 0.92 不代表在真實資料中有百分之九十二正確率。要用標註 dataset 將 signal 和
實際 outcome 比較，並按 document type、field、language、case type 或風險層分組。

總體 accuracy 可能掩蓋少數但關鍵類別。例如 invoice vendor 抽取很好，但 bank account
欄位在掃描文件表現差。Routing 應使用 field-level 或 case-level signal。

### Calibration workflow

1. 定義正確、錯誤和需人工的 ground truth。
2. 收集模型輸出、validation signals 和 reviewer decision。
3. 依區段比較 signal 與實際 error rate。
4. 設定 automation、review 和 reject thresholds。
5. 監測 drift 與 reviewer overturn rate。
6. 定期重新校準。

Threshold 也要考慮 impact。低風險摘要可容許較高自動化；付款或醫療決策即使模型表現
良好，仍可能要求人工 accountability。

### Human review 的容量

若所有案例都升級，人類 queue 會失去作用。應優先處理高影響、高不確定、新型 failure
和來源衝突。Over-escalation 和 under-escalation 都要量測，並把 reviewer feedback 回饋
到 prompt、schema、retrieval 和 routing。

## 5.6 保存 provenance 並處理多來源不確定性

### Claim-level provenance

只在報告末尾列十個 URL，無法知道哪個來源支持哪個 claim。可靠 schema 應將每個重要
claim 與下列資訊關聯：

- source title／URL／document ID；
- publication 或 effective date；
- author／organization；
- page、section 或 evidence excerpt；
- retrieval time；
- transformation 或計算方式。

Subagent handoff 也應保留這些 metadata，避免 synthesis 時來源消失。

### 來源衝突

遇到兩個可信來源給出不同數值，不應平均或無聲選一個。先檢查：

- 定義和測量期間是否相同；
- publication date 和版本；
- primary source 或 secondary summary；
- 地理、樣本和適用範圍；
- 是否一個來源已被更新。

若仍無法消解，輸出應保留雙方 claim、各自 attribution、可信度依據和需要進一步確認的
問題。

### 區分知識狀態

報告可明確標示：

- **Established**：多個高品質來源一致；
- **Single-source**：只有一個可信來源；
- **Contested**：可信來源互相衝突；
- **Unknown**：沒有足夠證據；
- **Inference**：由已知事實推導，而非來源直接陳述。

這比把所有句子寫成同樣肯定更可靠，也讓 human reviewer 知道注意力應放在哪裡。

## Reliability 決策總表

| 問題 | 優先策略 | 原因 |
|---|---|---|
| 長 session 接近 context limit | Server-side compaction + structured state | 保留連續性並控制 active context。 |
| 大量原始工具輸出 | External artifact + reference | 避免 context pollution。 |
| 最新狀態可能改變 | 重新查 source of truth | 摘要與 memory 可能 stale。 |
| 低風險且有安全預設 | 明示假設後繼續 | 避免不必要阻塞。 |
| 高風險或取決於使用者意圖 | Clarify／human review | 不替使用者作不可逆決定。 |
| 單一 subagent 失敗 | Structured partial result | 讓 coordinator 決定全域恢復。 |
| 模型自報低 confidence | 先校準，再用於 routing | 原始信心不是可靠機率。 |
| 多來源互相矛盾 | 保留 attribution 與 contested 狀態 | 不製造虛假確定性。 |

文字結論是：context management 的目的不是塞入最多資料，而是讓最相關、最新且可驗證的
資訊維持可用；reliability 則要求每個錯誤、假設和 claim 都能被後續角色理解與追查。

## 本章摘要

Context window 是有限且會退化的工作記憶。長任務應結合 server-side compaction、
structured notes、external artifacts、retrieval 和 subagent isolation。人工升級要根據
reversibility、impact、authority 和 intent，而不是未校準的模型自報 confidence。
Multi-agent errors 必須攜帶 partial results 與 coverage gaps；研究結論必須保留
claim-level provenance，對衝突與未知保持透明。

## 官方來源

- [CCAR-F Exam Guide](README.md#官方來源)
- [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction)
- [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing)
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Trustworthy agents in practice](https://www.anthropic.com/research/trustworthy-agents)

[上一領域：Prompt Engineering](04-prompt-structured-output.md)｜
[返回 CCAR-F 索引](README.md)｜[下一章：平台課程](06-platform-courses.md)
