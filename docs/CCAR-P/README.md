# CCAR-P：中文完整課程

> Exam Guide：Version 1.0，2026 年 7 月生效  
> Exam code：CCAR-P  
> 查核日期：2026-07-29

本目錄採用 Anthropic Partner Academy Professional Prep Course 的五門官方
順序，並以 Exam Guide 的 37 項 objectives 作為內容邊界。每門課先翻譯公開的
course description 與 learning objectives，再依 Anthropic 公開技術文件補成
可完整學習的中文正文。

## 重要範圍說明

- Exam Guide 是官方稱為 **authoritative reference** 的考試範圍。
- Prep Course 是免費的官方備考路徑，但官方不保證任何單一課程可以確保通過。
- 公開頁面可取得五門課的介紹、learning objectives 與時數；實際 lessons 內文
  需登入 Partner Academy。因此本文不是逐頁 lesson 翻譯，而是考綱對齊、
  官方公開文件可追溯的中文完整課程。

## 官方五門課

| 順序 | 官方課程 | 時數 | 中文翻譯 |
|---|---|---:|---|
| 1 | Claude Platform & Solution Design | 238 分鐘 | [平台與解決方案設計](01-platform-solution-design.md) |
| 2 | Enterprise Integration & Production | 158 分鐘 | [企業整合與生產環境](02-enterprise-integration-production.md) |
| 3 | Responsible AI, Safety & Risk for Architects | 114 分鐘 | [負責任 AI、安全與風險](03-responsible-ai-safety-risk.md) |
| 4 | Stakeholder Engagement, Lifecycle & GTM | 178 分鐘 | [利害關係人、生命週期與 GTM](04-stakeholder-lifecycle-gtm.md) |
| 5 | Team Enablement & Operational Productivity | 45 分鐘 | [團隊賦能與營運生產力](05-team-enablement.md) |
| | **總計** | **733 分鐘（約 12 小時 13 分）** | |

## 官方整體 learning objectives

完成路徑後，應能：

1. 把模糊業務問題轉成有範圍的 Claude solution，選擇 reference architecture、
   model、context strategy 與 entry point，同時控制準確度與成本。
2. 將 POC 帶到 production，把 cost、latency、reliability 對應到 budget，並指定
   企業可接受的 integration patterns。
3. 設計完整 safety stack，正確放置 input screening、output screening 與
   tool-call authorization，使系統 fail closed。
4. 把 evals 建成 acceptance criteria，作為 model 或 architecture 變更的 gate。
5. 依 confidence、reversibility、錯誤成本把決策交給正確 reviewer，並將每項
   compliance obligation 對應到 named control、owner 與 evidence artifact。
6. 與非技術 stakeholder 做 structured discovery，提出可行動的 trade-offs，
   並完成不依賴架構師本人也能持續的 handoff。
7. 讓團隊採用並營運 live Claude system，包括 shared configuration、rollout、
   developer workflow 與 operational issue resolution。

## Exam Guide 七領域

| Domain | 權重 | 主要對應官方課程 |
|---|---:|---|
| Solution Design & Architecture | 17% | Course 1 |
| Models, Prompting & Context Engineering | 13% | Course 1 |
| Integration | 19% | Course 1、2 |
| Evaluation, Testing & Optimization | 16% | Course 1、2 |
| Governance, Safety & Risk Management | 14% | Course 3 |
| Stakeholder Communication & Lifecycle Management | 14% | Course 4 |
| Developer Productivity & Operational Enablement | 7% | Course 5 |

Exam Guide 的官方準備方法與三題 sample questions 判斷原則整理於
[Exam Guide 補充](06-exam-guide-preparation.md)。本輪不另建 Lab、題庫或模擬考。

## 官方建議先修

[BASIC](../BASIC/README.md) 已依官網列出並翻譯：
Claude 101、Claude Code in Action、AI Fluency、Building with the Claude API、
Introduction to MCP、AI Capabilities and Limitations。

## 官方來源

- [CCAR-P Professional Prep Course](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional)
- [CCAR-P Exam Guide v1.0（PDF）](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542810%2FClaude+Certified+Architect+%E2%80%93+Professional+Exam+Guide.pdf)

[返回總學習路徑](../README.md)
