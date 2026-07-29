# Model Context Protocol 入門

> 本頁依 [官方課程](https://anthropic.skilljar.com/introduction-to-model-context-protocol)
> 公開的 16 lectures／1 小時／1 quiz 與 11 個逐課重點翻譯。先修是 Python、
> `async`／`await` 與 API 概念。

## 官方 learning objectives

- 理解 MCP architecture 與 client–server communication model。
- 用 Python SDK 建立暴露 tools 的 MCP server。
- 建立 MCP client 並連接 server。
- 用 resources 暴露資料、用 prompts 提供預先定義的 workflow。
- 使用 MCP Inspector 測試與除錯。
- 依 control pattern 選擇 tools、resources 或 prompts。
- 正確清理資源並處理 async communication。

## 1. MCP fundamentals & server development（8 lessons）

1. **Introducing MCP**：MCP 讓應用使用既有 server 所提供的 tools、resources、
   prompts，不必為每項整合手寫一套介面。
2. **MCP Clients**：client 與 server 交換 list/call/read/get 等協定訊息，
   再把能力提供給 host application。
3. **Project Setup**：教學專案同時建立 client 與 server；真實專案通常只實作
   其中一側。
4. **Defining Tools with MCP**：用 `@mcp.tool`、型別與欄位 description 定義
   model-controlled action；SDK 產生 schema。
5. **The Server Inspector**：用 Inspector 連線、列出 tools、手動填參數並檢查
   回應與錯誤。

## 2. MCP client implementation & advanced features（8 lessons）

6. **Implementing a Client**：用 client session 列出與呼叫 tools；使用 async
   context manager 管理連線與 cleanup。
7. **Defining Resources**：resource 是 app-controlled data，可使用固定 URI 或
   templated URI，並標記 MIME type。
8. **Accessing Resources**：client 依 URI 讀取 resource，再依 MIME type 解析
   JSON 或文字。
9. **Defining Prompts**：prompt 是 server 提供的已測試模板，可接受 runtime
   arguments 並回傳 messages。
10. **Prompts in the Client**：client 列出／取得 prompt；使用者在 UI、選單或
    slash command 主動觸發。
11. **MCP Review**：
    - Tools：**model-controlled**，服務模型所需的動作。
    - Resources：**application-controlled**，服務應用的資料存取。
    - Prompts：**user-controlled**，服務使用者主動選擇的 workflow。

## 官方實作專案

官方課程以文件管理系統貫穿 client/server：

- server 提供讀取與編輯文件的 tools；
- resources 暴露文件清單與指定文件內容；
- prompt 提供預先設計的文件格式化流程；
- client 管理 session，並把能力接入 Claude；
- Inspector 用於獨立測試 server。

[返回 BASIC 索引](README.md)｜[進入 CCAR-F](../CCAR-F/README.md)
