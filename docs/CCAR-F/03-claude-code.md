# 領域 3：Claude Code 設定與工作流程

> 官方領域名稱：Claude Code Configuration & Workflows。  
> CCAR-F Domain 3，考試權重 20%。  
> 對應 Exam Guide objectives 3.1–3.6。  
> 官方文件查核日期：2026-07-29。

Claude Code 的品質不只取決於模型。Instructions 放在哪個 scope、何時載入、工具是否受限、
任務是否先規劃，以及 automation 是否使用可解析輸出，都會影響團隊的一致性和可靠性。
本章把這些設定視為一套 configuration architecture，而不是零散的 CLI 技巧。

## 學習成果

完成本章後，你應能：

- 正確配置 managed、user、project、local 與 directory-level instructions；
- 在 `CLAUDE.md`、rules、Skills、hooks 和 settings 之間選擇；
- 使用 path-specific rules 降低不相關 context；
- 判斷何時使用 plan mode 或直接執行；
- 以具體驗證訊號進行 iterative refinement；
- 在 CI/CD 中以 non-interactive mode、安全權限與 structured output 執行 Claude Code。

## 3.1 設定 `CLAUDE.md` hierarchy、scope 與模組化

### Instructions hierarchy

Claude Code 可從多個位置載入 instructions：

| Scope | 典型位置 | 分享對象 | 適合內容 |
|---|---|---|---|
| Managed policy | 作業系統管理路徑或 managed settings | 組織所有使用者 | 公司政策、安全與合規要求。 |
| User | `~/.claude/CLAUDE.md` | 個人所有專案 | 個人偏好與常用工作方式。 |
| Project | `./CLAUDE.md` 或 `./.claude/CLAUDE.md` | repository 團隊 | build、test、架構與專案慣例。 |
| Local | `./CLAUDE.local.md` | 個人目前專案 | 本機 URL、個人測試資料等。 |
| Subdirectory | 子目錄的 `CLAUDE.md` | 處理該區域時 | 模組或目錄特有規則。 |

Project instructions 應提交版本控制；local 和 user instructions 不會自動分享。若新成員
沒有載入團隊規則，第一個檢查點是規則是否誤放在某位開發者的 user 或 local scope。

Claude Code 從工作目錄往上尋找 instructions。啟動位置上方的檔案在 session 開始時載入；
下層目錄的檔案通常在 Claude 讀取該目錄檔案時按需載入。這可減少大型 monorepo 一開始
就載入所有團隊規則。

### Instructions 是 context，不是 enforcement

`CLAUDE.md` 內容會影響模型行為，但不提供 deterministic guarantee。規則若是「使用兩格
縮排」或「修改 API 後執行指定測試」，適合 instructions。若是「禁止存取 secrets」或
「不得執行 production delete」，應使用 permissions、sandbox、hook 或後端授權。

官方建議 instructions 具體、簡短且無衝突。單一 `CLAUDE.md` 最好控制在約兩百行以內；
更長內容會消耗 context 並降低遵循度。這不是硬性 parser limit，而是有效性的建議。

### `@import` 與 rules 的差異

`@path/to/file` 可把其他檔案匯入 `CLAUDE.md`。它改善組織和重用，但 imported content
仍會在啟動時進入 context，因此不能用來節省 tokens。

`.claude/rules/` 可把規則拆成 testing、security、API 等主題。沒有 `paths` frontmatter
的 rule 仍會全域載入；具有 path scope 的 rule 才會在匹配檔案時按需加入，能真正降低
不相關 context。

### 診斷載入問題

當 Claude 沒遵守規則時，依序檢查：

1. 使用 `/memory` 確認檔案是否實際載入；
2. 檢查 Claude Code 的啟動目錄；
3. 檢查 path glob 是否匹配正在處理的檔案；
4. 搜尋 user、project、local 和 nested instructions 的衝突；
5. 將模糊要求改成可驗證敘述；
6. 若必須保證執行，改用 hook 或 permission。

Auto memory 是 Claude Code 為專案保存的機器本機筆記，不等於團隊共享規則。重要的團隊
標準仍應放在 repository 中。

## 3.2 建立 reusable Skills 與 commands

### Skills 的角色

Skill 是包含 `SKILL.md` 的可重用能力包，適合按需載入的知識或工作流程。`CLAUDE.md`
用於幾乎每次工作都需要的常駐規則；Skill 用於 code review、deployment、資料分析等
特定任務。如此可避免每個 session 都為低頻流程支付 context 成本。

目前 Claude Code 將 slash command 工作流整合到 Skills 體系；Exam Guide 中的
`.claude/commands/` 仍是需要辨識的專案共享概念。備考時應理解重點不是路徑背誦，而是：
團隊工作流放 project scope 並進版本控制，個人工作流放 user scope。

### 核心 frontmatter

常見欄位包括：

- `name` 和 `description`：協助使用者及模型發現用途；
- `argument-hint` 或 `arguments`：說明必要參數；
- `disable-model-invocation`：只允許使用者手動啟動；
- `user-invocable`：是否顯示在使用者選單；
- `allowed-tools`：Skill 活躍時預先核准哪些工具；
- `model`：該 turn 使用的模型；
- `context: fork`：在隔離 subagent context 執行；
- `agent`：fork 時採用的 agent 類型。

`allowed-tools` 是預先核准，而不是完整 deny list。未列出的工具仍受一般 permission
settings 控制；若必須禁止工具，應在 permissions 加入 deny rule。Repository 中的 Skill
可能為自己預先核准高權限工具，因此接受 workspace trust 前必須審查。

### 何時使用 `context: fork`

高輸出探索、log 分析或可獨立完成的 review 適合 fork。Skill body 必須包含可執行任務；
若內容只有「遵守 API 慣例」這類背景知識，fork 後 subagent 沒有具體工作，應改為 inline
Skill 或由其他 subagent preload。

Forked Skill 看不到目前 conversation history，所以必要目標、輸入和 artifact reference
要在 Skill task 或 invocation 中明確提供。

### CLI 與 Agent SDK 的差異

Claude Code CLI 支援 `SKILL.md` 的 `allowed-tools`。透過 Agent SDK 使用 Skills 時，
frontmatter 的 `allowed-tools` 不負責工具限制；SDK application 應用 query options 的
`allowedTools` 和 permission callback 控制。考試情境若明確說明 SDK 或 CLI，不能把兩者
設定方式混用。

## 3.3 使用 path-specific rules 條件式載入慣例

### 適用情境

Path-specific rule 適合「規則由檔案類型或路徑決定」的情況，例如：

- `src/api/**/*.ts` 必須驗證輸入並使用標準 error schema；
- `**/*.test.ts` 遵守測試命名與 fixture 規則；
- `terraform/**/*` 必須通過 IaC security checks；
- `docs/**/*.{md,mdx}` 遵守文件格式。

範例如下：

```markdown
---
paths:
  - "src/api/**/*.ts"
  - "src/api/**/*.tsx"
---

# API rules

- Validate every external input.
- Use the project error response schema.
```

這段設定的目的不是讓 rule 永遠載入，而是在 Claude 處理匹配檔案時才加入 context。

### Directory instructions 還是 glob rules

若規則對應一個自然模組，且該目錄內所有檔案都適用，nested `CLAUDE.md` 很直觀。若同類
檔案散布多個目錄，例如所有 test 或 migration files，glob rule 更適合。

Rule 沒有 `paths` 就會全域載入。常見錯誤是建立許多 rules files，卻忘記 path frontmatter，
結果只是把一個過大的 `CLAUDE.md` 分割成多個仍然全部載入的檔案。

### Path rule 不是安全邊界

Path rule 在模型讀取匹配檔案時提供 instructions，不能保證每次 filesystem tool use 都
阻擋違規行為。保護特定路徑要使用 `permissions.deny` 或 `PreToolUse` hook。

## 3.4 決定 plan mode 或 direct execution

### Plan mode 的價值

Plan mode 允許 Claude 讀取檔案、探索 codebase 並提出計畫，但在使用者核准前不修改
source。它適合：

- 多檔案或跨模組變更；
- 需求有多個合理設計；
- legacy migration 或陌生 repository；
- 涉及資料模型、public API 或 deployment；
- 實作前需要人類確認 trade-offs。

Plan mode 不是「模型會自動更聰明」，而是把探索和承諾修改分開，提供一個可審查的
interruption point。

### Direct execution 的適用範圍

單一明確 bug、低風險小修改、路徑與驗證方式已知時，可直接執行並測試。對每個拼字修正
都建立長計畫會增加 latency 和溝通成本。

決策可依四個問題：

1. 影響範圍是否已知？
2. 是否存在多種高代價方案？
3. 修改是否容易回復？
4. 驗證方法是否明確？

範圍未知、方案分歧或不可逆性高時偏向 plan；四者都明確且風險低時偏向 direct。

### Plan 仍需驗證

核准 plan 不代表實作一定正確。執行中若發現原假設錯誤，Claude 應更新計畫或回報，而
不是為了遵守舊 plan 強行完成。實作後仍需 tests、typecheck、diff review 和 end-state
validation。

## 3.5 以 iterative refinement 漸進改善

### 有證據的迭代

Iterative refinement 的有效迴圈是：

```text
建立最小可驗證版本
  → 執行 tests、lint、typecheck 或 rubric review
  → 取得具體失敗證據
  → 針對差距修改
  → 重跑驗證
```

「再改善一點」沒有邊界；「修正這兩個 failing tests，保持已通過 API behavior」則同時
提供目標和不可破壞條件。

### 保留已通過行為

每輪修改都可能造成 regression。應縮小變更範圍，保留已通過測試，並在重要 milestone
記錄狀態。大型工作可拆成 schema、service、UI、migration 等可個別驗證階段。

如果連續幾輪沒有進展，問題可能不是模型需要更多嘗試，而是：

- 成功條件模糊；
- 缺少必要檔案或 runtime observation；
- 測試本身不穩定；
- 工具或權限不足；
- 選擇了錯誤架構。

此時應停止盲目 retry，回到需求或 plan 層重新診斷。

## 3.6 將 Claude Code 整合進 CI/CD

### Non-interactive mode

CI 沒有互動式 terminal，應使用 `claude -p` 執行。依 downstream 需求選擇輸出：

- `text` 適合人類閱讀；
- `json` 適合取得單一結構化結果與 metadata；
- `stream-json` 適合逐事件處理和長任務；
- `--json-schema` 可要求可驗證的 structured output。

Pipeline 不應靠解析自由文字猜測 severity 或成功狀態。Review output 可定義 issue、
severity、file、line、evidence 和 recommendation 欄位，再以 deterministic code 決定
是否阻擋 merge。

### 權限與資料最小化

CI agent 應只取得必要 repository、diff、tools、network 和 credentials。Read-only review
不應持有 deployment 或 write permission。Secret 不放入 prompt 或 committed settings，
並防止 command output 無意將 credential 帶入 context 或 logs。

Non-interactive automation 無法臨時詢問使用者。任何可能觸發 permission prompt 的操作，
都必須預先 allow、改為安全替代方案，或明確失敗；不能使用無限制 bypass 只為讓 job
通過。

### Review criteria 與 false positives

「找出所有問題」會產生大量低價值 findings。CI review prompt 應定義：

- 需要檢查的 issue categories；
- severity 門檻；
- 必須提供的程式碼證據；
- 應忽略的 style 或既有例外；
- 沒有高信心問題時回傳空 findings 的方式。

以歷史 PR 和標註案例衡量 precision、recall、false-positive rate 與人工 overturn rate。
Demo 成功一次不能證明可在 merge gate 穩定使用。

### Failure policy

要區分 Claude Code process error、API retry、schema validation failure、發現高風險 issue
和沒有 findings。它們不能共用同一 exit interpretation。Pipeline 應記錄 model、prompt、
configuration 和 input revision，讓結果可追蹤和重現。

## Configuration 選型總表

| 需求 | 應使用 | 不應只依賴 |
|---|---|---|
| 所有專案的個人偏好 | User `CLAUDE.md` | Project file |
| 團隊共享專案規則 | Project `CLAUDE.md` | User memory |
| 特定檔案類型慣例 | Path-specific rule | 全域長 instructions |
| 低頻可重用流程 | Skill | 每次載入的 `CLAUDE.md` |
| 必須阻擋的動作 | Permission／hook | Behavioral instruction |
| 大型多方案變更 | Plan mode | 直接開始修改 |
| CI 自動化 | `claude -p` + structured output | 互動式 session／自由文字解析 |

文字結論是：instructions 管理行為和知識，settings、permissions 與 hooks 管理強制邊界；
Skills 管理按需能力，plan mode 管理承諾修改前的審查點。

## 本章摘要

Claude Code configuration 的目標是讓正確 context 在正確時機，以正確 scope 進入 session。
共享規則放 project，個人偏好放 user 或 local，檔案特有規則用 path scope，低頻任務用
Skills。Plan mode 適合先探索高影響變更，direct execution 適合範圍清楚的小工作。CI/CD
則必須使用 non-interactive mode、最小權限、structured output 和可量測的 review criteria。

## 官方來源

- [CCAR-F Exam Guide](README.md#官方來源)
- [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [Extend Claude with Skills](https://code.claude.com/docs/en/slash-commands)
- [Choose a permission mode](https://code.claude.com/docs/en/permission-modes)
- [Common workflows](https://code.claude.com/docs/en/common-workflows)
- [Run Claude Code programmatically](https://code.claude.com/docs/en/headless)
- [Agent Skills in the SDK](https://code.claude.com/docs/en/agent-sdk/skills)

[上一領域：Tool Design 與 MCP](02-tools-mcp.md)｜[返回 CCAR-F 索引](README.md)｜
[下一領域：Prompt Engineering](04-prompt-structured-output.md)
