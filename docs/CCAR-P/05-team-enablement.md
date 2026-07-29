# 課程 5：團隊賦能與營運生產力

> 對應 CCAR-P Exam Guide Domain 7：Developer Productivity & Operational
> Enablement（7%）  
> 官方課程標示時數：45 分鐘  
> 本章依官方公開 learning objectives、Claude Code 企業部署與管理文件整理。

設計出可用的 Claude 系統，只完成了一半工作。另一半是讓團隊能安全採用、穩定
交付，而且日後不必每遇到問題都找原架構師。本章的核心不是某一個 CLI 指令，
而是三種能力：

1. 把組織政策、專案慣例與個人偏好放在正確的設定層級。
2. 把 Claude 納入既有開發生命週期，保留工程審查與責任歸屬。
3. 用可觀測資料定位問題，並透過 runbook、訓練與 ownership 讓團隊自立。

## 學習目標

讀完本章後，你應能：

- 為團隊選擇 Claude Code 的身分驗證、供應來源與設定傳遞方式。
- 區分 managed、user、project 與 local configuration 的責任。
- 用 permissions、sandbox、hooks、MCP 與 Skills 建立共享且受控的工作環境。
- 規畫 pilot、canary、分批推廣與 rollback，而非一次全面上線。
- 將 AI 輔助工作嵌入 issue、branch、test、review 與 deployment 流程。
- 選擇 adoption、quality、cost、reliability 與安全指標。
- 從症狀逐層定位 configuration、context、tool、model、provider 或流程問題。
- 建立讓團隊能自行維護的文件、訓練、support 與 ownership 模型。

---

## 7.1 為團隊設定 Claude tools 與 environments

### 先決定 deployment boundary

團隊設定的第一步不是安裝 CLI，而是回答：

- 使用 Claude for Teams／Enterprise、Claude Console、Amazon Bedrock、
  Google Vertex AI，還是其他受支援供應方式？
- 使用者如何登入？身分是否可追溯到個人？
- 哪些 repository、檔案、網域與外部服務可以存取？
- 哪些動作需要互動核准，哪些可以預先允許，哪些永遠禁止？
- 共用規則由誰維護？變更如何審查與發布？
- usage、cost、security event 要送到哪個監控系統？

選擇供應方式時，不只比較模型價格。還要比較現有雲端治理、區域可用性、身分
整合、採購與帳務、功能差異、網路邊界及稽核需求。

### 設定層級與責任

Claude Code 的設定來源可分成四種概念層級：

| 層級 | 典型內容 | 是否適合版本控制 |
|---|---|---|
| Managed | 組織強制政策、禁止事項、供應與安全控制 | 由管理機制統一發布 |
| User | 個人工具偏好、跨專案習慣 | 通常不放專案 repo |
| Project | 團隊共用權限、hooks、plugins、專案規則 | 適合 |
| Local project | 個人對某專案的例外與本機設定 | 通常不提交 |

權限設定的優先順序是 managed、command-line、local project、shared project、
user。可是「高優先序」不等於可以抵銷所有限制：deny 規則不能被其他層級的
allow 規則放寬。架構師應把不可妥協的政策放在 managed 層，把可由 repository
共同演進的慣例放在 project 層。

一個好用的責任分工如下：

- 平台／安全團隊管理組織政策、身分、network、sandbox 基線與 telemetry。
- Repository owners 管理專案 `CLAUDE.md`、rules、project Skills、hooks 與
  project MCP。
- 開發者可以調整個人顯示、工作習慣與本機例外，但不能放寬組織限制。

### Managed settings 的用途

Managed settings 具有最高優先權，適合：

- 禁止讀取 secrets、`.env`、credential stores 或受管制目錄。
- 禁止危險 shell pattern，或停用繞過權限的模式。
- 限制可使用的 MCP servers、plugin marketplaces 與 hooks。
- 設定 sandbox 可讀寫路徑及可連線網域。
- 注入非機密的企業環境變數與 telemetry 設定。
- 在要求嚴格的環境採 fail-closed 啟動：無法取得最新政策時不讓 CLI 繼續。

Managed settings 可以由伺服器、作業系統政策或受管理檔案傳遞。考題通常不要求
背下每個作業系統路徑，而是要理解：

1. 強制政策不能只靠開發者自行複製設定。
2. 設定來源必須能抵抗一般使用者修改。
3. 發布後要驗證 effective configuration，而不是只驗證中央檔案存在。
4. 遠端設定取得失敗時，要依風險決定使用快取、降級或 fail closed。

### Permissions 與 sandbox 是不同控制

Permissions 控制 Claude 可以呼叫哪些工具、存取哪些資源，以及是否需要人類
核准。常見決策為：

- `allow`：已知安全、頻繁且範圍明確的操作。
- `ask`：有影響但仍屬正常工作，需要當次確認。
- `deny`：不應由此環境執行的操作。

Sandbox 則是作業系統層的檔案與網路限制，主要約束 shell command 及其 child
process。兩者應組合使用：

- permission deny 阻止 Claude 嘗試不允許的操作；
- sandbox 即使在決策層失誤時，仍能在執行層阻斷越界。

只設提示文字「不要讀 secrets」不是強制控制；只使用 sandbox 也不能取代 MCP、
WebFetch 或其他工具的權限管理。

### 共用 knowledge、Skills、plugins 與 MCP

團隊需要把重複知識從口頭傳承變成可版本化資產：

- `CLAUDE.md`：長期、廣泛適用的專案指示，例如 build、test、architecture
  constraints。
- `.claude/rules/`：只在特定路徑或檔案類型適用的規則。
- Skills：可被發現並按需載入的完整工作流程與領域知識。
- Plugins：需要跨專案散布的 Skills、commands、agents、hooks 或其他設定組合。
- MCP：連接外部系統的標準介面，例如 issue tracker、內部文件與 deployment
  service。

選擇原則是：

- 每次都需要的短規則放 `CLAUDE.md`。
- 只在特定檔案生效的規則放 path-specific rules。
- 較長、任務導向且不必每次載入的內容做成 Skill。
- 多個能力需要統一安裝與升級時，可封裝成 plugin。
- 需要讀取即時外部狀態或執行外部動作時，使用受控 MCP tool。

不要把所有知識都塞進單一 `CLAUDE.md`。這會浪費 context、產生衝突，也讓每個
任務都承擔不相關規則。

### MCP 與 Skill distribution 的治理

散布一個 MCP server 或 Skill 前，至少要確認：

- owner 與 repository。
- 支援版本與 upgrade policy。
- tool descriptions、input schema 與 error contract。
- authentication 與 secret storage。
- 最小權限和資料分類。
- 測試方式、rollback 方式與 deprecation 時程。
- 哪些 team／project 可以使用。

對可執行寫入、刪除、退款、部署等高影響動作的 tool，不應只依賴自然語言規則。
應使用 authorization、permission、schema validation、hook、approval gate 或
後端 policy enforcement。

### Spend controls

成本控制不等於替每個人設一個很低的硬上限。正確流程是：

1. 用小型 pilot 建立每 active developer、每工作類型的 baseline。
2. 分開觀察 interactive、automation、subagent 與高 context 工作。
3. 用適合任務的 model，避免所有工作一律用最高成本模型。
4. 改善 context：清除無關內容、使用 `/compact`、模組化 Skills、避免重複讀取。
5. 對穩定重複前綴使用 prompt caching。
6. 對突發 cost、token 或 session volume 設 alert。
7. 把節省時間、品質和 throughput 與成本一起看。

單看 token cost 會懲罰真正有價值的複雜任務；單看「產生多少行程式碼」又容易
鼓勵無效輸出。成本必須和 outcome 指標合併判讀。

### Rollout pattern

穩健的 rollout 通常分為：

1. **Readiness**：完成 threat model、資料政策、支援流程與成功指標。
2. **Pilot**：選擇少數代表性使用者和有限 repository，建立 baseline。
3. **Canary**：用真實工作驗證設定傳遞、權限、成本與 support load。
4. **Phased rollout**：依團隊、repository 風險或使用案例逐批擴大。
5. **Standardization**：把成功模式轉成共用 Skills、templates 與政策。
6. **Continuous improvement**：依 telemetry、incident 與使用者回饋迭代。

Pilot 不應只找最熱衷的 power users，否則結果不能代表一般團隊。應包含不同
經驗、作業系統、repository 大小與任務類型。

每一階段都要有：

- entry criteria；
- success／guardrail metrics；
- owner；
- rollback 或暫停條件；
- 問題收集與處理方式。

---

## 7.2 用 AI-assisted tooling 改善 developer workflow

### 把 Claude 放進既有 SDLC

Claude 可以支援：

- 讀取 unfamiliar codebase、建立 dependency map。
- 把 issue 轉成 implementation plan。
- 產生或修改程式碼。
- 補單元測試、integration tests 與 edge cases。
- 進行 local review、cross-file integration review。
- 更新文件、migration notes 與 release notes。
- 分析 CI failure、log 與 incident evidence。
- 在受控的 non-interactive workflow 中自動化重複任務。

但不要另建一條繞過治理的「AI 快速通道」。AI 產生的變更仍要經過：

`issue／acceptance criteria → branch → tests → code review → security checks
→ deployment gate → monitoring`

### 任務切割原則

最有效的工作單位通常具備：

- 明確目標。
- 可讀取的必要 context。
- 可驗證的 completion criteria。
- 可接受的 blast radius。
- 明確指出不能改動的範圍。

大型 migration 應先要求探索和計畫，再按模組或 dependency boundary 分批執行。
把「重寫整個服務」交給一次 session，會使 review、rollback 與錯誤定位都變困難。

### 建立 review discipline

AI-generated work 不能因為「看起來合理」就直接信任。Review 應檢查：

- 是否符合 issue 與 acceptance criteria。
- 是否超出要求範圍。
- 架構與 dependency 是否合理。
- tests 是否真正驗證行為，而不是只讓目前實作通過。
- 錯誤處理、observability、security 與 privacy 是否完整。
- 是否加入不存在的 API、package 或設定。
- migration、backward compatibility 與 rollback 是否可行。

可以用 Claude 先做 review，但最終 accountability 仍由負責合併和發布的人承擔。
高風險變更應使用 CODEOWNERS、雙人審查、security review 或 deployment approval，
而不是依靠模型自評 confidence。

### 多階段 review

大型變更適合：

1. 逐檔或逐模組做 local correctness review。
2. 做 cross-file integration review。
3. 執行自動測試、lint、type check 與 security scan。
4. 對架構、資料 migration 與 operation 做人類 review。

這能減輕單次 context 中的注意力分散，也能分辨 local bug 和 system-level bug。

### CI 與 automation

非互動環境需要：

- 使用 non-interactive invocation。
- 固定允許的 tools 與 network boundary。
- 使用結構化輸出，讓下游程式驗證。
- 設 timeout、retry、budget 與 failure status。
- 保留 audit trail。
- 讓失敗阻擋或標記 pipeline，而不是靜默通過。

不要在 unattended CI 使用無限制的權限模式。即使 runner 是暫時性的，也要限制
repository token、cloud credentials、可寫 branch 與 deployment target。

### Productivity 不只等於速度

合適的指標組合包括：

| 類別 | 例子 |
|---|---|
| Adoption | active users、sessions、完成訓練比例 |
| Flow | cycle time、review time、等待時間 |
| Throughput | 完成 issues、merged PRs、交付頻率 |
| Quality | escaped defects、rework、rollback、test coverage |
| Reliability | session success、tool error、API error、retry exhaustion |
| Cost | 每使用者、每 workflow、每成功 outcome 成本 |
| Safety | denied action、permission override、security incident |
| Experience | developer satisfaction、support requests、task success |

Lines of code 與 suggestion acceptance 只能當 supporting indicators。更多程式碼不必然
代表更高生產力，高 acceptance 也不保證變更正確。

### 訓練與 adoption

訓練應使用團隊的真實工作，而非只有通用 demo：

- 初階：context 提供、範圍界定、驗證與 permissions。
- 進階：plan、Skills、MCP、subagents、automation。
- Reviewer：如何識別 hallucinated API、過度修改、測試缺陷與安全問題。
- Maintainer：設定層級、telemetry、incident 與資產版本管理。

配套可以包括 office hours、champion network、內部 cookbook、錄製示範與 FAQ。
Champions 的角色是縮短學習回路，不是成為永久人工 middleware；常見問題仍應
沉澱成文件、Skill 或產品改進。

---

## 7.3 Debugging 與 operational issue resolution

### 從症狀到層級

遇到問題時，先辨識是哪一層：

| 症狀 | 優先檢查 |
|---|---|
| 使用者無法登入或呼叫模型 | identity、role、provider、region、network |
| 規則似乎未生效 | settings source、precedence、啟動目錄、版本 |
| 工具被錯誤允許或拒絕 | deny／ask／allow、managed policy、tool pattern |
| Claude 不知道團隊慣例 | `CLAUDE.md`、rules path、Skill discoverability |
| MCP tool 消失或認證失敗 | scope、server health、credentials、schema、network |
| 回覆品質逐步下降 | context pollution、compaction、錯誤記憶、需求含糊 |
| 修改跨越不相關檔案 | task scope、plan、permissions、repository guidance |
| 延遲或成本突然升高 | context size、model、retry、subagents、provider limits |
| CI 卡住等待輸入 | invocation mode、permission prompt、timeout |
| 團隊全面異常 | managed setting、plugin／Skill version、provider incident |

正確的診斷順序通常是：

1. 界定 blast radius：一人、一個 repo、一個版本，還是全組織。
2. 建立最小可重現案例。
3. 記錄 client version、provider、model、session 與 effective settings。
4. 查看權限決策、tool result、API error、latency 與 retry。
5. 比較最近的 setting、Skill、MCP、model 或 repository 變更。
6. 逐層隔離，而不是同時更換模型、提示與工具。
7. 恢復服務後補 root cause、corrective action 與 regression check。

### 可觀測性

Claude Code 可透過 dashboard 與 OpenTelemetry 提供 usage、cost、session、
tool、permission、API error 等資料。架構師應決定：

- 哪些 metrics／events 要收集。
- 使用者、team、model、version、Skill 或 plugin 如何分群。
- 哪些內容不得進 telemetry。
- retention、access control 與 SIEM routing。
- cost spike、retry exhaustion、異常權限決策等 alert 門檻。

Prompt 和 tool details 不應為了 debug 就一律收集。它們可能含原始碼、個資或
機密，必須依資料政策選擇是否記錄、遮罩及保存。

### Runbook 的最低內容

每個共享能力至少要有：

- service／asset owner。
- 正常狀態與 health check。
- 常見症狀與診斷樹。
- log、metric、dashboard 位置。
- credential rotation 與 access request 流程。
- rollback／disable 步驟。
- escalation path 與 severity。
- 已知限制及 provider status 連結。
- incident 後更新 runbook 的責任人。

如果 runbook 只寫「聯絡架構師」，就沒有完成 operational handoff。

### 建立 self-sufficiency

團隊自立需要逐步移交：

1. Architect 示範並說明判斷依據。
2. Team member 在陪同下操作。
3. Team member 獨立操作，architect review 結果。
4. Team member 成為 named owner 並能訓練下一位。
5. 以演練或真實 incident 驗證文件可用。

Handoff exit criteria 應包括：

- 至少兩人能維護關鍵設定或整合。
- On-call 能依 runbook 定位常見問題。
- Dashboard、alert 與 access 已交接。
- 能安全升級與回復 Skills、plugins、MCP 或 policy。
- Known limitations、risk acceptance 與 support boundary 已簽認。

---

## 綜合情境

某公司準備把 Claude Code 從十人 pilot 擴到三百人。Pilot 成員各自維護
`CLAUDE.md`，有些人使用不受審查的 MCP server；管理者只看產生的程式碼行數。

較完整的架構決策是：

1. 先定義 provider、identity、managed policy、network 與 telemetry baseline。
2. 將共用專案慣例提交到 repository，把任務型知識做成有 owner 的 Skills。
3. 對 MCP 進行 allowlist、least privilege、authentication 與版本治理。
4. 按 repository 風險分批 rollout，設定 entry、success、guardrail 與 rollback。
5. 同時觀察 adoption、cycle time、quality、cost 與安全事件。
6. 保留既有 PR、test、security 與 deployment gates。
7. 建立 champions、runbooks、office hours 與 named operational owners。

只把安裝指令寄給三百人，並不等於完成 team enablement。

---

## 常見錯誤選項

- **把所有規則放在個人設定**：無法形成一致、可審查的團隊基線。
- **把所有內容放進全域 context**：浪費 token，且規則容易衝突。
- **只靠 prompt 限制高風險操作**：缺少 programmatic enforcement。
- **一次全面 rollout**：無法控制 blast radius，也缺少可用 baseline。
- **以產碼行數當唯一 KPI**：容易鼓勵多餘程式碼，忽略品質與 outcome。
- **AI 產生的 test 證明 AI 產生的 code 正確**：兩者可能共享同一錯誤假設。
- **用全面記錄 prompt 解決可觀測性**：可能造成新的資料外洩與合規風險。
- **每個問題都升級給 architect**：代表 handoff、runbook 或 ownership 未完成。

---

## 章末總結

- 組織強制政策放 managed 層；專案慣例放可版本控制的 project 層。
- Permissions 管決策與工具；sandbox 管 shell 執行邊界，兩者互補。
- `CLAUDE.md`、rules、Skills、plugins 與 MCP 各有不同用途，不應混成單一檔案。
- Rollout 必須可觀測、可暫停、可回復，而且從具代表性的 pilot 建立 baseline。
- Claude 應嵌入現有 SDLC；AI 輸出仍受 tests、review、安全與 deployment gate 約束。
- 衡量生產力要同時看 adoption、flow、quality、cost、reliability 與 safety。
- Operational enablement 的完成條件，是團隊有 owner、runbook、telemetry 和自行
  排障能力，而不是工具已安裝。

## 官方來源

- [Set up Claude Code for your organization](https://code.claude.com/docs/en/admin-setup)
- [Claude Code settings](https://code.claude.com/docs/en/settings)
- [Configure permissions](https://code.claude.com/docs/en/permissions)
- [Configure and monitor sandboxing](https://code.claude.com/docs/en/sandboxing)
- [Configure server-managed settings](https://code.claude.com/docs/en/server-managed-settings)
- [Manage costs effectively](https://code.claude.com/docs/en/costs)
- [Track team usage with analytics](https://code.claude.com/docs/en/analytics)
- [Monitoring](https://code.claude.com/docs/en/monitoring-usage)
- [Extend Claude Code with plugins](https://code.claude.com/docs/en/plugins)
- [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp)

[上一課](04-stakeholder-lifecycle-gtm.md)｜[下一篇：Exam Guide
準備重點](06-exam-guide-preparation.md)｜[返回 CCAR-P 索引](README.md)
