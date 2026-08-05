# CCAR-P：中文完整課程

> 考試指南版本：1.0，2026 年 7 月生效
> 考試代碼：CCAR-P
> 查核日期：2026-07-29

本目錄依 **CCAR-P 考試指南的七大領域**編排，每個領域一個資料夾，
內含領域概覽與依主題拆分的教學子章。內容以 Anthropic 合作夥伴學院
專業級備考課程的中文講稿為教學來源，並以考試指南的 37 項目標作為內容邊界。

## 重要範圍說明

- 考試指南是官方稱為 **權威參考資料** 的考試範圍。
- 備考課程是免費的官方備考路徑，但官方不保證任何單一課程可以確保通過。
- 本教材依課程講稿整理成連貫教學文（非逐字轉錄），並以官方公開技術文件補齊
  課程未涵蓋、但考綱要求的內容（例如正式環境規模估算、合規控制矩陣、多平台提案）。

## 考試七領域

| 領域 | 權重 | 教材 |
|---|---:|---|
| 1 解決方案設計與架構 | 17% | [領域 1 概覽](01-solution-design/1-0-overview.md) |
| 2 模型、提示與上下文工程 | 13% | [領域 2 概覽](02-model-prompt-context/2-0-overview.md) |
| 3 整合 | 19% | [領域 3 概覽](03-integration/3-0-overview.md) |
| 4 評估、測試與最佳化 | 16% | [領域 4 概覽](04-evaluation-optimization/4-0-overview.md) |
| 5 治理、安全與風險管理 | 14% | [領域 5 概覽](05-governance-safety-risk/5-0-overview.md) |
| 6 利害關係人溝通與生命週期管理 | 14% | [領域 6 概覽](06-stakeholder-lifecycle/6-0-overview.md) |
| 7 開發人員生產力與營運賦能 | 7% | [領域 7 概覽](07-developer-productivity/7-0-overview.md) |

考試指南的官方準備方法、三題範例題目判斷原則與練習考檢討方法，整理於
[考試指南補充](08-exam-guide-preparation.md)。本輪不另建實作練習、題庫或模擬考。

## 完整章節地圖

### 領域 1：解決方案設計與架構（17%）

1. [從業務問題到可衡量目標](01-solution-design/1-1-problem-to-solution.md)
2. [端到端架構解剖與增強型 LLM](01-solution-design/1-2-architecture-anatomy.md)
3. [工作流程模式與代理抉擇](01-solution-design/1-3-workflow-or-agent.md)
4. [多代理編排與問題拆解](01-solution-design/1-4-multi-agent-decomposition.md)

### 領域 2：模型、提示與上下文工程（13%）

1. [模型選型、路由與大規模成本](02-model-prompt-context/2-1-model-selection-routing.md)
2. [系統提示、防護與注入防禦](02-model-prompt-context/2-2-system-prompt-guardrails.md)
3. [提示技術與迭代精進](02-model-prompt-context/2-3-prompting-techniques.md)
4. [上下文預算、快取與提示重用](02-model-prompt-context/2-4-context-budget-reuse.md)

### 領域 3：整合（19%）

1. [工具面、最小權限與整合邊界](03-integration/3-1-tool-surface-least-privilege.md)
2. [RAG 分塊、檢索與索引設計](03-integration/3-2-rag-chunking-retrieval.md)
3. [整合路徑、MCP 與 A2A](03-integration/3-3-integration-path-mcp-a2a.md)
4. [追蹤與可觀測性](03-integration/3-4-tracing-observability.md)

### 領域 4：評估、測試與最佳化（16%）

1. [成功指標與評估維度](04-evaluation-optimization/4-1-success-metrics.md)
2. [評估資料集與評分方法](04-evaluation-optimization/4-2-eval-dataset-grading.md)
3. [A/B 測試與故障診斷](04-evaluation-optimization/4-3-ab-testing-diagnosis.md)
4. [延遲、成本與正式環境監控](04-evaluation-optimization/4-4-latency-cost-monitoring.md)

### 領域 5：治理、安全與風險管理（14%）

1. [分層防護、注入防禦與輸出篩檢](05-governance-safety-risk/5-1-layered-guardrails-screening.md)
2. [故障模式、模型限制與人在迴圈](05-governance-safety-risk/5-2-failure-modes-human-loop.md)
3. [合規邊界、偏誤與透明度](05-governance-safety-risk/5-3-compliance-bias-transparency.md)

### 領域 6：利害關係人溝通與生命週期管理（14%）

1. [結構化探索與需求引出](06-stakeholder-lifecycle/6-1-discovery-requirements.md)
2. [架構取捨溝通與服務等級](06-stakeholder-lifecycle/6-2-tradeoffs-slo-release-gates.md)
3. [決策紀錄、交接與生命週期](06-stakeholder-lifecycle/6-3-adr-handoff-lifecycle.md)

### 領域 7：開發人員生產力與營運賦能（7%）

1. [團隊推行、共用設定與權限政策](07-developer-productivity/7-1-team-rollout-shared-config.md)
2. [開發者工作流程、除錯與營運分流](07-developer-productivity/7-2-dev-workflow-triage.md)

## 官方五門課對照

官方備考路徑以五門課編排，與考試七領域是多對多關係。若你要對照官方學習路徑：

| 順序 | 官方課程 | 時數 | 主要對應領域 |
|---|---|---:|---|
| 1 | Claude 平台與解決方案設計 | 238 分鐘 | [領域 1](01-solution-design/1-0-overview.md)、[領域 2](02-model-prompt-context/2-0-overview.md) |
| 2 | 企業整合與正式環境 | 158 分鐘 | [領域 3](03-integration/3-0-overview.md)、[領域 4](04-evaluation-optimization/4-0-overview.md) |
| 3 | 架構師的負責任 AI、安全與風險 | 114 分鐘 | [領域 5](05-governance-safety-risk/5-0-overview.md) |
| 4 | 利害關係人協作、生命週期與 GTM | 178 分鐘 | [領域 6](06-stakeholder-lifecycle/6-0-overview.md) |
| 5 | 團隊賦能與營運生產力 | 45 分鐘 | [領域 7](07-developer-productivity/7-0-overview.md) |
| | **總計** | **733 分鐘（約 12 小時 13 分）** | |

## 官方整體學習目標

完成路徑後，應能：

1. 把模糊業務問題轉成有範圍的 Claude 解決方案，選擇參考資料架構、
   模型、上下文策略與進入點，同時控制準確度與成本。
2. 將 POC 帶到正式環境，把成本、延遲、可靠性對應到預算，並指定
   企業可接受的整合模式。
3. 設計完整安全防護體系，正確放置輸入篩檢、輸出篩檢與
   工具呼叫授權，使系統在故障時採安全關閉。
4. 把評估建成驗收準則，作為模型或架構變更的控制關卡。
5. 依信心、可逆性、錯誤成本把決策交給正確審查者，並將每項
   合規義務對應到具名的控制、負責人與證據產物。
6. 與非技術利害關係人做結構化能力探索，提出可行動的取捨，
   並完成不依賴架構師本人也能持續的交接。
7. 讓團隊採用並營運正式運行的 Claude 系統，包括共用設定、推行、
   開發者工作流程與營運問題處理。

## 官方建議先修

[BASIC](../BASIC/README.md) 已依官網列出並翻譯：
Claude 101、Claude Code in Action、AI Fluency、Building with the Claude API、
MCP 入門、AI 的能力與限制。

## 官方來源

- [CCAR-P Professional Prep Course](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional)
- [CCAR-P Exam Guide v1.0（PDF）](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542810%2FClaude+Certified+Architect+%E2%80%93+Professional+Exam+Guide.pdf)

[返回總學習路徑](../README.md)
