# 領域 2：工具設計與 MCP 整合

> 官方領域名稱：Tool Design & MCP Integration。  
> CCAR-F Domain 2，考試權重 18%。  
> 對應 Exam Guide objectives 2.1–2.5。  
> 官方文件查核日期：2026-07-29。

工具是模型與真實世界之間的介面。模型看不到工具實作，只能根據名稱、description、
input schema 和先前 observation 判斷是否使用。因此，工具設計不是普通 API 包裝工作，
而是 agent-computer interface 設計。良好的工具讓正確行動容易選擇、錯誤行動難以發生，
並讓失敗具有足夠資訊可供恢復。

## 學習成果

完成本章後，你應能：

- 設計用途、邊界和輸入清楚的 tool contract；
- 正確回傳 tool result、empty result 與 structured error；
- 使用 least privilege、`tool_choice` 與延遲載入降低選擇複雜度；
- 為 Claude Code 選擇 MCP local、project 或 user scope；
- 區分 MCP tools、resources 與 prompts；
- 在大型 codebase 中正確使用 Grep、Glob、Read、Edit 與 Agent。

## 2.1 設計描述清楚、邊界明確的工具介面

### 模型實際看到什麼

對 user-defined client tool，模型看到的主要內容是：

- 唯一且具語意的名稱；
- 說明用途與邊界的 description；
- 定義欄位、型別、required 與限制的 JSON Schema；
- 可選的 input examples；
- 對話中先前的 tool results。

模型不會閱讀背後的 Python、TypeScript 或服務實作。若 description 沒說明「何時不要
使用」，開發者心中再清楚的邊界也不會自動傳給模型。

### 一份良好 description 的組成

有效的工具說明應回答六個問題：

1. 這個工具完成什麼工作？
2. 什麼使用者意圖應選擇它？
3. 它需要哪些輸入，格式和單位是什麼？
4. 成功輸出代表什麼？
5. 有哪些限制、前置條件與 side effects？
6. 它和名稱相近的其他工具有何差別？

例如 `lookup_customer` 與 `search_customers` 容易混淆。前者可明定「以唯一 customer ID
取得單筆完整資料；已有 ID 時使用」。後者則明定「以姓名、email 或電話尋找候選客戶；
不知道唯一 ID 時使用，可能回傳多筆」。這個差異比在 system prompt 寫一長串關鍵字
routing 規則更可靠。

### Schema 也是行為設計

欄位名稱應接近自然任務語意，避免 `data`、`value` 等模糊名稱。能用 enum、數值範圍和
格式限制表達的規則應寫入 schema。若操作具有 side effect，可把 `reason`、
`idempotency_key` 或 `confirmed_by_user` 設為明確欄位，讓 runtime 能驗證。

Strict tool use 可保證工具名稱與輸入符合 schema，但不能保證使用者真的有權操作，也不能
保證 business semantics 正確。授權、資源存在性與交易規則仍由執行層檢查。

### 工具粒度

過度通用的 `execute_action(action, payload)` 讓模型承擔太多隱含選擇，也難以針對不同
行動設權限。過細則增加 tool list、schema tokens 與 selection confusion。理想工具通常
對應一個清楚的 business capability，並有可驗證的輸入與輸出。

如果兩個工具總被錯選，修正順序應是：

1. 檢查名稱與 description 是否重疊；
2. 改善欄位與 input examples；
3. 縮小或重整工具責任；
4. 用測試觀察模型選擇；
5. 最後才增加額外 router 或強制選擇。

### 常見失敗模式

- Description 只有一句「查詢資料」，沒有說明資料來源和適用情境。
- 多個工具使用相同動詞與幾乎相同 schema。
- 把 secrets、內部實作或模型不需知道的細節塞入說明。
- 工具具刪除或付款 side effect，卻沒有 prerequisite 和 confirmation contract。
- 只測 happy path，不測模糊請求、多意圖與相似工具競爭。

## 2.2 為 MCP tools 實作 structured errors

### 三種結果必須分開

工具執行後至少可能出現三種狀態：

1. **成功且有資料**：正常回傳結果。
2. **成功但沒有符合項目**：操作本身成功，結果集合為空。
3. **執行失敗**：以 `is_error` 或 MCP 的 `isError: true` 明確標示。

如果把「查無資料」回成 error，agent 可能進行無意義重試。若把 timeout 回成空集合，
coordinator 會誤以為已完整搜尋，形成 silent coverage gap。

### Error taxonomy

建議 error payload 至少包含：

```json
{
  "errorCategory": "transient",
  "code": "UPSTREAM_TIMEOUT",
  "isRetryable": true,
  "message": "CRM did not respond within 10 seconds",
  "attempt": 1
}
```

常見分類如下：

| 類別 | 例子 | 一般恢復策略 |
|---|---|---|
| Transient | timeout、短暫網路錯誤、rate limit | 依 retry budget 做 backoff 後重試。 |
| Validation | 欄位缺漏、格式錯誤、值超出範圍 | 修正輸入後再呼叫。 |
| Permission | token 無效、角色權限不足 | 不盲目重試；改設定或升級。 |
| Business rule | 超過退款上限、案件已關閉 | 向使用者解釋或走例外流程。 |
| Permanent dependency | API 已移除、資源不存在 | 使用 fallback、重新規劃或終止。 |

表格的核心意思是：只有在「再次嘗試有機會改變結果」時才重試。Error category 不是為了
好看，而是讓 agent 或 coordinator 能採取不同恢復策略。

### 錯誤內容的設計原則

錯誤應提供足夠的修正資訊，但不能洩漏 stack trace、secret 或內部個資。Validation error
應指出哪個欄位和預期格式；permission error 應指出需要哪種授權流程，但不回傳 credential。

Subagent 遇到錯誤時，可先處理局部 transient failure；超過 budget 後應向 coordinator
回報 failure type、嘗試過的動作、partial results、缺口和可行替代方案。不能只說
「任務失敗」，也不能假裝空集合是完整結果。

### Protocol error 與 tool execution error

MCP protocol-level error 表示 request 本身無法依協定處理，例如 method 或 message 格式
錯誤。Tool execution error 則表示工具被正確呼叫，但執行工作失敗，應在 tool result
使用 `isError: true`。兩者會由不同層處理，架構上不可混淆。

## 2.3 合理分配工具並設定 tool choice

### Least privilege 同時改善安全和準確度

Agent 只應取得完成角色所需的 capabilities。移除退款、刪除帳號等不需要的工具，比要求
模型「不要使用」更能降低 attack surface。工具越少且邊界越清楚，模型也越容易正確選擇。

對多代理系統，可為 researcher 提供搜尋和讀取，為 writer 提供 artifact write，為
reviewer 提供讀取和 validation；不要讓每個角色繼承全部工具。

### `tool_choice` 的決策

常見選擇包含：

- `auto`：Claude 可決定是否使用工具及選哪一個。
- `any`：Claude 必須使用所提供工具中的一個。
- 指定 tool：本輪必須呼叫指定工具。

`auto` 適合一般 agent loop。`any` 適合輸出必須通過某個結構化工具，而不能直接回 prose
的情境。指定 tool 可用於強制必要第一步，例如先執行身份查驗；但若整個多步驟流程都
持續強制同一工具，會妨礙模型根據 observation 選擇下一步。

更強的 business prerequisite 仍應由程式 gate 實作。`tool_choice` 控制模型本輪輸出形式，
不是授權機制。

### 大型工具集與 progressive discovery

大量工具定義會消耗 context，也增加選擇錯誤。可採取：

- 依角色只提供相關工具；
- 透過 tool search 或 `defer_loading` 按需載入；
- 將工具分在具清楚語意的 MCP servers；
- 用 resource catalog 先暴露可用資料，再精準選工具；
- 對常用定義使用 prompt caching。

延遲載入能降低初始 context，但也增加 discovery 步驟。工具數量少且固定時，直接提供
反而更簡單；只有工具目錄很大或頻繁變動時才需要 progressive discovery。

## 2.4 將 MCP servers 整合進 Claude Code 與 agent workflows

### MCP 的三種主要 primitive

Model Context Protocol（MCP）讓 host application 以一致方式連接外部能力：

- **Tools**：模型可要求執行的動作，可能讀取資料或產生 side effect。
- **Resources**：由應用程式讀取的 context，例如 schema、文件或 catalog。
- **Prompts**：server 提供的可重用 prompt templates。

不要把所有資訊都設計成 tool。若資料適合瀏覽、具有 URI 或可由使用者選擇，resource
通常更自然。需要參數化查詢或動作時才使用 tool。

### Transport 選擇

本機程式與需要直接存取開發環境的 server 常使用 stdio。遠端服務應優先使用目前官方
建議的 HTTP transport；舊 SSE transport 已被標示為 deprecated，除非既有 server 尚未
遷移，不應作為新設計首選。

### Claude Code 的三種 scope

| Scope | 載入範圍 | 是否與團隊共享 | 適用情境 |
|---|---|---|---|
| Local | 目前專案、目前使用者 | 否 | 實驗、私人 credential 或個人 server。 |
| Project | 目前專案 | 是，透過 `.mcp.json` | 團隊共同依賴的工具。 |
| User | 使用者的所有專案 | 否 | 跨專案個人工具。 |

Local MCP 設定儲存在使用者設定中但綁定目前 project；project scope 才是提交
`.mcp.json` 的團隊設定。這兩者名稱容易混淆，是常見考點。

Project configuration 可使用 `${VAR}` 或 `${VAR:-default}` 展開環境變數。檔案可提交
server URL 和變數名稱，但不能提交 API key。若必要變數沒有值也沒有 default，Claude Code
會無法解析設定，這比默默使用空 credential 更安全。

### 信任與治理

安裝 MCP server 等同授予一組外部程式能力。採用前應確認來源、版本、權限、資料流向、
authentication 和 logging。Project-scoped server 首次使用需要核准；企業還可透過
managed configuration 控制。

若可信既有 server 已符合標準需求，優先重用；只有企業特有 workflow、資料模型或安全
要求無法滿足時才自建。自建 server 也要版本化 tool contracts 並測試相容性。

### Output 與 context

大型 MCP output 會佔用 context。工具應支援 filter、pagination、limit 或 summary，
不要把整個資料庫結果一次送入模型。Claude Code 會對大型輸出警告並有 token 上限，但
架構師仍應從工具契約根本控制資料量。

## 2.5 有效選擇 Claude Code built-in tools

### 搜尋與讀取

`Glob` 依檔名或路徑 pattern 找檔案，例如尋找所有 `*.test.ts`。`Grep` 搜尋檔案內容，
例如找到函式定義、環境變數或錯誤訊息。兩者通常先縮小範圍，再用 `Read` 讀取相關檔案。

大型 repository 的合理探索順序是：

1. 以 Glob 了解檔案結構或鎖定類型；
2. 以 Grep 找 entry point、symbol 和 reference；
3. 以 Read 追蹤 imports、data flow 與相鄰實作；
4. 保存 repository map 和假設；
5. 只在證據指出需要時擴大範圍。

無差別讀取所有檔案會浪費 context，並使真正相關的資訊被稀釋。

### 修改工具

`Edit` 適合用唯一文字錨點進行局部修改。若目標文字出現多次，應先重新讀取並提供更完整
context，不能猜測要改哪一處。`Write` 適合建立新檔或完整重寫；對既有大型檔案使用 Write
會增加意外覆蓋風險。

修改後必須讀取 diagnostics、執行測試或驗證實際狀態。工具回傳成功只代表編輯動作完成，
不代表系統需求已滿足。

### Agent 與 MCP tools

`Agent` 讓 Claude Code 把自足任務委派到獨立 context，適合高輸出探索或可平行工作。
MCP tool 則提供 built-in tools 以外的企業或外部能力。選擇原則是責任邊界，而不是偏好：
檔案內容搜尋用 Grep，不需要為此新增通用 shell 或 MCP 工具；存取工單平台則通常應使用
具明確 schema 的 MCP tool，而不是要求 Bash 自行拼接未受控 API request。

## 工具選型總表

| 需求 | 優先選擇 | 原因 |
|---|---|---|
| 以唯一 ID 取得業務資料 | 窄化 lookup tool | Contract 清楚，容易授權與驗證。 |
| 瀏覽文件或 schema catalog | MCP resource | 適合發現與讀取，不假裝是動作。 |
| 大量工具中按需發現 | Tool search／deferred loading | 減少初始 context。 |
| 團隊共用 MCP server | Project scope `.mcp.json` | 可版本控制且一致。 |
| 個人在單一專案實驗 | Local scope | 不污染團隊設定。 |
| 搜尋程式碼內容 | Grep | 不需要額外 shell 或 MCP abstraction。 |
| 高風險 side effect | 專用 tool + runtime authorization | Prompt 和 tool choice 都不是安全邊界。 |

文字結論是：選擇最窄、最容易理解和驗證的介面。模型需要足夠資訊作選擇，但不應取得
超出角色的能力或無限制輸出。

## 本章摘要

可靠的 tool system 由清楚 contract、最小權限、正確結果格式和可恢復錯誤共同構成。
Description 與 schema 決定模型如何理解工具；runtime 決定工具是否真的被允許執行。
MCP 統一 tools、resources 和 prompts 的發現與連接，但不免除對來源、credential、
scope、輸出大小和 side effects 的治理。遇到工具選錯時，先修正介面和責任邊界，再增加
額外 orchestration。

## 官方來源

- [CCAR-F Exam Guide](README.md#官方來源)
- [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)
- [Tool reference](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference)
- [MCP tools specification](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
- [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp)
- [Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)

[上一領域：Agentic Architecture](01-agentic-architecture.md)｜[返回 CCAR-F 索引](README.md)｜
[下一領域：Claude Code Configuration](03-claude-code.md)
