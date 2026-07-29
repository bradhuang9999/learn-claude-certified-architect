# 中英術語表

本表統一 CCAR-F 與 CCAR-P 的用語。中文教材保留考試與官方文件常見的英文詞，
第一次閱讀時可先看中文意義；使用語音朗讀時，建議把縮寫展開理解。

## A–C

### Agent

代理。模型可在目標與邊界內自行選擇步驟、呼叫工具、觀察結果並繼續工作，而
不是只完成一次固定的模型呼叫。

### Agentic loop

代理迴圈。系統反覆執行「模型判斷、工具呼叫、回傳工具結果、再次判斷」，直到
完成、失敗、需要人類介入或碰到預算上限。

### Agent SDK

Agent Software Development Kit，代理軟體開發套件。用來以程式建立具有工具、
hooks、sessions 與 subagents 的 Claude agents。

### Architecture Decision Record，ADR

架構決策紀錄。用簡短文件保存背景、選項、決定、理由、後果及重新檢視條件。

### Authentication

身分驗證。回答「呼叫者是誰」。

### Authorization

授權。回答「已驗證的呼叫者可以對哪個資源執行哪個動作」。

### Blast radius

影響半徑。錯誤或受攻擊時，可能受影響的使用者、資料、系統與業務範圍。

### Canary

金絲雀發布。先讓少量真實流量或使用者使用新版，觀察 guardrail metrics 後再
擴大。

### Capability

能力。在代理系統中通常指模型可使用的工具、資料與外部動作。刪除不需要的能力
是 least privilege 最直接的作法。

### Chunking

分塊。RAG ingestion 時把文件切成可索引、可檢索的片段。分塊需兼顧語意完整、
檢索精度與 context 成本。

### Claude Code

Anthropic 的 agentic coding 工具，可讀取 codebase、修改檔案、執行工具並透過
`CLAUDE.md`、Skills、hooks、MCP 和 permissions 擴充及治理。

### Compaction

壓縮。將較早的對話或工作狀態濃縮，以釋放 context window；關鍵限制、決策與
未完成工作必須被保留。

### Confidence calibration

信心校準。檢查系統宣稱的信心是否和真實正確率相符。未校準的自報信心不能單獨
決定高風險自動化。

### Context engineering

上下文工程。選擇、組織、更新模型當下能看到的 instructions、examples、tools、
retrieved evidence 與工作狀態。

### Context window

上下文視窗。一次模型請求可處理的內容範圍；輸入、輸出與部分模型內部推理會
共同消耗可用容量。

### Coordinator

協調代理。負責拆解工作、委派 subagents、合併結果、處理失敗並產出最後答案。

## D–H

### Defense in depth

縱深防禦。以多個獨立控制層降低單點失效，例如 prompt、input screening、
authorization、sandbox、output validation 與人類核准。

### Embedding

向量表示。把文字轉成可比較的數值向量，常用於語意檢索；embedding model 或
資料變更後可能需要重新索引。

### Escalation

升級處理。系統在需求含糊、權限不足、衝突、低信心或高風險時，把決策交給適當
的人或更高層流程。

### Evaluation，eval

評估。使用代表性資料、明確 rubric 與 metrics 判斷模型或完整系統是否達到
品質、延遲、成本、安全和業務門檻。

### Fail closed

安全關閉。當 policy、authorization、screening 或重要 dependency 無法判斷時，
預設不執行高風險動作。

### Few-shot prompting

少樣本提示。在 prompt 中提供少量代表性輸入輸出範例，協助模型學會分類邊界、
格式或判斷標準。

### Grounding

依據化。要求回答以指定的文件、工具結果或可追溯證據為基礎。

### Guardrail

防護欄。限制不安全、不合規或不可靠行為的控制；可位於輸入、模型、工具、輸出
及操作流程各層。

### Hallucination

幻覺。模型產生看似合理但沒有足夠依據或實際錯誤的內容。

### Handoff

交接。在代理之間或人機之間傳遞目標、必要 context、已完成工作、證據、錯誤及
後續責任。

### HITL

Human in the Loop，人類在迴路中。由人類在決策前、執行前或結果後進行審查。
使用時機應依錯誤成本、可逆性與風險決定。

### Hook

掛鉤。在 Claude Code 或 Agent SDK 生命週期的特定事件執行程式化邏輯，例如
攔截工具、驗證輸出或寫入稽核紀錄。

## I–M

### Idempotency

冪等性。同一操作被安全重試多次，最終效果與執行一次相同。涉及寫入或付款的
tool 應特別重視。

### Ingestion

攝取。RAG 將來源文件解析、清理、分塊、加 metadata、建立 embedding 並寫入
索引的流程。

### Instruction hierarchy

指示層級。不同來源的 instructions 具有不同優先權；外部文件中的文字不應被
當成高權限系統指示。

### Jailbreak

越獄。刻意誘導模型繞過既有安全政策或限制的輸入。

### Least privilege

最小權限。只提供完成任務所需的最低工具、資料與動作範圍；不需要的 capability
應直接移除。

### Latency

延遲。請求到結果的時間。架構上要區分 time to first token、完整回覆時間、
tool latency 及 queue time。

### Large language model，LLM

大型語言模型。語音閱讀時可理解為 L、L、M。Claude 是其中一個模型家族。

### MCP

Model Context Protocol，模型上下文協定。它定義 AI application 與外部
servers 交換 tools、resources 與 prompts 的標準方式。

### Metadata

中繼資料。描述資料來源、時間、owner、權限、版本、文件類型或其他屬性的資料；
對檢索過濾與 provenance 很重要。

### Model routing

模型路由。依任務難度、風險、延遲與成本，把請求送到適合的模型或處理流程。

### Multi-agent

多代理。用多個具不同角色、context 或 tools 的 agents 協作。只有在平行化、
專業隔離或 context 分離帶來明確價值時才值得增加複雜度。

## N–R

### Observability

可觀測性。透過 metrics、logs、traces 與 events，從系統外部推斷內部狀態並
定位問題。

### Orchestration

編排。控制任務拆解、執行順序、平行化、handoff、retry、error propagation 與
結果整合。

### Precision

精確率。在系統判為正例的項目中，真正正確的比例。降低 false positive 通常會
提升 precision。

### Progressive discovery

漸進式發現。先提供少量工具或索引資訊，待需要時才載入更完整 schema、resource
或文件，避免 context 與 tool surface 過大。

### Prompt caching

提示快取。重用多次請求共同的 prompt 前綴，以降低重複處理的延遲與成本。

### Prompt injection

提示注入。來自使用者或外部資料的惡意指示，企圖改變系統行為、取得資料或觸發
未授權工具。Indirect prompt injection 指攻擊藏在網站、文件或工具結果中。

### Provenance

來源沿革。保存 claim 來自哪個來源、何時取得、經過哪些處理，以便驗證與處理
衝突。

### RAG

Retrieval-Augmented Generation，檢索增強生成。先從知識庫找出相關資料，再把
資料提供給模型回答。

### Rate limit

速率限制。供應服務限制一段時間內的 requests 或 tokens；系統需以 queue、
backoff、流量整形或容量申請處理。

### Recall

召回率。在所有真正正例中，被系統成功找出的比例。提高 recall 可能同時增加
false positives。

### Retry

重試。只應用於暫時性且可能恢復的失敗，並搭配次數上限、exponential backoff、
jitter 與 idempotency。

### Rollback

回復。把模型、prompt、Skill、MCP、policy 或應用版本退回已知可用狀態。

## S–Z

### Sandbox

沙箱。以作業系統層邊界限制 shell command 及 child processes 能讀寫的檔案和
能連線的網域。

### Schema

結構描述。定義輸出或工具輸入的欄位、型別、required、enum 與其他限制。

### SLI、SLO、SLA

SLI 是 Service Level Indicator，實際量測值。SLO 是 Service Level Objective，
內部目標。SLA 是 Service Level Agreement，對外承諾及可能的補償條款。

### Skill

技能。Claude Code 可發現並按需載入的任務型知識與工作流程，通常包含
`SKILL.md`，也可附帶 scripts、references 或 assets。

### Stop reason

停止原因。Claude API 回應說明模型為何停止，例如自然結束、需要使用工具或碰到
token 上限。Agentic loop 應依它決定下一步。

### Structured output

結構化輸出。讓模型依 JSON Schema 等機器可驗證的格式輸出。格式正確不代表
內容事實正確，仍需 semantic validation。

### Subagent

子代理。由 coordinator 委派、具有特定任務、context 與 tool scope 的 agent。

### Tool

工具。模型可選擇呼叫的程式介面。Tool contract 應清楚描述用途、輸入、輸出、
side effects、錯誤與權限邊界。

### Tool choice

工具選擇控制。用來指定模型可自由選工具、必須使用某工具或不得使用工具。它
不能取代後端 authorization。

### Trace

追蹤。把一次請求跨模型、retrieval、tools 與 services 的操作串起來，協助分析
延遲與錯誤。

### Validation

驗證。Syntactic validation 檢查型別與格式；semantic validation 檢查值是否
符合來源、規則與業務意義。

### Workflow

工作流程。由程式預先定義步驟與分支；相較 agent，可預測性較高，但處理開放式
任務的彈性較低。

[返回出版順序](BOOK.md)
