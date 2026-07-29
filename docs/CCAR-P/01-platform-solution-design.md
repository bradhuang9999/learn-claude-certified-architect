# 課程 1：Claude 平台與解決方案設計

> 官方課程時數：238 分鐘。  
> 主要對應 CCAR-P Domain 1（17%）與 Domain 2（13%）。  
> 官方文件查核日期：2026-07-29。

Professional architect 的工作不是先選模型，而是先決定問題是否適合生成式 AI、Claude
應負責哪一段、哪些責任留在既有系統或人類，以及用什麼證據證明架構選擇合理。本章從
模糊 business request 建立可治理、可量測、可替換的 solution architecture。

## 學習成果

完成本章後，你應能：

- 把 business outcome 轉成 inputs、decisions、actions、feedback 和 constraints；
- 在 augmented call、workflow、single agent 與 multi-agent 間選型；
- 區分 knowledge retrieval 與 live operational state integration；
- 依 quality、latency、cost、context 和平台支援選 model；
- 設計 prompt、context、caching 和 reusable Skills strategy；
- 比較 Claude.ai、API、Agent SDK、Claude Code、MCP 與各 delivery routes。

## 1. 從 business problem 到可設計的 problem statement

### 不要從「做一個 chatbot」開始

「我們需要 AI 客服」描述的是 solution idea，不是 business problem。Discovery 應先找出：

- 哪個流程目前成本高、速度慢或錯誤多；
- 誰使用輸出，誰承擔錯誤；
- 可接受和不可接受的 outcome；
- 哪些資料、工具與權限必須使用；
- volume、latency、availability 和 budget；
- 哪些 decisions 必須由人類保留；
- 目前 baseline 和成功後的量測方式。

較完整的 statement 可能是：「將一線客服查找政策與草擬回覆的平均處理時間降低百分之
三十，同時維持既有品質抽查通過率；退款核准和帳戶刪除仍由具權限人員完成。」這個描述
已指出 Claude 的候選責任、human boundary 和 metrics。

### 將需求拆成工作單元

逐項分析流程中的工作：

1. Input 是自然語言、文件、圖片、事件或 structured record？
2. 工作需要理解、生成、分類、搜尋、規劃或執行？
3. 正確答案來自模型知識、企業文件、live system 還是人類意圖？
4. Output 是建議、草稿、結構化資料或真實 side effect？
5. 如何驗證成功，錯誤是否可逆？

生成式 AI 擅長處理非結構化資料、模糊語意、多樣輸出和可由 feedback 改善的任務；固定
計算、強一致 transaction 和法規硬規則通常應留給 deterministic software。

### Responsibility map

把責任分配給三方：

- **Claude**：理解語意、生成、歸納、彈性規劃。
- **Existing systems**：身份、授權、交易、source of truth、hard constraints。
- **Humans**：意圖、例外、價值判斷、高影響核准和 accountability。

若架構圖把所有工作都放進 Claude，通常表示責任邊界尚未完成。

## 2. End-to-end architecture

### 六個必要層次

完整 solution 應描述：

1. **Entry point**：使用者或上游系統如何發起工作。
2. **Identity and policy**：如何認證、授權、篩選和決定允許能力。
3. **Context assembly**：哪些 instructions、history、retrieval 和 live data 進入模型。
4. **Inference and orchestration**：model、workflow／agent、tools 和 retries。
5. **Output and action**：如何 validation、呈現、寫回或送人工。
6. **Feedback and operations**：logging、evals、SLO、review 和改善。

架構若只有「UI → Claude → response」，就沒有回答 production identity、grounding、
failure、observability 和 governance。

### Normal、failure 與 review paths

每個主要 interaction 都要畫出：

- 正常成功路徑；
- dependency timeout／rate limit；
- retrieval 無結果或來源衝突；
- model refusal／truncation／schema error；
- tool permission 或 business rule failure；
- human approval、timeout 和 resumption。

Professional-level 設計的差別，往往不是 happy path 更複雜，而是 failure paths 可預測、
可恢復且不隱藏品質下降。

## 3. 選擇 augmented call、workflow 或 agent

### Augmented call

單次或少數模型呼叫，加上 retrieval、tools 或 memory，適合路徑簡單、低 latency 且
輸入輸出清楚的任務，例如文件分類、欄位抽取或根據已取得資料草擬回覆。

它的優點是成本和 failure surface 小，容易 evaluation。不要因為產品名稱需要「agent」
就增加自主迴圈。

### Workflow

Workflow 由程式預先決定階段，適合：

- 步驟可預測；
- 稽核和一致性重要；
- 每階段有明確 contract；
- 需要 deterministic gate；
- failure policy 可以事先定義。

Prompt chaining、routing、parallelization 和 evaluator–optimizer 都可作為 workflow
patterns。Workflow 仍可在每一步使用 Claude，但 control flow 不交給模型。

### Agent

Agent 適合步驟數和路徑事前難以預測、需要根據 observations 重新計畫的工作，例如
open-ended research、複雜 codebase 修改和多工具調查。

代價包括更多 turns、latency、tokens、難以重現、compounding errors 和較大 attack
surface。Agent 必須有 budget、tool boundary、progress signal、stop condition 和 human
control。

### Multi-agent

只有在工作有可獨立分支、需要不同 context／tools 或資料量超過單 agent 有效負荷時使用。
Strong dependencies、共享可變狀態和簡短任務通常不適合。

Coordinator 要負責 coverage、conflict resolution、cost 和 failure aggregation。多代理
不是「更多模型投票就更準」，而是以額外計算換取 breadth、specialization 或 context
isolation。

#### Decomposition shapes

拆解方式要跟問題結構一致：

- **按來源拆解**：不同 subagents 搜尋不同資料庫、地區或文件集合，適合研究 breadth。
- **按專業拆解**：安全、財務、法律或程式碼專家各自分析，適合 tool 與 rubric 不同的工作。
- **按 artifact 拆解**：各自處理不同 module、file 或 document，適合邊界清楚的批次工作。
- **按階段拆解**：research、analysis、verification、synthesis 依序執行，適合前後相依。
- **候選與評估分離**：一個角色產生候選，另一角色依 rubric 評估，適合 evaluator–optimizer。

如果所有 subagents 都讀相同 context、用相同 tools、做相同 prompt，最後只用多數決，
通常只是提高成本並複製同一個系統性錯誤。

#### Parallel 或 sequential

可獨立、沒有共享寫入的工作可以平行，以降低 wall-clock latency。例如針對三個市場各自
搜集資料。後一步需要前一步結果時必須循序，例如先取得 customer identity，再允許退款
評估。

不要為追求平行而忽略相依性。兩個 agents 同時修改同一 artifact，會引入 race condition、
衝突和難以歸因的錯誤。可先分配互斥範圍，再由 coordinator 做 integration pass。

#### Handoff contract

Coordinator 委派時應明確提供：

- 任務、scope 與 completion criteria；
- 必要背景和可引用 artifacts；
- 允許的 tools、資料與時間／token budget；
- 期望的 output schema；
- evidence 與 provenance 要求；
- 無資料、衝突、timeout 或部分完成時的回傳方式。

Subagent 不應假設自動繼承 coordinator 的全部 conversation。只說「研究這件事」會讓
subagent 自行猜測目標；明確 handoff 才能使結果可合併。

回傳內容最好區分：

- findings；
- supporting evidence；
- assumptions；
- unresolved questions；
- error／coverage gaps；
- cost 或時間等 execution metadata。

#### Failure aggregation

一個 subagent 失敗時，不一定要讓整個 workflow 全部失敗。Coordinator 應依任務決定：

- 對 transient error 重試或改用 fallback；
- 用 partial results 繼續，但明確標記 coverage gap；
- 對必要來源缺失停止 synthesis；
- 對相互衝突的可靠來源保留 attribution，不強行選一個；
- 超過總體 budget 時停止建立新分支。

Professional-level 的判斷是把 partial failure 當成 architecture contract 的一部分，而
不是在錯誤發生後才臨時補 prompt。

## 4. Reference architecture 要配合 problem shape

### Knowledge assistant

適合根據大量企業文件回答問題。核心元件是 ingestion、chunking、index、retrieval、
reranking、context assembly、citation 和 evals。文件更新後要重新索引並監測 stale
chunks。

### Transactional assistant

需要讀寫 CRM、ticket、order 或 account。Live state 必須透過 authenticated API／tool
取得，不能依賴向量索引。每個 side effect 有 authorization、idempotency、confirmation
與 audit。

### Document processing pipeline

適合 extraction、classification、validation 和 downstream integration。使用 structured
outputs、field evidence、retry taxonomy 和 human review threshold；大量非即時工作可用
batch。

### Research／analysis agent

需要動態搜尋、分解、保存 provenance 和綜合。開放性高，應限制 sources、turns、tokens
和 tool permissions，並對 coverage gaps 和 contested claims 保持透明。

### Coding／developer workflow

以 repository、tests 和 diagnostics 作為 environment feedback。可使用 Claude Code、
Agent SDK、MCP 與 CI integration；成功條件應是 tests、build、diff 和 end state，而不是
模型自述完成。

### Retrieval 不能取代 live integration

RAG 適合相對穩定、以語意搜尋的知識。餘額、庫存、case status、最新權限或即時價格應
從 source system 查詢。把每天匯出的 operational data 放進 vector store，可能造成 stale
且無交易一致性的答案。

判斷問題是：「我需要找相關知識片段，還是需要讀取現在的系統狀態？」前者偏 retrieval，
後者偏 API／MCP tool。

## 5. Model selection 是 portfolio decision

### 評估維度

不要只用「最強模型」。至少比較：

- 任務 accuracy 和 failure distribution；
- context window 與 output requirements；
- tool use、vision、structured output 等 feature；
- time to first token 和 total latency；
- input、output、cache 和 batch cost；
- rate limits、regional availability 和 platform support；
- safety、data handling 和 lifecycle；
- fallback model 的相容性。

高 intelligence model 可處理規劃、複雜 synthesis 和困難 exceptions；較快、低成本 model
可處理 routing、分類和規格穩定的轉換。Model routing 只有在分類本身可靠、切換收益明顯
時才值得。

### Evals 是 model swap gate

模型升級或降級不能只看 benchmark。用代表 production distribution 的 dataset，比較
task metrics、latency、cost、safety 和 edge cases。只有通過 acceptance criteria 才切換；
若不同 use cases 差異大，可採分階段 rollout。

Model identifier、prompt、tool schema 和 retrieval 都應版本化，才能知道品質改變來自哪裡。

## 6. Prompt 與 context architecture

### System prompt 的責任

System prompt 適合定義角色、目標、資料使用規則、行為界線和輸出契約。不要把可以由
code、schema、permission 或 retrieval 解決的問題全部塞進 prompt。

Prompt template 應將 static instructions 與 dynamic user／retrieved content 分開，
使用清楚 delimiters，並避免不可信資料看起來像 instructions。

### Zero-shot、few-shot 與 reasoning

從 zero-shot baseline 開始；若 decision boundary、format 或 edge cases 不穩，再加入少量
高品質 examples。需要複雜規劃時，應提供足夠 budget 和明確目標，而不是要求模型輸出
冗長私有推理。評估的是 final outcome、tool trace 和 evidence。

### Context budget

為每一類內容預留 budget：

- system／policy；
- tools；
- conversation；
- retrieved evidence；
- working notes；
- output。

Context 越大不一定越準。使用 top-k、reranking、compaction、structured notes 和
subagents 讓 active context 保持相關。完整 artifacts 放外部 storage，按需取回。

### Prompt caching

重複 static prefix 可使用 prompt caching。穩定的 system instructions、tools 和 reference
content 放前面，動態 user content 放後面。Caching 降低 latency 和成本，但不修正低品質
prompt，也不改變模型可見的 context。

### Modular prompts 與 Skills

可重用工作知識可包成 Skill，按需載入；企業 prompt templates 應有 version、owner、
tests 和 change process。把所有規則複製到每個應用會造成 drift。

## 7. Platform entry points

### User-facing

Claude.ai 適合人類互動與個人生產力；enterprise plan 可提供組織治理和 connectors，但
不等於自建 application runtime。若需要完全自訂 UX、workflow、logging 或 system
integration，通常使用 API／SDK。

### Build-time

- **Claude API**：最低層的 Messages、tools、batch、files 等 primitives。
- **Agent SDK**：建立可使用 tools、sessions、hooks 和 subagents 的 agent application。
- **Claude Code**：針對軟體工程與 repository 工作的 agentic environment。
- **MCP server**：把外部 tools、resources 和 prompts 以標準協定暴露給 hosts。

MCP 不是 Claude API 的替代品。它解決 capability integration；模型 inference 仍由 host
使用其 delivery route。

### Delivery routes

Direct Claude API、Claude Platform on AWS、Amazon Bedrock、Google Cloud Vertex AI 和
Microsoft Foundry 在 provider、billing、identity、region 和 feature timing 上不同。
先用 compliance、data residency、procurement 和 network boundary 排除不合格選項，再
比較 feature、latency 和 cost。

## Architecture Decision Record

可用 Architecture Decision Record（ADR）記錄：

- Context 和 business outcome；
- assumptions、constraints 和 non-goals；
- considered options；
- decision 和理由；
- quality、cost、latency、security trade-offs；
- failure modes 和 mitigations；
- evidence／evals；
- reversal trigger 和 owner。

Professional architect 的決策應可被另一位工程師檢查、實作和日後推翻，而不是只存在
會議口頭結論。

## 常見失敗模式

- 從 model 或 framework 開始，沒有定義 business baseline。
- 使用 agent 處理固定、可預測且高稽核流程。
- 用 RAG 回答 live operational state。
- 以 context window 很大為由放入所有資料。
- 只看 benchmark 選 model，沒有 production eval。
- 將 prompt instruction 當成 authorization。
- 選 delivery route 只看熟悉度，忽略 residency 和 feature parity。
- 沒有 failure、review 和 feedback path 的架構圖。

## 本章摘要

Solution design 從責任分配和 success criteria 開始。Augmented call、workflow、agent 和
multi-agent 是不同控制與成本層級，應按 problem shape 選擇。Retrieval 提供知識，live
integration 提供現在狀態；兩者不能互相替代。Model、prompt、context 和 delivery route
都應以 eval、governance、latency 和 cost 作出可追溯決策。

## 官方來源

- [CCAR-P Professional Prep Course](README.md#官方來源)
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Claude API overview](https://platform.claude.com/docs/en/api/overview)
- [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [Agent SDK overview](https://platform.claude.com/docs/en/agent-sdk/overview)

[返回 CCAR-P 索引](README.md)｜[下一課：Enterprise Integration](02-enterprise-integration-production.md)
