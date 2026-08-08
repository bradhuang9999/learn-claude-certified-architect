# AGENTS.md

本儲存庫是繁體中文 Claude 知識點學習系統。首要目標是維持官方考綱可追溯性、
跨工作階段連續性與可重跑驗證；不要把 objective coverage 誤寫為 exam readiness。

## 專案事實

- `docs/zh-Hant/` 是目前網站與發布包的教材事實來源。
- `docs/zh-Hant/curriculum.yml` 是語系 manifest；每個 `<domain>/domain.yml` 是獨立的
  樹狀目錄，指向 `knowledge/` 中以問題為 H1 的 Markdown。
- `scripts/build_curriculum.py` 驗證資料契約並產生 `docs/zh-Hant/curriculum.json`。
- `assets/app.js` 讀取 JSON，提供樹狀問答、全文搜尋、深連結與逐點掌握進度。
- `CCAR-F` 保持 5 個 exam domains／30 objectives；`CCAR-P` 保持 7 個 exam domains／37 objectives。
- 現在只發布 `zh-Hant` 的 Claude Basic、CCAR-F、CCAR-P。CCAO-F、CCDV-F 是 planned domain，
  在沒有公開指南與教材前不可見。其他語系必須完整完成一個 domain 才可發布。
- 教材依公開考綱與官方文件重建，不是登入後 Partner Academy lesson 的逐頁翻譯。
- EPUB 已依使用者要求移除；不得重新建立 EPUB 工作流。

## 啟動流程

開始修改前依序執行：

1. `pwd`，確認位於 `/home/brad/anthropic-certified`。
2. 完整讀取 `claude-progress.md`。
3. 完整讀取 `feature_list.json`，選擇最高優先級未完成功能。
4. `git log --oneline -5` 與 `git status -sb`。
5. `./init.sh`。
6. 依功能補充網站、資料或發布包驗證。

基準失敗時先修復基準。一次只處理 `feature_list.json` 的一項功能，不得覆蓋使用者既有變更。

## 教材規則

- 內容與結構以 `docs/AUTHORING.md` 為準。
- 一個知識點只回答一個短問題；YAML 的 `question` 必須等於 Markdown H1。
- 自然繁體中文為主；產品名、API、協定、程式識別字與必要英文術語保留並在首次出現解釋。
- 來源只在 domain／指南層級維護，不假造逐知識點 source-id 或私有 lesson citation。
- 結構改動後執行 `python3 scripts/build_curriculum.py`，並讓生成 JSON 與 YAML 保持一致。
- CCAO-F、CCDV-F 或未完整語系不得以空內容宣稱已發布。

## 必要驗證

最低基準是 `./init.sh`。另依變更執行：

| 變更 | 必要驗證 |
|---|---|
| domain YAML 或知識點 Markdown | `python3 scripts/build_curriculum.py`、`--check`、`python3 scripts/validate_site.py` |
| `assets/app.js` | `node --check assets/app.js`、網站驗證及本機 HTTP smoke test |
| 互動／樣式 | 上述網站驗證，加桌面、行動版與鍵盤實測 |
| 發布包 | `python3 scripts/package_site.py`、`python3 scripts/validate_site.py --dist dist` |

## 結束前

1. 更新 `claude-progress.md`、`feature_list.json`、`session-handoff.md`。
2. 同步 `AGENTS.md` 與 `CLAUDE.md` 的操作規則。
3. 執行 `./init.sh`、功能驗證與 `git diff --check`。
4. 以描述性訊息建立僅含本輪範圍的本地提交；除非使用者要求，不推送或建立 PR。
