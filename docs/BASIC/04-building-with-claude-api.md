# 使用 Claude API 建構應用

> 本頁依 [官方課程](https://anthropic.skilljar.com/claude-with-the-anthropic-api)
> 公開的 84 lectures／8.1 小時／10 quizzes 課綱與逐課重點翻譯整理。
> 下列 75 個有內容的 lesson 標題沿用官網順序。

## 官方 learning objectives

完成課程後，應能：

- 呼叫 Claude API 並處理回應。
- 實作多輪對話、streaming 與 structured output。
- 用自動化測試 pipeline 系統性建構、評估 prompt。
- 建立自訂 tools 並整合外部服務。
- 建構包含 hybrid search 與 reranking 的 RAG。
- 以 MCP 連接不同資料來源。
- 理解常見 workflow 與 agent architecture。

先修要求是 Python、JSON 基礎與 Anthropic API key。

## 1. Getting started with Claude（16 lessons）

1. **Overview of Claude Models（Claude 模型概覽）**：依 intelligence、speed、
   cost 的取捨選擇 Opus、Sonnet 或 Haiku；同一應用可依任務混用模型。
2. **Accessing the API（存取 API）**：client 不應持有 API key；由 server
   使用 SDK 或 HTTP 呼叫，並處理 token usage 與 `stop_reason`。
3. **Making a Request（發出請求）**：使用 `model`、`max_tokens`、
   `messages`；從 content block 讀取文字。
4. **Multi-Turn Conversations（多輪對話）**：API 不保存對話；應用必須保存
   並在下一次請求傳回完整所需 history。
5. **System Prompts**：以 system prompt 定義角色、回應方式與持續適用的規則。
6. **Temperature**：低值偏一致，高值增加變化；依 extraction 或 creative task
   選擇，而非把它當成正確性保證。
7. **Response Streaming**：處理 message/content block 的 start、delta、stop
   events，改善 time-to-first-output，最後保存完整訊息。
8. **Controlling Model Output（控制輸出）**：官方課程介紹 assistant prefill
   與 stop sequences；使用前需確認目前模型與 API 是否仍支援。
9. **Structured Data（結構化資料）**：取得可解析輸出並移除多餘說明；生產系統
   還必須做 schema validation。

## 2. Prompt engineering & evaluation（16 lessons）

10. **Prompt Evaluation**：不要只手測一兩次；建立可重複的評估 pipeline。
11. **A Typical Eval Workflow**：初稿 → dataset → 執行 → grading → 彙總 →
    修改後重跑。
12. **Generating Test Datasets**：測試集可人工建立或由模型協助產生，但需涵蓋
    正常、邊界與對抗案例。
13. **Running the Eval**：將每個 test case 套入 prompt，保存輸入、輸出與分數。
14. **Model Based Grading**：讓模型依明確 rubric 評分並說明理由；注意 grader
    的不一致性。
15. **Code Based Grading**：用 JSON parser、AST、regex compiler 等確定性檢查
    驗證語法與格式。
16. **Prompt Engineering**：以 baseline 分數開始，每次只改動可解釋的部分，
    用相同 dataset 比較。
17. **Being Clear and Direct**：第一句使用明確動詞直接說明任務。
18. **Being Specific**：補足背景、受眾、限制、輸出格式與成功標準。
19. **Structure with XML Tags**：用一致標籤分隔 instructions、context、
    examples 與 input。
20. **Providing Examples**：few-shot examples 示範輸入輸出模式，涵蓋重要邊界。

## 3. Tool use with Claude（14 lessons）

21. **Introducing Tool Use**：Claude 選擇工具並產生參數；應用程式實際執行。
22. **Project Overview**：建立具 tool loop 的範例應用。
23. **Tool Functions**：工具函式負責外部操作、驗證、權限與錯誤處理。
24. **Tool Schemas**：工具名稱、description 與 JSON Schema 應具體且界線清楚。
25. **Handling Message Blocks**：回應可能同時包含 text 與 `tool_use` blocks，
    不能假設只有一個文字 block。
26. **Sending Tool Results**：以對應 `tool_use_id` 傳回 `tool_result`，並保留
    原始 assistant content。
27. **Multi-Turn Conversations with Tools**：工具呼叫與結果都屬於 conversation
    state，下一輪必須完整保留。
28. **Implementing Multiple Turns**：依結構化停止原因繼續 tool loop，直到完成
    或觸發應用安全界線。
29. **Using Multiple Tools**：可提供多個界線清楚的工具，由模型依任務選擇。
30. **The Batch Tool**：把可平行的小呼叫批次化，以降低往返延遲。
31. **Tools for Structured Data**：用 tool input schema 約束結構，再由程式驗證。
32. **The Text Edit Tool**：以精確 old/new string 修改，處理找不到或不唯一。
33. **The Web Search Tool**：搜尋結果仍需來源、時效與不可信內容的處理。

## 4. Retrieval augmented generation（10 lessons）

34. **Introducing RAG**：先檢索外部知識，再把相關內容放入模型 context。
35. **Text Chunking Strategies**：比較固定長度、語意／文件結構切分與 overlap；
    chunk 必須保留足夠上下文。
36. **Text Embeddings**：把文字映射為向量，以語意相似度檢索。
37. **The Full RAG Flow**：ingest → chunk → embed/index → query → retrieve →
    compose context → generate。
38. **Implementing the RAG Flow**：保存文件 ID、chunk ID 與 metadata，讓答案
    可回溯。
39. **BM25 Lexical Search**：字詞精確匹配適合專有名詞、代碼與罕見字串。
40. **A Multi-Index RAG Pipeline**：結合 semantic 與 lexical indexes。
41. **Reranking Results**：對初步候選重新排序，把有限 context 留給最相關內容。
42. **Contextual Retrieval**：替 chunk 補上文件脈絡後再建立索引，降低孤立片段
    的語意損失。

## 5. Claude 進階能力

43. **Extended Thinking**：適用複雜推理；需考量 token、latency 與相容限制。
44. **Image Support**：傳送支援的圖片內容，明確要求要觀察或抽取的項目。
45. **PDF Support**：處理 PDF 的文字與視覺內容，仍要驗證頁碼與抽取品質。
46. **Citations**：要求答案對應提供的來源區段，使使用者可查核。
47. **Prompt Caching**：快取重複的長前綴，降低重複處理成本與延遲。
48. **Rules of Prompt Caching**：穩定內容放前面、動態內容放後面；理解最小長度、
    TTL、cache breakpoint 與失效條件。
49. **Prompt Caching in Action**：比較 cache creation、cache read 與一般 input
    token usage。
50. **Code Execution and the Files API**：以檔案與受控 code execution 處理資料，
    並設計權限與輸出檢查。

## 6. Model Context Protocol（12 lessons）

51. **Introducing MCP**：MCP 將外部能力標準化為 server primitives。
52. **MCP Clients**：client 負責連線、列出能力、呼叫 server 與回傳結果。
53. **Project Setup**：建立同時含 client/server 的教學專案。
54. **Defining Tools with MCP**：用 SDK decorator、型別與欄位說明產生 tool schema。
55. **The Server Inspector**：以 MCP Inspector 列出、執行並除錯 tools。
56. **Implementing a Client**：管理 session 與 async resource cleanup。
57. **Defining Resources**：用固定或 templated URI 暴露唯讀資料。
58. **Accessing Resources**：依 URI 與 MIME type 讀取、解析內容。
59. **Defining Prompts**：server 暴露已測試的參數化 prompt templates。
60. **Prompts in the Client**：client 列出／取得 prompt，填入 arguments 後交給模型。

## 7. Claude Code & Computer Use（8 lessons）

61. **Anthropic Apps**：辨識 API 應用、Claude 產品與開發工具的不同進入點。
62. **Claude Code Setup**：安裝、驗證與設定 Claude Code。
63. **Claude Code in Action**：讓 Claude 讀檔、編輯、執行命令並驗證結果。
64. **Enhancements with MCP Servers**：以 MCP 把外部資料與服務接入 Claude Code。
65. **Parallelizing Claude Code**：把可獨立工作分開執行，避免檔案與狀態衝突。
66. **Automated Debugging**：讓 agent 讀錯誤、形成假設、修改並跑測試確認。
67. **Computer Use**：以受控環境與工具操作 UI；對敏感操作加入人類確認。
68. **How Computer Use Works**：模型觀察畫面、選擇動作、再觀察新狀態形成迴圈。

## 8. Agents and workflows（11 lessons）

69. **Agents and Workflows**：已知步驟使用 workflow；步驟需動態決定才使用 agent。
70. **Parallelization Workflows**：拆成獨立子任務平行處理，再聚合結果。
71. **Chaining Workflows**：把大型任務拆成順序明確、前後相依的小步驟。
72. **Routing Workflows**：先分類輸入，再送到專用 prompt／tools／流程。
73. **Agents and Tools**：提供少量可組合、界線清楚的工具，讓 agent 動態規劃。
74. **Environment Inspection**：行動前後讀取真實狀態，不假設工具已成功改變環境。
75. **Workflows vs Agents**：workflow 較易測試且可靠；agent 較彈性但成本與失敗面
    較高，應從最簡單可行架構開始。

## 官方完成標準

這門課的 learning objectives 不只是「看過名詞」。你應能完成 API call、tool loop、
eval pipeline、hybrid RAG、MCP client/server，以及 workflow／agent pattern 的實作。

[返回 BASIC 索引](README.md)｜[下一課：Claude Code 實戰](05-claude-code-in-action.md)
