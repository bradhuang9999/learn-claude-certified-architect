# 進度日誌

## 目前已驗證狀態

- 日期：2026-07-30
- 儲存庫根目錄：`/home/brad/anthropic-certified`
- 分支：`main`
- 最近產品提交：`b442791 Make lesson cards fully clickable`
- 標準啟動與 smoke test：`./init.sh`
- 網站驗證：`python3 scripts/validate_site.py`
- JavaScript 驗證：`node --check assets/app.js`
- EPUB 重建：`python3 scripts/build_listening_epub.py`
- 教材出版狀態：Basic 6 章、CCAR-F 7 章、CCAR-P 6 章、附錄 3 份。
- 考綱知識映射：CCAR-F 30／30、CCAR-P 37／37。
- 目前最高優先級未完成功能：`nav-coverage-fragments`
- 目前 blocker：沒有外部 blocker；已知 66 個失效 fragment 待修復。

## 重要完成度判斷

- 目前教材在 objective-level 知識覆蓋上完整。
- CCAR-P 的五篇主課加一篇備考摘要不能視為單獨通過保證。
- CCAR-P 官方指南建議至少建置並營運一套包含 RAG、evaluation、observability
  的端到端 Claude 解決方案。
- CCAR-F 官方指南要求 practical judgment，並提供四個 hands-on exercises；
  本地教材目前只有練習能力摘要。
- 現行考試為英文閉卷情境式單選／複選題。教材仍需保留必要英文術語辨識。
- Lab、完整情境題庫與模擬考仍是明確未完成功能。

## 工作階段日誌

### 工作階段 001：網站、完整教材與朗讀版

- 日期：2026-07-29 至 2026-07-30
- 本輪目標：完成 Basic、CCAR-F、CCAR-P 中文教材、線上閱讀網站與朗讀版 EPUB。
- 已完成：
  - 建立三階段純靜態閱讀網站。
  - 擴充六門 Basic 教材。
  - 完成 CCAR-F 30 項與 CCAR-P 37 項 objective-level 映射。
  - 建立朗讀版 Markdown／EPUB 產生器與產物。
  - 將課程列改成整張可點擊，移除網站上的 Markdown 路徑。
- 執行過的驗證：
  - `python3 scripts/validate_site.py`
  - `node --check assets/app.js`
  - `python3 scripts/build_listening_epub.py`
  - `git diff --check`
  - 本機 HTTP smoke check
- 已擷取證據：
  - `dacb2e3 feat: add Claude architect certification learning site`
  - `712e66a Expand Chinese certification curriculum and add listening EPUB`
  - `b442791 Make lesson cards fully clickable`
- 已知風險：
  - Partner Academy 登入後 lesson body 未取得，因此教材不是逐頁官方課程翻譯。
  - 尚無完整 Lab、情境題庫與模擬考。

### 工作階段 002：完整度稽核與代理持久狀態

- 日期：2026-07-30
- 本輪目標：把目前專案理解寫入代理工件，建立下一工作階段可重跑的啟動路徑。
- 已完成：
  - 比對官方 CCAR-F／CCAR-P Exam Guide 與公開 Prep Course。
  - 確認 CCAR-F 30／30、CCAR-P 37／37 objective 均有正文映射。
  - 明確區分知識覆蓋與 exam readiness。
  - 將通用 chat feature 範本改為本專案真實功能清單。
  - 同步更新 `AGENTS.md` 與 `CLAUDE.md`。
  - 建立 `init.sh`。
- 執行過的驗證：
  - 啟動時 `./init.sh` 失敗，原因是檔案不存在；本輪已建立並重新驗證。
  - 教材統計：CCAR-F 8 檔、1,876 行；CCAR-P 7 檔、1,985 行。
  - 本地連結稽核：213 個連結目標、0 個遺失檔案、66 個失效 fragment。
  - 官方指南查核：CCAR-F 39 頁、CCAR-P 11 頁。
- 已知風險或未解決問題：
  - `docs/COVERAGE.md` 的多數 fragment 仍使用標題中文化前的 slug。
  - `scripts/validate_site.py` 目前只檢查檔案目標，不檢查 fragment。
  - 實作與考試判斷能力尚未有可量測的 readiness gate。
- 下一步最佳動作：
  - 選取 `nav-coverage-fragments`，修正 66 個 fragment，並把 fragment 驗證加入
    可重跑驗證路徑。

## 工作階段結束檢核

- 本輪提交訊息：`chore: establish agent continuity state`
- 更新工件：`AGENTS.md`、`CLAUDE.md`、`feature_list.json`、
  `claude-progress.md`、`session-handoff.md`、`init.sh`
- 推送狀態：除非使用者另行要求，本輪只建立本地提交。
