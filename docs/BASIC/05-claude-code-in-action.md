# Claude Code 實務入門

> 本頁依 [官方課程](https://anthropic.skilljar.com/claude-code-in-action)
> 公開的 learning objectives、4 sections 與 9 個逐課重點翻譯。官方標示
> Level 200；先修是已能用 Claude Code 完成單次 prompt，並熟悉 Git 與 CLI。

## 官方 learning objectives

- 用 plan mode 界定範圍、指示 compaction 保留重要資訊，並用 rewind 修正方向。
- 安全執行 autonomous session，以及用 worktree 平行執行 agents。
- 撰寫精簡且會被遵循的 `CLAUDE.md`，把規則放在正確 instruction surface。
- 把重複程序封裝為 Skills，包含用來檢查 Claude 的 verification skill。
- 依工作選擇 permission mode。
- 用 hooks、permission-decision JSON 與 exit codes 執行不可略過的規則。
- 用 routines、headless mode、managed code review 與 GitHub Action 自動化。
- 依監督程度決定驗證強度，並把可信設定封裝成團隊可安裝的 plugin。

## 1. Steer the Work

1. **Steering Long Sessions（引導長 session）**
   - 先在 plan mode 探索與規劃，再決定何時實作。
   - Compaction 前明確指定必須保留的決策、進度與限制。
   - 偏離時用 rewind 回到可信狀態。
   - 只有目標、停止條件與驗證方式清楚時，才使用長時間 autonomous loop。

## 2. Configure Claude

2. **A CLAUDE.md That Follows（能被遵循的 CLAUDE.md）**
   - 只寫持續適用且專案特有的規則。
   - 命令、架構、慣例與禁止事項應短、具體、可驗證。
   - 不把一次性工作或整份一般文件塞入 `CLAUDE.md`。
3. **Verification Skills（驗證 Skills）**
   - Skill 封裝可重複程序、必要資源與完成條件。
   - 驗證 skill 應執行真正的 tests／linters／checks，而不是只要求模型自評。
4. **Permission Modes（權限模式）**
   - 依互動式審查、受限自動化或 unattended pipeline 選擇權限。
   - 最小權限是預設；擴權必須與工作需求相稱。
5. **Hooks**
   - Prompt 是機率式指引；hook 是確定性控制點。
   - 用 permission decision、exit code 與結構化輸出允許、拒絕或回饋工具呼叫。
   - 對安全、合規與必跑檢查使用 hook。

## 3. Automate Repeat Work

6. **Routines and Headless**
   - Routines 適合在 Anthropic 基礎設施排程可信 prompt。
   - Headless mode 適合接入自己的 pipeline，並應輸出可機器解析的結果。
7. **GitHub Actions and Code Review**
   - 把 Claude 接入 pull request，使用 managed review 或 GitHub Action。
   - 明確設定觸發條件、權限、輸入範圍與失敗行為。

## 4. Verify and Share

8. **Trust It: Verifying Unsupervised Runs**
   - 監督越少，事後驗證越強。
   - 以測試、diff、artifact 與 hook gate 證明完成，不以模型宣稱為證據。
9. **Plugins**
   - 把已驗證的 commands、agents、skills、hooks 與 MCP 設定封裝成 plugin。
   - 團隊共用前需固定版本、記錄權限需求並測試安裝與升級。

[返回 BASIC 索引](README.md)｜[下一課：MCP 入門](06-introduction-to-mcp.md)
