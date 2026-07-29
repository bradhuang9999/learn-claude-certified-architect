# CCAR-F：中文完整課程

> Exam Guide：Version 1.0，2026 年 7 月生效  
> Exam code：CCAR-F  
> 查核日期：2026-07-29

本目錄採兩層官方來源：

1. **Exam Guide**：官方稱為考試範圍的 authoritative reference；五個領域、
   30 個 task statements 依原編號翻譯在本目錄。
2. **Academy prep courses**：官方 CCAR-F 頁面列出的七門免費課程；不把第三方
   Udemy 課綱混入官方範圍。

## 考試概覽

- 60 題 multiple-choice／multiple-response
- 120 分鐘
- 六個情境中隨機選四個
- Passing scaled score：720／1000
- 官方建議約六個月相關實作經驗；沒有強制先修認證或課程

## Exam Guide 五大領域

| 領域 | 權重 | Task statements | 中文翻譯 |
|---|---:|---:|---|
| Agentic Architecture & Orchestration | 27% | 7 | [領域 1](01-agentic-architecture.md) |
| Tool Design & MCP Integration | 18% | 5 | [領域 2](02-tools-mcp.md) |
| Claude Code Configuration & Workflows | 20% | 6 | [領域 3](03-claude-code.md) |
| Prompt Engineering & Structured Output | 20% | 6 | [領域 4](04-prompt-structured-output.md) |
| Context Management & Reliability | 15% | 6 | [領域 5](05-context-reliability.md) |
| **合計** | **100%** | **30** | |

Exam Guide 另外提供實作準備、4 個 exercises、12 題 sample questions 與
technology appendix。本文只整理其能力範圍與官方樣題判斷原則，參見
[官方準備範圍](07-official-preparation.md)；Lab 與模擬考後續另建。

## 中文課程正文

1. [Agentic Architecture 與 Orchestration](01-agentic-architecture.md)
2. [Tool Design 與 MCP Integration](02-tools-mcp.md)
3. [Claude Code Configuration 與 Workflows](03-claude-code.md)
4. [Prompt Engineering 與 Structured Output](04-prompt-structured-output.md)
5. [Context Management 與 Reliability](05-context-reliability.md)
6. [Google Cloud 與 Amazon Bedrock](06-platform-courses.md)
7. [Exam Guide 官方準備範圍](07-official-preparation.md)

## 官方 CCAR-F prep courses

官網列出的順序如下。共通課程已在 BASIC 翻譯；雲端平台課程因內容高度重疊，
另以[平台課程對照](06-platform-courses.md)保留官方 objectives 與差異。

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

1. Customer Support Resolution Agent
2. Code Generation with Claude Code
3. Multi-Agent Research System
4. Developer Productivity with Claude
5. Claude Code for CI/CD
6. Structured Data Extraction

## 官方來源

- [CCAR-F Exam Guide v1.0（PDF）](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf)
- [CCAR-F Prep Courses](https://anthropic-partners.skilljar.com/page/claude-certified-architect-foundations-prep-courses)

[返回總學習路徑](../README.md)
