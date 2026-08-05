# Claude Architect 中文認證課程出版順序

這是 EPUB 與線上閱讀網站共用的 canonical reading order。現階段只列教材本文；
Lab、題庫與模擬考將來以附錄形式加入。

## 第一冊：基礎先修

1. [基礎先修導覽](BASIC/README.md)
2. [AI 素養：框架與基礎](BASIC/01-ai-fluency.md)
3. [Claude 101](BASIC/02-claude-101.md)
4. [AI 的能力與限制](BASIC/03-ai-capabilities-limitations.md)
5. [使用 Claude API 建構應用](BASIC/04-building-with-claude-api.md)
6. [Claude Code 實務入門](BASIC/05-claude-code-in-action.md)
7. [Model Context Protocol 入門](BASIC/06-introduction-to-mcp.md)

## 第二冊：CCAR-F Foundations

1. [CCAR-F 導覽](CCAR-F/README.md)

### 領域 1：代理式架構與編排（27%）

2. [領域 1 概覽](CCAR-F/01-agentic-architecture/1-0-overview.md)
3. [代理基礎：迴圈、工具與架構選型](CCAR-F/01-agentic-architecture/1-1-agent-fundamentals.md)
4. [任務拆解](CCAR-F/01-agentic-architecture/1-2-task-decomposition.md)
5. [多代理編排](CCAR-F/01-agentic-architecture/1-3-orchestration.md)
6. [可靠性與升級](CCAR-F/01-agentic-architecture/1-4-reliability-escalation.md)

### 領域 2：工具設計與 MCP 整合（18%）

7. [領域 2 概覽](CCAR-F/02-tools-mcp/2-0-overview.md)
8. [工具設計與選擇](CCAR-F/02-tools-mcp/2-1-tool-design.md)
9. [MCP 基礎](CCAR-F/02-tools-mcp/2-2-mcp-fundamentals.md)
10. [MCP 傳輸與正式環境](CCAR-F/02-tools-mcp/2-3-mcp-transport-production.md)

### 領域 3：Claude Code 設定與工作流程（20%）

11. [領域 3 概覽](CCAR-F/03-claude-code/3-0-overview.md)
12. [Claude Code 基礎](CCAR-F/03-claude-code/3-1-claude-code-basics.md)
13. [CLAUDE.md 階層與設定](CCAR-F/03-claude-code/3-2-claude-md-hierarchy.md)
14. [命令、技能與子代理](CCAR-F/03-claude-code/3-3-commands-skills-subagents.md)
15. [Hooks、SDK 與 CI/CD](CCAR-F/03-claude-code/3-4-hooks-sdk-cicd.md)

### 領域 4：提示工程與結構化輸出（20%）

16. [領域 4 概覽](CCAR-F/04-prompt-structured-output/4-0-overview.md)
17. [提示基礎](CCAR-F/04-prompt-structured-output/4-1-prompt-fundamentals.md)
18. [範例、推理與輸出引導](CCAR-F/04-prompt-structured-output/4-2-examples-reasoning-sampling.md)
19. [結構化輸出與評估](CCAR-F/04-prompt-structured-output/4-3-structured-output-eval.md)

### 領域 5：上下文管理與可靠性（15%）

20. [領域 5 概覽](CCAR-F/05-context-reliability/5-0-overview.md)
21. [上下文視窗管理](CCAR-F/05-context-reliability/5-1-context-window.md)
22. [錯誤升級與傳播](CCAR-F/05-context-reliability/5-2-error-propagation.md)
23. [Scratchpad 與委派](CCAR-F/05-context-reliability/5-3-scratchpad-delegation.md)
24. [信心與引用](CCAR-F/05-context-reliability/5-4-confidence-citation.md)

### 平台與官方備考

25. [Google Cloud 與 Amazon Bedrock](CCAR-F/06-platform-courses.md)
26. [官方備考範圍與情境](CCAR-F/07-official-preparation.md)

## 第三冊：CCAR-P Professional

1. [CCAR-P 導覽](CCAR-P/README.md)

### 領域 1：解決方案設計與架構（17%）

2. [領域 1 概覽](CCAR-P/01-solution-design/1-0-overview.md)
3. [從業務問題到可衡量目標](CCAR-P/01-solution-design/1-1-problem-to-solution.md)
4. [端到端架構解剖與增強型 LLM](CCAR-P/01-solution-design/1-2-architecture-anatomy.md)
5. [工作流程模式與代理抉擇](CCAR-P/01-solution-design/1-3-workflow-or-agent.md)
6. [多代理編排與問題拆解](CCAR-P/01-solution-design/1-4-multi-agent-decomposition.md)

### 領域 2：模型、提示與上下文工程（13%）

7. [領域 2 概覽](CCAR-P/02-model-prompt-context/2-0-overview.md)
8. [模型選型、路由與大規模成本](CCAR-P/02-model-prompt-context/2-1-model-selection-routing.md)
9. [系統提示、防護與注入防禦](CCAR-P/02-model-prompt-context/2-2-system-prompt-guardrails.md)
10. [提示技術與迭代精進](CCAR-P/02-model-prompt-context/2-3-prompting-techniques.md)
11. [上下文預算、快取與提示重用](CCAR-P/02-model-prompt-context/2-4-context-budget-reuse.md)

### 領域 3：整合（19%）

12. [領域 3 概覽](CCAR-P/03-integration/3-0-overview.md)
13. [工具面、最小權限與整合邊界](CCAR-P/03-integration/3-1-tool-surface-least-privilege.md)
14. [RAG 分塊、檢索與索引設計](CCAR-P/03-integration/3-2-rag-chunking-retrieval.md)
15. [整合路徑、MCP 與 A2A](CCAR-P/03-integration/3-3-integration-path-mcp-a2a.md)
16. [追蹤與可觀測性](CCAR-P/03-integration/3-4-tracing-observability.md)

### 領域 4：評估、測試與最佳化（16%）

17. [領域 4 概覽](CCAR-P/04-evaluation-optimization/4-0-overview.md)
18. [成功指標與評估維度](CCAR-P/04-evaluation-optimization/4-1-success-metrics.md)
19. [評估資料集與評分方法](CCAR-P/04-evaluation-optimization/4-2-eval-dataset-grading.md)
20. [A/B 測試與故障診斷](CCAR-P/04-evaluation-optimization/4-3-ab-testing-diagnosis.md)
21. [延遲、成本與正式環境監控](CCAR-P/04-evaluation-optimization/4-4-latency-cost-monitoring.md)

### 領域 5：治理、安全與風險管理（14%）

22. [領域 5 概覽](CCAR-P/05-governance-safety-risk/5-0-overview.md)
23. [分層防護、注入防禦與輸出篩檢](CCAR-P/05-governance-safety-risk/5-1-layered-guardrails-screening.md)
24. [故障模式、模型限制與人在迴圈](CCAR-P/05-governance-safety-risk/5-2-failure-modes-human-loop.md)
25. [合規邊界、偏誤與透明度](CCAR-P/05-governance-safety-risk/5-3-compliance-bias-transparency.md)

### 領域 6：利害關係人溝通與生命週期管理（14%）

26. [領域 6 概覽](CCAR-P/06-stakeholder-lifecycle/6-0-overview.md)
27. [結構化探索與需求引出](CCAR-P/06-stakeholder-lifecycle/6-1-discovery-requirements.md)
28. [架構取捨溝通與服務等級](CCAR-P/06-stakeholder-lifecycle/6-2-tradeoffs-slo-release-gates.md)
29. [決策紀錄、交接與生命週期](CCAR-P/06-stakeholder-lifecycle/6-3-adr-handoff-lifecycle.md)

### 領域 7：開發人員生產力與營運賦能（7%）

30. [領域 7 概覽](CCAR-P/07-developer-productivity/7-0-overview.md)
31. [團隊推行、共用設定與權限政策](CCAR-P/07-developer-productivity/7-1-team-rollout-shared-config.md)
32. [開發者工作流程、除錯與營運分流](CCAR-P/07-developer-productivity/7-2-dev-workflow-triage.md)

### 官方備考

33. [官方備考範圍、樣題原則與練習方法](CCAR-P/08-exam-guide-preparation.md)

## 附錄

1. [官方來源覆蓋表](COVERAGE.md)
2. [中文／英文術語表](GLOSSARY.md)
3. [官方來源與版本查核紀錄](SOURCES.md)
