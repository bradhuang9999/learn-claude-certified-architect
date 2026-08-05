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
| 1.1 | Agentic loop、`stop_reason`、終止與錯誤處理 | [1.1 代理基礎](CCAR-F/01-agentic-architecture/1-1-agent-fundamentals.md) | 已覆蓋 |
| 1.2 | Coordinator–subagent orchestration | [1.3 多代理編排](CCAR-F/01-agentic-architecture/1-3-orchestration.md) | 已覆蓋 |
| 1.3 | Subagent invocation、context passing、spawning | [1.3 多代理編排](CCAR-F/01-agentic-architecture/1-3-orchestration.md) | 已覆蓋 |
| 1.4 | Enforcement、handoff 與 multi-step workflow | [1.4 可靠性與升級](CCAR-F/01-agentic-architecture/1-4-reliability-escalation.md) | 已覆蓋 |
| 1.5 | Hooks、工具攔截與資料正規化 | [3.4 Hooks、SDK 與 CI/CD](CCAR-F/03-claude-code/3-4-hooks-sdk-cicd.md) | 已覆蓋 |
| 1.6 | 複雜工作流程的任務拆解 | [1.2 任務拆解](CCAR-F/01-agentic-architecture/1-2-task-decomposition.md) | 已覆蓋 |
| 1.7 | Session state、resume、fork 與 isolation | [1.3 多代理編排](CCAR-F/01-agentic-architecture/1-3-orchestration.md) | 已覆蓋 |

### Domain 2：Tool Design & MCP Integration（18%）

| 項目 | 中文能力範圍 | 教材位置 | 狀態 |
|---|---|---|---|
| 2.1 | 清楚的 tool description、schema 與 boundary | [2.1 工具設計與選擇](CCAR-F/02-tools-mcp/2-1-tool-design.md) | 已覆蓋 |
| 2.2 | Structured tool errors 與 retry taxonomy | [2.1 工具設計與選擇](CCAR-F/02-tools-mcp/2-1-tool-design.md) | 已覆蓋 |
| 2.3 | Tool distribution、selection 與 `tool_choice` | [2.1 工具設計與選擇](CCAR-F/02-tools-mcp/2-1-tool-design.md) | 已覆蓋 |
| 2.4 | MCP server 與 Claude Code／agent 整合 | [2.2 MCP 基礎](CCAR-F/02-tools-mcp/2-2-mcp-fundamentals.md) | 已覆蓋 |
| 2.5 | Claude Code built-in tools 的選擇 | [2.3 MCP 傳輸與正式環境](CCAR-F/02-tools-mcp/2-3-mcp-transport-production.md) | 已覆蓋 |

### Domain 3：Claude Code Configuration & Workflows（20%）

| 項目 | 中文能力範圍 | 教材位置 | 狀態 |
|---|---|---|---|
| 3.1 | `CLAUDE.md` hierarchy、scope、imports、memory | [3.2 CLAUDE.md 階層與設定](CCAR-F/03-claude-code/3-2-claude-md-hierarchy.md) | 已覆蓋 |
| 3.2 | Reusable Skills、commands 與 frontmatter | [3.3 命令、技能與子代理](CCAR-F/03-claude-code/3-3-commands-skills-subagents.md) | 已覆蓋 |
| 3.3 | Path-specific rules 與條件式載入 | [3.2 CLAUDE.md 階層與設定](CCAR-F/03-claude-code/3-2-claude-md-hierarchy.md) | 已覆蓋 |
| 3.4 | Plan mode 與 direct execution 選型 | [3.3 命令、技能與子代理](CCAR-F/03-claude-code/3-3-commands-skills-subagents.md) | 已覆蓋 |
| 3.5 | Iterative refinement 與可驗證小步驟 | [3.3 命令、技能與子代理](CCAR-F/03-claude-code/3-3-commands-skills-subagents.md) | 已覆蓋 |
| 3.6 | Non-interactive Claude Code 與 CI/CD | [3.4 Hooks、SDK 與 CI/CD](CCAR-F/03-claude-code/3-4-hooks-sdk-cicd.md) | 已覆蓋 |

### Domain 4：Prompt Engineering & Structured Output（20%）

| 項目 | 中文能力範圍 | 教材位置 | 狀態 |
|---|---|---|---|
| 4.1 | 明確 criteria、precision 與 false positive | [4.1 提示基礎](CCAR-F/04-prompt-structured-output/4-1-prompt-fundamentals.md) | 已覆蓋 |
| 4.2 | Few-shot examples 與邊界案例 | [4.2 範例、推理與輸出引導](CCAR-F/04-prompt-structured-output/4-2-examples-reasoning-sampling.md) | 已覆蓋 |
| 4.3 | JSON Schema 與 structured output | [4.3 結構化輸出與評估](CCAR-F/04-prompt-structured-output/4-3-structured-output-eval.md) | 已覆蓋 |
| 4.4 | Validation、retry 與 targeted feedback | [4.3 結構化輸出與評估](CCAR-F/04-prompt-structured-output/4-3-structured-output-eval.md) | 已覆蓋 |
| 4.5 | Message Batches 與 asynchronous workload | [4.3 結構化輸出與評估](CCAR-F/04-prompt-structured-output/4-3-structured-output-eval.md) | 已覆蓋 |
| 4.6 | Multi-instance 與 multi-pass review | [4.3 結構化輸出與評估](CCAR-F/04-prompt-structured-output/4-3-structured-output-eval.md) | 已覆蓋 |

### Domain 5：Context Management & Reliability（15%）

| 項目 | 中文能力範圍 | 教材位置 | 狀態 |
|---|---|---|---|
| 5.1 | 長互動 context、compaction 與 structured notes | [5.1 上下文視窗管理](CCAR-F/05-context-reliability/5-1-context-window.md)、[5.3 Scratchpad 與委派](CCAR-F/05-context-reliability/5-3-scratchpad-delegation.md) | 已覆蓋 |
| 5.2 | Escalation、ambiguity 與 clarification | [5.2 錯誤升級與傳播](CCAR-F/05-context-reliability/5-2-error-propagation.md) | 已覆蓋 |
| 5.3 | 多代理 structured error propagation | [5.2 錯誤升級與傳播](CCAR-F/05-context-reliability/5-2-error-propagation.md) | 已覆蓋 |
| 5.4 | 大型 codebase 探索與 context control | [5.3 Scratchpad 與委派](CCAR-F/05-context-reliability/5-3-scratchpad-delegation.md) | 已覆蓋 |
| 5.5 | Human review、confidence 與 calibration | [5.4 信心與引用](CCAR-F/05-context-reliability/5-4-confidence-citation.md) | 已覆蓋 |
| 5.6 | Provenance、來源衝突與不確定性 | [5.4 信心與引用](CCAR-F/05-context-reliability/5-4-confidence-citation.md) | 已覆蓋 |

CCAR-F 計數：30／30 已覆蓋。

---

## CCAR-P：37 項 Exam Guide objectives

CCAR-P 教材依考試指南七大領域編排，下表按考綱 domain 檢查每一項 objective
的主要落點。

### Domain 1：Solution Design & Architecture（17%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 1.1 | 將業務問題轉為有範圍的 Claude 解決方案 | [1.1 從業務問題到可衡量目標](CCAR-P/01-solution-design/1-1-problem-to-solution.md) | 已覆蓋 |
| 1.2 | 設計端到端正式環境架構 | [1.2 端到端架構解剖](CCAR-P/01-solution-design/1-2-architecture-anatomy.md) | 已覆蓋 |
| 1.3 | 選擇增強型呼叫、工作流程或代理式模式 | [1.3 工作流程模式與代理抉擇](CCAR-P/01-solution-design/1-3-workflow-or-agent.md) | 已覆蓋 |
| 1.4 | 選擇適合問題形態的參考架構 | [1.2 參考架構要配合問題形態](CCAR-P/01-solution-design/1-2-architecture-anatomy.md) | 已覆蓋 |
| 1.5 | 多代理編排、拆解與交接 | [1.4 多代理編排與問題拆解](CCAR-P/01-solution-design/1-4-multi-agent-decomposition.md) | 已覆蓋 |
| 1.6 | 對齊成果、成本、風險、SLA 與營運適配 | [1.1 讓指標與架構相匹配](CCAR-P/01-solution-design/1-1-problem-to-solution.md) | 已覆蓋 |

### Domain 2：Claude Models, Prompting & Context Engineering（13%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 2.1 | 依品質、延遲、成本與風險選擇模型 | [2.1 模型選型、路由與大規模成本](CCAR-P/02-model-prompt-context/2-1-model-selection-routing.md) | 已覆蓋 |
| 2.2 | 系統提示、範本、防護與指令階層 | [2.2 系統提示、防護與注入防禦](CCAR-P/02-model-prompt-context/2-2-system-prompt-guardrails.md) | 已覆蓋 |
| 2.3 | 少樣本、串接、分類與擷取技術 | [2.3 提示技術與迭代精進](CCAR-P/02-model-prompt-context/2-3-prompting-techniques.md) | 已覆蓋 |
| 2.4 | 上下文視窗、詞元預算與注意力預算 | [2.4 上下文是有限資源](CCAR-P/02-model-prompt-context/2-4-context-budget-reuse.md) | 已覆蓋 |
| 2.5 | 提示快取、模組化內容與 Skills 重用 | [2.4 三種重用策略](CCAR-P/02-model-prompt-context/2-4-context-budget-reuse.md) | 已覆蓋 |

### Domain 3：Integration（19%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 3.1 | 控制能力膨脹與工具面 | [3.1 診斷能力膨脹與適當配置](CCAR-P/03-integration/3-1-tool-surface-least-privilege.md) | 已覆蓋 |
| 3.2 | 驗證、授權、租戶與最小權限 | [3.1 最小權限與 MCP 驗證](CCAR-P/03-integration/3-1-tool-surface-least-privilege.md) | 已覆蓋 |
| 3.3 | 準確度、延遲、可用性與整合邊界 | [3.1 準確度與延遲取捨、規模估算](CCAR-P/03-integration/3-1-tool-surface-least-privilege.md) | 已覆蓋 |
| 3.4 | 可觀測性與外部系統整合 | [3.4 追蹤與可觀測性](CCAR-P/03-integration/3-4-tracing-observability.md) | 已覆蓋 |
| 3.5 | RAG 匯入、分塊、索引與檢索 | [3.2 RAG 分塊、檢索與索引設計](CCAR-P/03-integration/3-2-rag-chunking-retrieval.md) | 已覆蓋 |
| 3.6 | API、MCP、事件、批次等整合協定 | [3.3 整合路徑、MCP 與 A2A](CCAR-P/03-integration/3-3-integration-path-mcp-a2a.md) | 已覆蓋 |
| 3.7 | 漸進式探索與上下文／工具面控制 | [3.3 漸進式工具探索](CCAR-P/03-integration/3-3-integration-path-mcp-a2a.md) | 已覆蓋 |

### Domain 4：Evaluation, Testing & Optimization（16%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 4.1 | 將業務目標轉成品質、延遲、成本指標 | [4.1 成功指標與評估維度](CCAR-P/04-evaluation-optimization/4-1-success-metrics.md) | 已覆蓋 |
| 4.2 | 建立代表性資料集、評分準則與測試框架 | [4.2 評估資料集與評分方法](CCAR-P/04-evaluation-optimization/4-2-eval-dataset-grading.md) | 已覆蓋 |
| 4.3 | A/B、金絲雀與迭代評估 | [4.3 A/B 測試與迭代改善迴圈](CCAR-P/04-evaluation-optimization/4-3-ab-testing-diagnosis.md) | 已覆蓋 |
| 4.4 | 診斷提示、檢索、幻覺與模型失敗 | [4.3 診斷框架與幻覺歸因](CCAR-P/04-evaluation-optimization/4-3-ab-testing-diagnosis.md) | 已覆蓋 |
| 4.5 | 詞元、延遲、吞吐量與成本最佳化 | [4.4 延遲、快取與批次經濟](CCAR-P/04-evaluation-optimization/4-4-latency-cost-monitoring.md) | 已覆蓋 |
| 4.6 | 記錄、監控、告警與正式環境回饋 | [4.4 正式環境監控指標](CCAR-P/04-evaluation-optimization/4-4-latency-cost-monitoring.md) | 已覆蓋 |

### Domain 5：Governance, Safety & Risk Management（14%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 5.1 | 分層防護、篩檢與授權 | [5.1 分層防護與輸出篩檢](CCAR-P/05-governance-safety-risk/5-1-layered-guardrails-screening.md) | 已覆蓋 |
| 5.2 | 威脅建模、提示注入與故障模式 | [5.1 注入防禦](CCAR-P/05-governance-safety-risk/5-1-layered-guardrails-screening.md)、[5.2 故障模式](CCAR-P/05-governance-safety-risk/5-2-failure-modes-human-loop.md) | 已覆蓋 |
| 5.3 | 人在迴圈與風險分流 | [5.2 人在迴圈驗證與何時需要人工審查](CCAR-P/05-governance-safety-risk/5-2-failure-modes-human-loop.md) | 已覆蓋 |
| 5.4 | 合規義務對應控制、負責人與證據 | [5.3 合規邊界與控制對應矩陣](CCAR-P/05-governance-safety-risk/5-3-compliance-bias-transparency.md) | 已覆蓋 |
| 5.5 | 偏誤、公平性、透明度與可解釋性 | [5.3 偏誤、公平性與透明度](CCAR-P/05-governance-safety-risk/5-3-compliance-bias-transparency.md) | 已覆蓋 |

### Domain 6：Stakeholder Communication & Lifecycle Management（14%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 6.1 | 結構化探索與利害關係人盤點 | [6.1 結構化探索與需求引出](CCAR-P/06-stakeholder-lifecycle/6-1-discovery-requirements.md) | 已覆蓋 |
| 6.2 | 用決策語言溝通架構取捨 | [6.2 取捨框架、ATAM 與主管溝通](CCAR-P/06-stakeholder-lifecycle/6-2-tradeoffs-slo-release-gates.md) | 已覆蓋 |
| 6.3 | 回饋迴路、SLI／SLO／SLA 與升級 | [6.2 服務等級、錯誤預算與回饋迴路](CCAR-P/06-stakeholder-lifecycle/6-2-tradeoffs-slo-release-gates.md) | 已覆蓋 |
| 6.4 | 架構文件、ADR、指引與交接 | [6.3 決策紀錄、架構文件與交接](CCAR-P/06-stakeholder-lifecycle/6-3-adr-handoff-lifecycle.md) | 已覆蓋 |
| 6.5 | 探索到正式環境與 GTM 的完整生命週期 | [6.3 生命週期與多平台提案](CCAR-P/06-stakeholder-lifecycle/6-3-adr-handoff-lifecycle.md) | 已覆蓋 |

### Domain 7：Developer Productivity & Operational Enablement（7%）

| 項目 | 中文能力範圍 | 主要教材位置 | 狀態 |
|---|---|---|---|
| 7.1 | 團隊工具、共用設定、推行、Skills 與支出 | [7.1 團隊推行、共用設定與支出控制](CCAR-P/07-developer-productivity/7-1-team-rollout-shared-config.md) | 已覆蓋 |
| 7.2 | AI 輔助的開發流程與審查紀律 | [7.2 探索–規劃–執行循環與擴展](CCAR-P/07-developer-productivity/7-2-dev-workflow-triage.md) | 已覆蓋 |
| 7.3 | 除錯、營運問題處理與自立 | [7.2 根因除錯與營運分流](CCAR-P/07-developer-productivity/7-2-dev-workflow-triage.md) | 已覆蓋 |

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
| CCAR-P Professional Prep Path | [CCAR-P 七領域中文完整課程](CCAR-P/README.md#考試七領域) |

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
