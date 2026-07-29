# 課程 2：企業整合與正式環境

> 官方課程時數：158 分鐘。  
> 主要對應 CCAR-P Domain 3（19%）與 Domain 4（16%）。  
> 官方文件查核日期：2026-07-29。

POC 證明 Claude 在少量示範上可能完成任務；production system 必須證明它在真實輸入、
尖峰負載、dependency failure、成本限制和治理要求下持續達標。本章將 integration、
evaluation、resilience 和 observability 合成同一個 production readiness framework。

## 學習成果

完成本章後，你應能：

- 從 POC 建立 measurable acceptance criteria 和 release gates；
- 設計 authentication、authorization、data handling 和 protocol boundaries；
- 為 RAG 選擇 chunking、hybrid retrieval、reranking 和 freshness strategy；
- 建立 retries、timeouts、fallbacks、circuit breakers 和 idempotency；
- 設計 traces、metrics、logs、cost attribution 和 operational alerts；
- 使用 offline eval、shadow、A/B test 和 staged rollout 驗證變更。

## 1. POC 與 production 的證據差距

### POC 通常沒有證明什麼

成功 demo 往往只代表：

- 少量手選輸入可工作；
- 開發者在場時可以修正；
- dependency、權限和資料品質剛好正常；
- 沒有真實 concurrency、latency 或 budget；
- 沒有量測長尾 failures；
- 沒有版本升級與 rollback。

Production readiness 需要真實 task distribution、edge cases、load、security review、
runbook、owner 和可觀測性。

### Acceptance criteria

把「品質很好」轉成多維目標，例如：

- Extraction field accuracy 大於指定門檻；
- P95 end-to-end latency 低於 SLA；
- 每件成功 case 的平均成本低於 budget；
- 高風險 tool call 未授權執行率為零；
- grounded answer 的 citation support rate 達標；
- escalation rate 和 reviewer queue 在容量內；
- availability、recovery time 和 error budget 達標。

單一 aggregate score 會掩蓋 critical slices。應按語言、客戶類型、文件格式、風險和工具
路徑分組觀察。

### Change gate

任何 model、prompt、tool schema、retrieval、chunking、policy 或 orchestration 變更都可能
改變行為。Release pipeline 應先跑 regression suite，再進 shadow／canary，達標才擴大。
重要 artifacts 版本化，才能 rollback 和 root-cause。

## 2. Feasibility 與 production sizing

### Volume model

估算至少包含：

```text
daily_requests
× average turns per request
× average input and output tokens
× model price
+ retrieval／tool／storage／egress cost
+ retries、evals 和 human review cost
```

平均值不足以設計 capacity，還要考慮峰值 concurrency、P95 tokens、cache hit rate、batch
比例、rate limits 和 seasonal burst。Agent 的 turns 具有變異性，應設 max budget 並量測
每個 outcome 的成本，而不是只看單次 API call。

### Latency budget

將 end-to-end SLA 拆成：

- authentication 和 policy；
- retrieval；
- model time to first token 與 generation；
- tool round trips；
- validation 和 retries；
- human review；
- downstream write。

如果總 SLA 是兩秒，含三次序列 tool call 的 agent 幾乎不可能合格。此時可 parallelize
獨立 reads、precompute、cache，或改成 deterministic workflow／smaller model。

### Boundary conditions

正式 proposal 應寫出不處理的情況，例如文件超過上限、語言不支援、來源過期、使用者
未授權、confidence 未達門檻、dependency 不可用。Boundary 不是產品缺點，而是防止
silent failure 的契約。

## 3. Authentication、authorization 與 capability control

### Authentication 不等於 authorization

Authentication 確認呼叫者身份；authorization 決定該身份對特定 resource 和 action
可以做什麼。Agent 已登入企業 SSO，不代表它可以代表使用者刪除帳號或讀取所有客戶資料。

每次 tool call 應帶入可驗證 principal、scope 和 resource context，由 backend 執行
authorization。不要讓模型生成或解讀 access-control decision。

### Capability bloat

檢查 agent configuration：

- 是否提供任務不需要的 tools；
- 是否有過度寬廣 OAuth scopes；
- MCP server 是否暴露全部 backend operations；
- service identity 是否跨 tenant；
- read-only use case 是否持有 write permission；
- subagent 是否繼承主 agent 全部能力。

最有效的 risk reduction 通常是移除 capability，而不是增加 prompt 警告。

### Credential handling

使用 short-lived token、workload identity、secret manager 和 rotation。Secrets 不進入
prompt、tool result、logs 或 repository。若 agent 只需要代表使用者執行一項操作，可使用
down-scoped token，而不是把完整 session credential 暴露給多個 tools。

### Multi-tenant isolation

Tenant ID 不應由模型自由輸入後直接信任。Runtime 從 authenticated principal 綁定 tenant，
並在 retrieval、cache、logs、vector index 和 artifact store 一致套用。任何跨 tenant
共享都需明確設計和測試。

## 4. 選擇 integration protocol

### Direct API／SDK

適合 application backend 對 Claude inference 的明確整合。優點是 request lifecycle、
error handling 和 observability 直接；代價是應用自行管理 orchestration 與 tools。

### MCP

適合以標準方式讓多個 Claude hosts 發現 tools、resources 和 prompts。它降低 point-to-point
adapter，但仍需 authentication、authorization、versioning 和 server governance。

MCP 不應用來取代所有內部 API。若服務之間需要 deterministic high-throughput transaction，
一般 service API 或 event bus 更合適；MCP 面向 model/host capability integration。

### CLI

Claude Code non-interactive CLI 適合 repository、CI 和開發者 automation。它不是一般
低 latency customer-facing service runtime。

### Agent-to-agent

適合獨立 agent systems 需要委派和回傳 structured result。必須定義 identity、task
contract、timeout、error、provenance 和 trust boundary。不要把自由文字聊天當 enterprise
protocol。

### Progressive discovery

工具目錄很大時，可先提供 catalog／resource 或 tool search，再載入所需 schema。這可減少
context，但增加 discovery latency 和 failure path。工具少而穩定時，monolithic preload
更簡單。選擇應基於實際 tool count、cache 和 selection eval。

## 5. RAG architecture

### Ingestion

RAG 成敗常在 query 前就決定。Ingestion 應處理：

- parsing、OCR 和 layout；
- metadata、permissions 和 source version；
- chunk boundaries 和 overlap；
- embedding 和 lexical index；
- deletion、refresh 和 re-index；
- quality checks 和 provenance。

若更新文件後突然 hallucinate，先檢查 parsing、index freshness 和 retrieved chunks，
而不是立即換 model。

### Chunking

固定 token chunking 容易實作，但可能切斷語意。Structure-aware chunking 可依 heading、
paragraph、table 或 code symbol 保留單元。Chunk 太小缺 context，太大降低 retrieval
precision 並增加 tokens。

應用真實 query eval 比較 chunk size、overlap 和 metadata filter，不能只採通用數字。

### Semantic、BM25 與 hybrid search

Embeddings 擅長語意相似，BM25 擅長精確詞、代碼、產品編號和稀有名稱。Hybrid retrieval
結合兩者，再以 reranker 排序。Anthropic 的 Contextual Retrieval 會在 embedding 和 BM25
索引前為 chunk 加入文件脈絡，降低 chunk 脫離全文後的資訊損失。

不必對每個 dataset 一律使用最複雜 pipeline。用 retrieval eval 比較 recall、precision、
latency 和 cost。

### Retrieval evaluation

至少分開量測：

- **Retrieval**：正確 evidence 是否進入 top-k；
- **Generation**：給定正確 evidence 時是否回答正確；
- **Citation**：claim 是否真的由引用支持；
- **Freshness**：更新、刪除和 permission 是否反映；
- **End-to-end**：使用者任務是否成功。

如果正確 chunk 根本沒被取回，改 prompt 的效果有限；若 chunk 正確但回答錯，再診斷
context assembly、prompt 或 model。

## 6. Reliability patterns

### Timeout 與 retry

每個 dependency 設合理 timeout。Transient 429、connection 和 5xx 可依 `retry-after`
或 exponential backoff with jitter 重試；400 validation、401 authentication、403
permission 通常需要改 request 或設定。

官方 SDK 可能已對部分 transient errors 自動 retry。Application 再包一層時要計算總次數，
避免 retry amplification。

### Idempotency

Read 可安全重試的機率高；payment、email、ticket create 等 write 必須使用 idempotency
key、deduplication 或先查狀態。否則 network timeout 後無法知道第一次是否已成功，重試
可能產生重複 side effect。

### Circuit breaker

Dependency 持續失敗時，circuit breaker 暫停新 calls，避免耗盡 threads、tokens 和 quota。
Open 狀態可使用 fallback、queue 或 fail fast；經過 cooldown 後以少量 probe 進入 half-open。

### Fallback 與 graceful degradation

Fallback 必須預先驗證。例如 primary retrieval 不可用時，是否能用快取資料，資料可接受
多舊？大型 model 不可用時，smaller model 是否通過同一 critical eval？降級結果必須標示
coverage 和 quality，不可 silent。

高風險 transaction 若缺少 authorization dependency，應 fail closed，而不是降級跳過。

## 7. Observability

### 三種訊號

- **Metrics**：request count、latency、tokens、cost、error、cache hit、tool use、
  escalation 和 success rate。
- **Logs**：structured events、error detail、policy decision、version 和 request ID。
- **Traces**：跨 model、retrieval、tools、subagents 和 human review 的完整因果鏈。

LLM system 需要比傳統 HTTP status 更深入。200 response 可能是錯誤或 ungrounded answer；
tool call 成功也可能造成錯誤 side effect。

### Trace schema

每個 run 建議記錄：

- trace／session／user pseudonymous ID；
- model、prompt、tool、index 和 policy version；
- input／output token usage 和 cache；
- retrieval queries、document IDs 和 scores；
- tool name、latency、error 和 side effect reference；
- stop reason、validation 和 escalation；
- final outcome 和 reviewer decision。

敏感 prompt 和 output 不一定能完整記錄。可用 redaction、hash、metadata 或受控 secure log，
依 privacy policy 設 retention。

### Request IDs

保存 Claude `request-id` 以支援診斷。Claude Platform on AWS 還可能有 AWS request ID；
CloudTrail 查詢使用 AWS ID，Anthropic support 使用 Anthropic ID。Correlation layer 應
同時保留。

## 8. Evaluation strategy

### Offline eval

在 release 前使用版本化 dataset。Grader 優先順序通常是：

1. deterministic code grader；
2. domain-specific rule／simulator；
3. 經驗證的 LLM grader；
4. human expert。

複雜任務可混合多種 graders。Agent 不必遵循唯一 path，應評估 end state、重要 process
constraints 和 side effects。

### Dataset

Dataset 包含真實 distribution、edge、historical failure、adversarial 和 negative cases。
Train／prompt examples 與 held-out eval 分開。Production incidents 應轉成 regression cases。

### Online experiment

安全順序可為：

```text
offline regression
→ shadow traffic
→ internal／allowlisted users
→ canary
→ controlled A/B
→ staged rollout
```

每階段有 abort threshold 和 rollback。高風險 safety regression 不應等待統計顯著才停止。

### A/B test

預先寫出 hypothesis、primary metric、guardrail metrics、sample unit、minimum detectable
effect、duration 和 stopping rule。避免同時看數十 metrics 再挑顯著者，也不要因早期波動
提早宣布勝出。

LLM outputs 可能影響同一使用者後續行為，randomization unit 應避免 contamination。
除了平均品質，也看 long-tail latency、cost、escalation 和 critical error。

## 9. Cost-performance optimization

依序優化：

1. 移除不需要的 calls 和 agents；
2. 減少不相關 context 和 tool definitions；
3. 使用 prompt caching；
4. 平行化真正獨立 calls；
5. 以 routing 將簡單任務交給較小 model；
6. 非即時工作用 batch；
7. 調整 output length 和 retrieval top-k；
8. 用 eval 確認品質沒有越過門檻。

只降低每 call 成本可能提高 retry、人工 review 或錯誤成本。最佳化單位應是 successful
business outcome，而不是 raw token。

## Production readiness checklist

- 有具 owner 的 acceptance criteria 和 eval suite。
- Identity、authorization 和 tenant isolation 已測試。
- Data classification、retention 和 redaction 已定義。
- Tool capabilities 最小化，writes 有 idempotency。
- RAG 有 freshness、permission 和 retrieval eval。
- Timeout、retry、fallback、circuit breaker 和 failure policy 已定義。
- Traces 可跨 inference、retrieval、tools 和 review。
- Capacity、quota、peak cost 和 spend controls 已驗證。
- Runbook、on-call、rollback 和 incident response 已準備。
- Model、prompt、schema、index 和 policy change 均經 release gate。

## 本章摘要

Production architecture 的核心是可量測和可恢復。Integration 必須同時處理 identity、
authorization、protocol 和 data boundary；RAG 必須把 ingestion、freshness、retrieval
與 generation 分開評估；reliability 必須有 bounded retries、idempotency、circuit
breaker 和 explicit degradation。Observability 要追蹤完整 run，而 evaluation 和 staged
rollout 則是所有變更進入 production 的 gate。

## 官方來源

- [CCAR-P Professional Prep Course](README.md#官方來源)
- [Claude API errors](https://platform.claude.com/docs/en/api/errors)
- [Rate limits](https://platform.claude.com/docs/en/api/rate-limits)
- [Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval)
- [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)

[上一課：Solution Design](01-platform-solution-design.md)｜[返回 CCAR-P 索引](README.md)｜
[下一課：Responsible AI](03-responsible-ai-safety-risk.md)
