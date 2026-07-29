# CCAR-P Exam Guide：官方準備與樣題判斷原則

> 本頁翻譯／節譯 CCAR-P Exam Guide v1.0 Sections 7、8。題目採題意摘要，
> 正解與 rationale 保留官方判斷。本頁不是自編題庫或模擬考。

## Section 7：How to Prepare

官方沒有指定唯一必修課，也不保證任何資源必然帶來合格。官方建議：

1. 研讀 Section 6 blueprint，逐項對 objectives 自我評估。
2. 閱讀 Claude API、models、prompt engineering、MCP、Skills 官方文件。
3. 建構並營運至少一個 end-to-end Claude solution，包含 RAG、evaluation、
   observability。
4. 練習 architecture decisions：model selection、integration protocols、
   security trade-offs。
5. 完成官方 sample questions，熟悉題型與認知層級。

## 官方樣題原則 1：Least Privilege

**題意**：Customer-support agent 具備讀 ticket、擬回覆、退款、刪除帳號能力；
support staff 實際只需要前兩者。如何最有效降低風險？

**官方正解**：直接從 agent configuration 移除 refund 與 delete tools。

**Rationale**：Least privilege 是消除不需要的 capability 與 attack surface。
Logging 和 confirmation 只是偵測或補償性控制；換大模型與 authorization scope
無關。

## 官方樣題原則 2：Prompt Caching

**題意**：每次請求都傳相同 8,000-token system prompt／policy，只有短 user
message 改變；需要同時降低 cost 與 latency。

**官方正解**：把 static system prompt／policy 放在 dynamic content 前面並啟用
prompt caching。

**Rationale**：重複前綴可被重用，可降低 time-to-first-token 與 per-request
cost；截斷會遺失 policy、盲目換小模型可能犧牲品質、移入 few-shot 不會自然產生
可重用 prefix。

## 官方樣題原則 3：RAG 診斷

**題意**：文件更新後，RAG 突然產生有信心但錯誤的答案；latency 與 model version
未變。

**官方正解**：先檢查 retrieval／indexing 是否回傳 irrelevant 或 stale chunks。

**Rationale**：問題緊接 document refresh 發生，最合理根因是 re-index、
embeddings 或 retrieval context；其他選項無法解釋與 refresh 的時間關係。

## Exam details

- 63 題 multiple-choice／multiple-response
- 120 分鐘
- Passing scaled score：720（100–1,000）
- 官方建議 3+ 年 systems architecture／platform engineering，及 6+ 個月
  Claude 或相近 LLM production 經驗；不是強制報考條件

[上一課](05-team-enablement.md)｜[返回 CCAR-P 索引](README.md)
