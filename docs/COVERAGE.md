# 官方考綱覆蓋表

> 查核基準：CCAR-F Exam Guide v1.0、CCAR-P Exam Guide v1.0  
> 查核日期：2026-07-29

本表回答兩個問題：

1. 官方考綱的每一項能力，是否在中文教材中有可學習的解釋？
2. 教材內容能否追溯到 Exam Guide、官方課程公開綱要或 Anthropic 公開技術文件？

「已覆蓋」表示正文包含概念、選型、失敗模式或情境判斷；不表示本輪已提供 Lab、
題庫或模擬考。後三者依需求留待下一階段。

---

## CCAR-F：30 項 Exam Guide objectives

### Domain 1：Agentic Architecture & Orchestration（27%）

| 項目 | 中文能力範圍 | 教材位置 | 狀態 |
|---|---|---|---|
| 1.1 | Agentic loop、`stop_reason`、終止與錯誤處理 | [1.1 設計並實作 agentic loop](CCAR-F/01-agentic-architecture.md#11-設計並實作-agentic-loop) | 已覆蓋 |
| 1.2 | Coordinator–subagent orchestration | [1.2 多代理編排](CCAR-F/01-agentic-architecture.md#12-以-coordinatorsubagent-模式編排多代理) | 已覆蓋 |
| 1.3 | Subagent invocation、context passing、spawning | [1.3 Subagent 設定](CCAR-F/01-agentic-architecture.md#13-設定-subagent-invocationcontext-passing-與-spawning) | 已覆蓋 |
| 1.4 | Enforcement、handoff 與 multi-step workflow | [1.4 Workflow](CCAR-F/01-agentic-architecture.md#14-以-enforcement-與-handoff-實作多步驟-workflow) | 已覆蓋 |
| 1.5 | Hooks、工具攔截與資料正規化 | [1.5 Hooks](CCAR-F/01-agentic-architecture.md#15-使用-hooks-攔截工具與正規化資料) | 已覆蓋 |
| 1.6 | 複雜工作流程的任務拆解 | [1.6 任務拆解](CCAR-F/01-agentic-architecture.md#16-為複雜-workflow-設計任務拆解) | 已覆蓋 |
| 1.7 | Session state、resume、fork 與 isolation | [1.7 Session](CCAR-F/01-agentic-architecture.md#17-管理-session-stateresumption-與-forking) | 已覆蓋 |

### Domain 2：Tool Design & MCP Integration（18%）

| 項目 | 中文能力範圍 | 教材位置 | 狀態 |
|---|---|---|---|
| 2.1 | 清楚的 tool description、schema 與 boundary | [2.1 工具介面](CCAR-F/02-tools-mcp.md#21-設計描述清楚邊界明確的工具介面) | 已覆蓋 |
| 2.2 | Structured tool errors 與 retry taxonomy | [2.2 Structured errors](CCAR-F/02-tools-mcp.md#22-為-mcp-tools-實作-structured-errors) | 已覆蓋 |
| 2.3 | Tool distribution、selection 與 `tool_choice` | [2.3 Tool choice](CCAR-F/02-tools-mcp.md#23-合理分配工具並設定-tool-choice) | 已覆蓋 |
| 2.4 | MCP server 與 Claude Code／agent 整合 | [2.4 MCP 整合](CCAR-F/02-tools-mcp.md#24-將-mcp-servers-整合進-claude-code-與-agent-workflows) | 已覆蓋 |
| 2.5 | Claude Code built-in tools 的選擇 | [2.5 Built-in tools](CCAR-F/02-tools-mcp.md#25-有效選擇-claude-code-built-in-tools) | 已覆蓋 |

### Domain 3：Claude Code Configuration & Workflows（20%）

| 項目 | 中文能力範圍 | 教材位置 | 狀態 |
|---|---|---|---|
| 3.1 | `CLAUDE.md` hierarchy、scope、imports、memory | [3.1 Memory hierarchy](CCAR-F/03-claude-code.md#31-設定-claudemd-hierarchyscope-與模組化) | 已覆蓋 |
| 3.2 | Reusable Skills、commands 與 frontmatter | [3.2 Skills](CCAR-F/03-claude-code.md#32-建立-reusable-skills-與-commands) | 已覆蓋 |
| 3.3 | Path-specific rules 與條件式載入 | [3.3 Rules](CCAR-F/03-claude-code.md#33-使用-path-specific-rules-條件式載入慣例) | 已覆蓋 |
| 3.4 | Plan mode 與 direct execution 選型 | [3.4 Plan 或 direct](CCAR-F/03-claude-code.md#34-決定-plan-mode-或-direct-execution) | 已覆蓋 |
| 3.5 | Iterative refinement 與可驗證小步驟 | [3.5 Iteration](CCAR-F/03-claude-code.md#35-以-iterative-refinement-漸進改善) | 已覆蓋 |
| 3.6 | Non-interactive Claude Code 與 CI/CD | [3.6 CI/CD](CCAR-F/03-claude-code.md#36-將-claude-code-整合進-cicd) | 已覆蓋 |

### Domain 4：Prompt Engineering & Structured Output（20%）

| 項目 | 中文能力範圍 | 教材位置 | 狀態 |
|---|---|---|---|
| 4.1 | 明確 criteria、precision 與 false positive | [4.1 Criteria](CCAR-F/04-prompt-structured-output.md#41-以明確準則提高-precision降低-false-positives) | 已覆蓋 |
| 4.2 | Few-shot examples 與邊界案例 | [4.2 Few-shot](CCAR-F/04-prompt-structured-output.md#42-使用-few-shot-提升一致性與品質) | 已覆蓋 |
| 4.3 | JSON Schema 與 structured output | [4.3 Schema](CCAR-F/04-prompt-structured-output.md#43-用-json-schema-強制-structured-output) | 已覆蓋 |
| 4.4 | Validation、retry 與 targeted feedback | [4.4 Validation loop](CCAR-F/04-prompt-structured-output.md#44-實作-validationretry-與-feedback-loop) | 已覆蓋 |
| 4.5 | Message Batches 與 asynchronous workload | [4.5 Batch](CCAR-F/04-prompt-structured-output.md#45-設計高效率-batch-processing) | 已覆蓋 |
| 4.6 | Multi-instance 與 multi-pass review | [4.6 Review](CCAR-F/04-prompt-structured-output.md#46-設計-multi-instance-與-multi-pass-review) | 已覆蓋 |

### Domain 5：Context Management & Reliability（15%）

| 項目 | 中文能力範圍 | 教材位置 | 狀態 |
|---|---|---|---|
| 5.1 | 長互動 context、compaction 與 structured notes | [5.1 長互動](CCAR-F/05-context-reliability.md#51-在長互動中保存關鍵-conversation-context) | 已覆蓋 |
| 5.2 | Escalation、ambiguity 與 clarification | [5.2 Escalation](CCAR-F/05-context-reliability.md#52-設計-escalation-與-ambiguity-resolution) | 已覆蓋 |
| 5.3 | 多代理 structured error propagation | [5.3 錯誤傳遞](CCAR-F/05-context-reliability.md#53-在多代理系統中傳遞錯誤) | 已覆蓋 |
| 5.4 | 大型 codebase 探索與 context control | [5.4 Codebase context](CCAR-F/05-context-reliability.md#54-在大型-codebase-探索中管理-context) | 已覆蓋 |
| 5.5 | Human review、confidence 與 calibration | [5.5 Human review](CCAR-F/05-context-reliability.md#55-設計-human-review-與-confidence-calibration) | 已覆蓋 |
| 5.6 | Provenance、來源衝突與不確定性 | [5.6 Provenance](CCAR-F/05-context-reliability.md#56-保存-provenance-並處理多來源不確定性) | 已覆蓋 |

CCAR-F 計數：30／30 已覆蓋。

---

## CCAR-P：37 項 Exam Guide objectives

CCAR-P 的五門 prep courses 會跨越多個 Exam Guide domains。下表按考綱 domain
檢查，不以課程數量代替 objective coverage。

### Domain 1：Solution Design & Architecture（17%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 1.1 | 將 business problem 轉為有範圍的 Claude solution | [Business problem](CCAR-P/01-platform-solution-design.md#1-從-business-problem-到可設計的-problem-statement) | 已覆蓋 |
| 1.2 | 設計 end-to-end production architecture | [End-to-end architecture](CCAR-P/01-platform-solution-design.md#2-end-to-end-architecture) | 已覆蓋 |
| 1.3 | 選擇 augmented call、workflow 或 agentic pattern | [Architecture pattern](CCAR-P/01-platform-solution-design.md#3-選擇-augmented-callworkflow-或-agent) | 已覆蓋 |
| 1.4 | 選擇適合 problem shape 的 reference architecture | [Reference architecture](CCAR-P/01-platform-solution-design.md#4-reference-architecture-要配合-problem-shape) | 已覆蓋 |
| 1.5 | Multi-agent orchestration、decomposition 與 handoff | [Orchestration patterns](CCAR-P/01-platform-solution-design.md) | 已覆蓋 |
| 1.6 | 對齊 outcome、cost、risk、SLA 與 operational fit | [Solution brief 與 ADR](CCAR-P/01-platform-solution-design.md#architecture-decision-record) | 已覆蓋 |

### Domain 2：Claude Models, Prompting & Context Engineering（13%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 2.1 | 依品質、延遲、成本與風險選擇 model | [Model selection](CCAR-P/01-platform-solution-design.md#5-model-selection-是-portfolio-decision) | 已覆蓋 |
| 2.2 | System prompt、template、guardrail 與 instruction hierarchy | [Prompt architecture](CCAR-P/01-platform-solution-design.md#6-prompt-與-context-architecture) | 已覆蓋 |
| 2.3 | Few-shot、chaining、classification 與 extraction techniques | [Prompt architecture](CCAR-P/01-platform-solution-design.md#6-prompt-與-context-architecture) | 已覆蓋 |
| 2.4 | Context window、token budget 與 lost-in-the-middle | [Context architecture](CCAR-P/01-platform-solution-design.md#6-prompt-與-context-architecture) | 已覆蓋 |
| 2.5 | Prompt caching、modular content 與 Skills reuse | [Caching 與 modular knowledge](CCAR-P/01-platform-solution-design.md#6-prompt-與-context-architecture) | 已覆蓋 |

### Domain 3：Integration（19%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 3.1 | 控制 capability bloat 與 tool surface | [Capability control](CCAR-P/02-enterprise-integration-production.md#3-authenticationauthorization-與-capability-control) | 已覆蓋 |
| 3.2 | Authentication、authorization、tenant 與 least privilege | [Identity and authorization](CCAR-P/02-enterprise-integration-production.md#3-authenticationauthorization-與-capability-control) | 已覆蓋 |
| 3.3 | Accuracy、latency、availability 與 integration boundary | [Production sizing](CCAR-P/02-enterprise-integration-production.md#2-feasibility-與-production-sizing) | 已覆蓋 |
| 3.4 | Observability 與 external system integration | [Observability](CCAR-P/02-enterprise-integration-production.md#7-observability) | 已覆蓋 |
| 3.5 | RAG ingestion、chunking、indexing 與 retrieval | [RAG architecture](CCAR-P/02-enterprise-integration-production.md#5-rag-architecture) | 已覆蓋 |
| 3.6 | API、MCP、event、batch 等 integration protocol | [Integration protocol](CCAR-P/02-enterprise-integration-production.md#4-選擇-integration-protocol) | 已覆蓋 |
| 3.7 | Progressive discovery 與 context／tool surface 控制 | [MCP 與 progressive discovery](CCAR-P/02-enterprise-integration-production.md#4-選擇-integration-protocol) | 已覆蓋 |

### Domain 4：Evaluation, Testing & Optimization（16%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 4.1 | 將 business goal 轉成 quality、latency、cost metrics | [Evaluation strategy](CCAR-P/02-enterprise-integration-production.md#8-evaluation-strategy) | 已覆蓋 |
| 4.2 | 建立代表性 dataset、rubric 與 test framework | [Evaluation dataset](CCAR-P/02-enterprise-integration-production.md#8-evaluation-strategy) | 已覆蓋 |
| 4.3 | A/B、canary 與 iterative evaluation | [Evaluation gate](CCAR-P/02-enterprise-integration-production.md#8-evaluation-strategy) | 已覆蓋 |
| 4.4 | 診斷 prompt、retrieval、hallucination 與 model failure | [Failure slicing](CCAR-P/02-enterprise-integration-production.md#8-evaluation-strategy) | 已覆蓋 |
| 4.5 | Token、latency、throughput 與 cost optimization | [Cost-performance](CCAR-P/02-enterprise-integration-production.md#9-cost-performance-optimization) | 已覆蓋 |
| 4.6 | Logging、monitoring、alert 與 production feedback | [Observability](CCAR-P/02-enterprise-integration-production.md#7-observability) | 已覆蓋 |

### Domain 5：Governance, Safety & Risk Management（14%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 5.1 | 分層 guardrails、screening 與 authorization | [Layered safeguards](CCAR-P/03-responsible-ai-safety-risk.md#3-layered-safeguards) | 已覆蓋 |
| 5.2 | Threat model、prompt injection 與 failure modes | [Threat modeling](CCAR-P/03-responsible-ai-safety-risk.md#2-threat-modeling) | 已覆蓋 |
| 5.3 | Human-in-the-loop 與風險分流 | [Human-in-the-loop](CCAR-P/03-responsible-ai-safety-risk.md#6-human-in-the-loop) | 已覆蓋 |
| 5.4 | Compliance obligation 對應 control、owner、evidence | [Compliance mapping](CCAR-P/03-responsible-ai-safety-risk.md#10-compliance-control-mapping) | 已覆蓋 |
| 5.5 | Bias、fairness、transparency 與 explainability | [Fairness](CCAR-P/03-responsible-ai-safety-risk.md#7-fairness-與-unequal-outcomes)、[Transparency](CCAR-P/03-responsible-ai-safety-risk.md#8-transparency-與-explainability) | 已覆蓋 |

### Domain 6：Stakeholder Communication & Lifecycle Management（14%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 6.1 | Structured discovery 與 stakeholder mapping | [Discovery](CCAR-P/04-stakeholder-lifecycle-gtm.md#2-structured-discovery) | 已覆蓋 |
| 6.2 | 用決策語言溝通 architecture trade-offs | [Trade-offs](CCAR-P/04-stakeholder-lifecycle-gtm.md#4-溝通-architecture-trade-offs) | 已覆蓋 |
| 6.3 | Feedback loop、SLI／SLO／SLA 與 escalation | [Lifecycle feedback](CCAR-P/04-stakeholder-lifecycle-gtm.md#6-lifecycle-feedback-loop)、[SLA](CCAR-P/04-stakeholder-lifecycle-gtm.md#7-slaexpectation-與-escalation) | 已覆蓋 |
| 6.4 | Architecture docs、ADR、guidance 與 handoff | [Documentation](CCAR-P/04-stakeholder-lifecycle-gtm.md#5-architecture-documentation)、[Handoff](CCAR-P/04-stakeholder-lifecycle-gtm.md#8-handoff-與-operational-ownership) | 已覆蓋 |
| 6.5 | Discovery 到 production 與 GTM 的完整 lifecycle | [GTM](CCAR-P/04-stakeholder-lifecycle-gtm.md#10-multi-platform-與-gtm) | 已覆蓋 |

### Domain 7：Developer Productivity & Operational Enablement（7%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 7.1 | Team tooling、shared config、rollout、Skills、spend | [Team environments](CCAR-P/05-team-enablement.md#71-為團隊設定-claude-tools-與-environments) | 已覆蓋 |
| 7.2 | AI-assisted SDLC 與 review discipline | [Developer workflow](CCAR-P/05-team-enablement.md#72-用-ai-assisted-tooling-改善-developer-workflow) | 已覆蓋 |
| 7.3 | Debugging、operational resolution 與 self-sufficiency | [Operations](CCAR-P/05-team-enablement.md#73-debugging-與-operational-issue-resolution) | 已覆蓋 |

CCAR-P 計數：37／37 已覆蓋。

---

## 官方 prep courses 與平台補充

| 官方課程／內容 | 本地中文檔 |
|---|---|
| AI Fluency: Framework & Foundations | [AI Fluency](BASIC/01-ai-fluency.md) |
| Claude 101 | [Claude 101](BASIC/02-claude-101.md) |
| AI Capabilities and Limitations | [AI 的能力與限制](BASIC/03-ai-capabilities-limitations.md) |
| Building with the Claude API | [使用 Claude API 建構應用](BASIC/04-building-with-claude-api.md) |
| Claude Code in Action | [Claude Code 實務入門](BASIC/05-claude-code-in-action.md) |
| Introduction to Model Context Protocol | [MCP 入門](BASIC/06-introduction-to-mcp.md) |
| Claude on Google Cloud | [Google Cloud](CCAR-F/06-platform-courses.md#google-cloud-上的-claude) |
| Claude with Amazon Bedrock | [AWS](CCAR-F/06-platform-courses.md#aws-上的-claude) |
| CCAR-P Professional Prep Path | [CCAR-P 五門中文完整課程](CCAR-P/README.md#官方五門課) |

## 來源邊界

- CCAR-F Exam Guide 公開提供 30 項 objectives、準備建議、情境與 sample
  questions；教材以它作為考試範圍。
- CCAR-P Exam Guide 公開提供 37 項 objectives；教材以它作為考試範圍。
- Partner Academy 公開頁面提供課程順序、時數、介紹與 learning objectives。
- 需要登入的 Partner Academy lesson body 並未公開。因此本文不是逐頁 lesson
  transcript，也不冒充官方中文翻譯。
- 正文是在 Exam Guide 範圍內，依 Anthropic 公開技術文件整理成的中文完整課程。
- `ref/` 中的簡報與 OCR 檔不再作為本輪教材來源。

[返回出版順序](BOOK.md)
