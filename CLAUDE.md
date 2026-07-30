# CLAUDE.md

本檔案與 `AGENTS.md` 同步，供 Claude Code 在這個長時工作儲存庫中遵循。若兩者
出現歧義，以 `AGENTS.md` 為準，並在同一功能中修正同步差異。

## 專案範圍

這是一套繁體中文 Claude Certified Architect 學習系統：

- `docs/` 是網站與 EPUB 的教材事實來源。
- `docs/BOOK.md` 是正式出版順序。
- `docs/COVERAGE.md` 映射 CCAR-F 30 項與 CCAR-P 37 項官方 objective。
- `docs/AUTHORING.md` 是教材編寫、來源與出版規格。
- 網站是由 `index.html`、`assets/app.js`、`assets/styles.css` 組成的純靜態應用。
- `scripts/build_listening_epub.py` 產生朗讀版 Markdown 與 EPUB。

目前教材已完成 objective-level 知識覆蓋，但不是 Partner Academy 登入課程的逐頁
翻譯，也尚未包含完整 Lab、情境題庫與模擬考。不要把「37／37 已映射」描述成
「只讀六篇即可保證通過」。

## 每次工作階段的操作迴圈

1. 執行 `pwd`，確認位於 `/home/brad/anthropic-certified`。
2. 完整讀取 `claude-progress.md`。
3. 完整讀取 `feature_list.json`，選擇最高優先級未完成功能。
4. 執行 `git log --oneline -5` 與 `git status -sb`。
5. 執行 `./init.sh`。
6. 只處理選定功能，直到通過驗證或記錄 blocker。

基準失敗時先修復基準，不要繼續增加功能。

## 來源與內容規則

來源優先順序是：

1. 當期官方 Exam Guide。
2. Partner Academy 公開課綱與 objectives。
3. Claude Platform、Claude Code、MCP 等官方文件。
4. Anthropic Engineering、Research、Cookbook 與官方 SDK。
5. 第三方資料只作缺口線索。

一般敘述使用自然繁體中文；產品名稱、API、協定、程式識別字和必要考試術語
保留英文。重要英文術語第一次出現時要附中文意義，以維持英文閉卷考試辨識力。
不得把推測內容冒充官方 lesson 翻譯。

標題或教材結構變更時，要同步檢查 `docs/COVERAGE.md`、本地連結與 fragment、
網站導覽及 EPUB 目錄。來源教材變更後，重新執行
`python3 scripts/build_listening_epub.py`。

## 工作與完成規則

- 同一時間最多一項 `in_progress` 功能。
- 沒有可執行證據時，不可標記 `passing`。
- 不重寫功能清單來隱藏未完成工作。
- 不移除或削弱測試。
- 不覆蓋不屬於本輪的使用者變更。
- 使用者只要求稽核時，不自行擴張成 Lab、題庫或模擬考實作。

最低驗證為 `./init.sh`。依變更追加：

- 網站 JavaScript：`node --check assets/app.js` 與 `python3 scripts/validate_site.py`。
- 介面：補本機 HTTP、鍵盤與適用視窗尺寸的實際檢查。
- 教材標題／連結：確認檔案目標與 fragment 都存在。
- 教材內容：確認 objective 映射、官方來源與術語一致性。
- EPUB：`python3 scripts/build_listening_epub.py` 並驗證產物。
- 發布包：`python3 scripts/package_site.py` 與 dist 驗證。

功能只有在目標完成、驗證成功、證據已記錄、限制已揭露且 `./init.sh` 通過後，
才能標記 `passing`。

## 停止前

1. 更新 `claude-progress.md`、`feature_list.json` 與 `session-handoff.md`。
2. 記錄風險、blocker 與最高優先級下一步。
3. 若修改本檔或 `AGENTS.md`，同步另一份規則。
4. 執行 `./init.sh`、功能驗證、`git diff --check` 與 `git status -sb`。
5. 以具描述性的訊息提交。除非使用者明確要求，不自行推送或建立 PR。
