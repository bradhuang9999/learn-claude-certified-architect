# CCAR-F：中文完整課程

> 考試指南版本：1.0，2026 年 7 月生效
> 考試代碼：CCAR-F
> 查核日期：2026-07-29

本目錄採兩層官方來源：

1. **考試指南**：官方稱為考試範圍的權威參考資料；五個領域、
   30 個任務敘述依原編號翻譯在本目錄。
2. **學院備考課程**：官方 CCAR-F 頁面列出的七門免費課程；不把第三方
   Udemy 課綱混入官方範圍。

## 考試概覽

- 60 題單選／複選題
- 120 分鐘
- 六個情境中隨機選四個
- 換算及格分數：720／1000
- 官方建議約六個月相關實作經驗；沒有強制先修認證或課程

## 考試指南五大領域

| 領域 | 權重 | 任務敘述 | 中文翻譯 |
|---|---:|---:|---|
| 代理式架構與編排 | 27% | 7 | [領域 1](01-agentic-architecture/1-0-overview.md) |
| 工具設計與 MCP 整合 | 18% | 5 | [領域 2](02-tools-mcp/2-0-overview.md) |
| Claude Code 設定與工作流程 | 20% | 6 | [領域 3](03-claude-code/3-0-overview.md) |
| 提示工程與結構化輸出 | 20% | 6 | [領域 4](04-prompt-structured-output/4-0-overview.md) |
| 上下文管理與可靠性 | 15% | 6 | [領域 5](05-context-reliability/5-0-overview.md) |
| **合計** | **100%** | **30** | |

考試指南另外提供實作準備、4 個練習、12 題範例題目與
技術附錄。本文只整理其能力範圍與官方樣題判斷原則，參見
[官方準備範圍](07-official-preparation.md)；實作練習與模擬考後續另建。

## 中文課程正文

1. [代理式架構與編排](01-agentic-architecture/1-0-overview.md)
2. [工具設計與 MCP 整合](02-tools-mcp/2-0-overview.md)
3. [Claude Code 設定與工作流程](03-claude-code/3-0-overview.md)
4. [提示工程與結構化輸出](04-prompt-structured-output/4-0-overview.md)
5. [上下文管理與可靠性](05-context-reliability/5-0-overview.md)
6. [Google Cloud 與 Amazon Bedrock](06-platform-courses.md)
7. [考試指南官方準備範圍](07-official-preparation.md)

## 官方 CCAR-F 備考課程

官網列出的順序如下。共通課程已在 BASIC 翻譯；雲端平台課程因內容高度重疊，
另以[平台課程對照](06-platform-courses.md)保留官方目標與差異。

1. [AI Fluency: Framework & Foundations](../BASIC/01-ai-fluency.md)
2. [Building with the Claude API](../BASIC/04-building-with-claude-api.md)
3. [Claude on Google Cloud](06-platform-courses.md#google-cloud-上的-claude)
4. [Claude Code in Action](../BASIC/05-claude-code-in-action.md)
5. [Claude 101](../BASIC/02-claude-101.md)
6. [Claude with Amazon Bedrock](06-platform-courses.md#aws-上的-claude)
7. [Introduction to Model Context Protocol](../BASIC/06-introduction-to-mcp.md)

官方頁面把 Bedrock 與 Vertex 都列入清單，沒有明文說二選一；本教材完整保留兩者，
但實作時可先選你工作中使用的平台，再讀另一平台的差異。

## 六種官方考試情境

1. 客戶支援解決代理
2. 使用 Claude Code 生成程式碼
3. 多代理研究系統
4. 使用 Claude 提升開發人員生產力
5. 在 CI/CD 中使用 Claude Code
6. 結構化資料擷取

## 官方來源

- [CCAR-F Exam Guide v1.0（PDF）](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf)
- [CCAR-F Prep Courses](https://anthropic-partners.skilljar.com/page/claude-certified-architect-foundations-prep-courses)

[返回總學習路徑](../README.md)
