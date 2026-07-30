# AGENTS.md

這個儲存庫是一套以繁體中文編寫的 Claude Certified Architect 學習系統，同時提供
Markdown 教材、純靜態閱讀網站及以朗讀為主的 EPUB。代理的首要目標是保持官方考綱
可追溯性、跨工作階段連續性與可重跑驗證，不是單純增加篇幅。

## 專案事實

- `docs/` 是網站與 EPUB 的教材事實來源。
- `docs/BOOK.md` 是 Basic、CCAR-F、CCAR-P 與附錄的正式出版順序。
- `docs/COVERAGE.md` 將 CCAR-F 30 項、CCAR-P 37 項官方 objective 映射到教材。
- `docs/AUTHORING.md` 定義教材來源、最低內容深度與出版規格。
- `assets/app.js` 在瀏覽器中讀取 Markdown；網站沒有前端建置步驟。
- `scripts/build_listening_epub.py` 從教材產生朗讀版 Markdown 與 EPUB。
- 目前教材是依考綱與公開官方文件重建的中文課程，不是登入後 Partner Academy
  lesson 的逐頁翻譯，也不代表單靠閱讀即可保證通過考試。
- 實作 Lab、完整情境題庫與模擬考目前尚未完成，不得把 objective coverage
  誤寫成 exam readiness。

## 啟動流程

在開始修改前依序執行：

1. `pwd`，確認位於 `/home/brad/anthropic-certified`。
2. 完整讀取 `claude-progress.md`。
3. 完整讀取 `feature_list.json`，選擇優先級最高的未完成功能。
4. 執行 `git log --oneline -5` 與 `git status -sb`。
5. 執行 `./init.sh`。
6. 依選定功能補充必要的 smoke test 或端對端驗證。

如果 `./init.sh` 或基準驗證失敗，先修復基準；不要在損壞狀態上繼續疊加功能。

## 來源與內容規則

內容判斷依下列順序：

1. 當期官方 CCAR-F／CCAR-P Exam Guide。
2. Anthropic Partner Academy 公開課綱與 learning objectives。
3. Claude Platform、Claude Code、MCP 等官方文件。
4. Anthropic Engineering、Research、Cookbook 與官方 SDK 範例。
5. 第三方課程只能用於發現可能缺口，不能覆蓋官方來源。

修改教材時：

- 一般敘述使用自然繁體中文；產品名稱、API、協定、程式識別字與必要考試術語保留英文。
- 重要官方英文術語第一次出現時提供中文意義，因正式考試為英文閉卷。
- 不可把推測內容描述為官方 lesson 翻譯。
- 標題改名時必須同步檢查 `docs/COVERAGE.md`、章內連結、上一章／下一章連結、
  網站錨點及 EPUB 目錄。
- 教材來源或出版順序變更後，重新執行 `python3 scripts/build_listening_epub.py`，
  並把產物視為同一功能的必要更新。
- 進一步細則以 `docs/AUTHORING.md` 為準。

## 工作規則

- 一次只處理 `feature_list.json` 中的一個功能。
- 不要因為已寫程式碼或文章，就把功能標記為 `passing`。
- 除非 blocker 迫使小範圍支援修補，否則不要超出選定功能。
- 不得刪除、放寬或繞過驗證來製造成功結果。
- 不得用聊天摘要取代儲存庫中的持久工件。
- 保留使用者既有變更；提交時只納入本輪確認範圍。
- 使用者要求的是稽核或報告時，不要自行開始 Lab、題庫或其他大範圍實作。

## 變更對應驗證

最低基準是 `./init.sh`。另外依變更類型執行：

| 變更 | 必要驗證 |
|---|---|
| `assets/app.js` | `node --check assets/app.js`、`python3 scripts/validate_site.py`，並以本機 HTTP smoke test 檢查受影響路徑 |
| `assets/styles.css` 或互動介面 | 上述網站驗證，加上桌面／行動版或鍵盤操作的實際檢查 |
| `docs/BOOK.md` 或章節增刪 | `python3 scripts/validate_site.py`，並檢查章數與所有本地目標 |
| 教材標題或內部連結 | 檢查檔案目標與 fragment 均存在 |
| `docs/BASIC`、`docs/CCAR-F`、`docs/CCAR-P` | 檢查官方 objective 映射、來源與中英文術語一致性 |
| 朗讀內容或來源教材 | `python3 scripts/build_listening_epub.py`，確認 EPUB ZIP 完整 |
| 發布包 | `python3 scripts/package_site.py` 與 `python3 scripts/validate_site.py --dist dist` |

## 必要持久工件

- `feature_list.json`：功能狀態與驗證證據的事實來源。
- `claude-progress.md`：最近驗證狀態、工作階段日誌、風險與下一步。
- `session-handoff.md`：下一個工作階段可直接採用的精簡交接。
- `init.sh`：非破壞、可重跑的標準啟動與 smoke test。
- `CLAUDE.md`：提供 Claude Code 的同步操作規則。

## 完成定義

一個功能只有在下列條件全部成立時才可標為 `passing`：

- 目標行為或內容已完成。
- 功能要求的驗證已實際執行。
- 證據已寫入 `feature_list.json` 或 `claude-progress.md`。
- 已知限制沒有被包裝成完成狀態。
- `./init.sh` 可從乾淨工作階段成功執行。

## 工作階段結束前

1. 更新 `claude-progress.md`。
2. 更新 `feature_list.json`，同一時間最多一項為 `in_progress`。
3. 更新 `session-handoff.md` 的已驗證狀態、風險與下一步。
4. 若修改 `AGENTS.md`，同一提交必須同步更新 `CLAUDE.md`。
5. 執行 `./init.sh` 與本功能的額外驗證。
6. 用 `git diff --check`、`git status -sb` 確認提交範圍。
7. 在安全狀態下以具描述性的訊息提交；除非使用者要求，否則不要自行推送或建立 PR。
