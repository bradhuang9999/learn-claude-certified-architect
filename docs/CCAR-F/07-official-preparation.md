# CCAR-F Exam Guide：官方準備範圍與樣題判斷原則

> 本頁翻譯／節譯 CCAR-F Exam Guide v1.0 的準備建議、sample questions 與
> technology appendix。依本階段範圍，不實作 Lab，也不另創題庫或模擬考。

## Section 7：How to Prepare

官方建議：

- 用 Claude Agent SDK 建立完整 agent：tool calling、error handling、session
  management、subagent spawning 與 context passing。
- 為真實專案設定 Claude Code：`CLAUDE.md` hierarchy、`.claude/rules/`
  path-specific rules、帶 `context: fork`／`allowed-tools` 的 Skills，以及至少一個
  MCP server。
- 設計、測試 MCP tools：區分相似工具的 descriptions，實作含 error category
  與 retryable flag 的 structured errors，並用 ambiguous requests 測 selection。
- 建立 structured extraction pipeline：`tool_use` + JSON Schema、
  validation-retry、optional／nullable fields、Message Batches API。
- 練習 few-shot、降低 false positive 的 explicit criteria，以及大型 code review
  的 multi-pass architecture。
- 練習從冗長 tool outputs 抽取 facts、長 session scratchpad 與 subagent
  delegation。
- 理解何時 escalation／human-in-the-loop，並以 confidence-based routing
  設計 human review。

## 官方 Exercises 的能力範圍

Exam Guide 的四個 exercises 對應下列整合能力：

1. Multi-tool agent：agentic loop、tool contract、structured error、
   programmatic enforcement 與 escalation。
2. Claude Code team workflow：`CLAUDE.md`、path rules、Skills、MCP scopes，
   以及 plan mode 和 direct execution 的選擇。
3. Structured extraction：JSON Schema、nullable fields、validation-retry、
   Message Batches 與 field-level confidence。
4. Multi-agent research：parallel delegation、explicit context passing、
   provenance、partial failure 與來源衝突處理。

這些能力已分別解釋在 Domains 1 至 5 的正文。本輪不提供 exercise 操作步驟；
未來 Lab 可直接採上述四個官方情境設計，不改動教材正文。

## 12 題官方 sample questions 的判斷原則

下表不是自編模擬考，也不重印完整題目；它只整理官方樣題所驗證的架構原則。

| 題 | 情境 | 官方正解所測原則 |
|---:|---|---|
| 1 | 客服 agent 跳過身分驗證 | 用 programmatic prerequisite 強制關鍵工具順序。 |
| 2 | 相似 lookup tools 選錯 | 第一優先改善 tool descriptions、inputs 與 boundaries。 |
| 3 | 簡單案升級、複雜案誤處理 | 明確 escalation criteria + few-shot，而非自報 confidence。 |
| 4 | 團隊共用 `/review` command | 放入 repo 的 `.claude/commands/`。 |
| 5 | Monolith 拆 microservices | 先用 plan mode 探索 dependency 與設計。 |
| 6 | 不同路徑 coding conventions | `.claude/rules/` + YAML path globs。 |
| 7 | Research report 漏掉多個產業 | 根因是 coordinator decomposition 過窄。 |
| 8 | Search subagent timeout | 回 structured error context，讓 coordinator 決定恢復。 |
| 9 | Synthesis 常做簡單 fact check | 只給 scoped `verify_fact`，複雜查證仍走 coordinator。 |
| 10 | CI 中 Claude 等互動輸入 | 使用 `claude -p`／`--print` non-interactive mode。 |
| 11 | Pre-merge 與 overnight 都想 batch | 只把非同步 overnight job 改用 Message Batches。 |
| 12 | 14 files 單次 review 注意力不均 | 逐檔 local pass，再做 cross-file integration pass。 |

## Section 17：可能出現的 technologies／concepts

- Claude Agent SDK：agent definitions、loops、`stop_reason`、hooks、
  `PostToolUse`、Task spawning、`allowedTools`。
- MCP：servers、tools、resources、`isError`、tool descriptions、tool
  distribution、`.mcp.json`、environment expansion。
- Claude Code：`CLAUDE.md` hierarchy、`.claude/rules/`、commands、Skills
  frontmatter、plan/direct、`/memory`、`/compact`、`--resume`、
  `fork_session`、Explore subagent。
- Claude Code CLI：`-p`／`--print`、`--output-format json`、`--json-schema`。
- Claude API：tool schemas、`tool_choice`、`stop_reason`、`max_tokens`、
  system prompts。
- Message Batches：50% cost saving、最長 24 小時、`custom_id`、polling、
  不支援 multi-turn tool calling。
- JSON Schema、Pydantic、few-shot、prompt chaining。
- Context budgets、progressive summary、lost-in-the-middle、scratchpads。
- Session resume／fork／isolation。
- Field confidence calibration 與 stratified sampling。

[上一章](06-platform-courses.md)｜[返回 CCAR-F 索引](README.md)
