# 工作階段交接

## 目前已驗證

- 儲存庫：`/home/brad/anthropic-certified`
- 分支：`main`
- 標準啟動：`./init.sh`
- 網站：Basic 6 章、CCAR-F 7 章、CCAR-P 6 章、附錄 3 份可由靜態網站載入。
- 教材：CCAR-F 30／30、CCAR-P 37／37 objective-level 映射完成。
- EPUB：`epub/claude-architect-listening-edition.epub` 已建置並驗證。
- 最近產品提交：
  - `b442791 Make lesson cards fully clickable`
  - `712e66a Expand Chinese certification curriculum and add listening EPUB`
  - `dacb2e3 feat: add Claude architect certification learning site`

## 本輪改動

- 將原本通用的 agent/chat 範本改成本專案專用持久狀態。
- 更新並同步 `AGENTS.md`、`CLAUDE.md`。
- 建立真實的 `feature_list.json`、進度日誌與交接摘要。
- 建立非破壞、可重跑的 `init.sh` smoke path。
- 記錄官方完整度稽核結論：
  - 知識考綱覆蓋完整。
  - Lab、未知情境的架構決策訓練、題庫與模擬考尚未完成。
  - 不能宣稱只記熟 CCAR-P 六篇文章即可通過。

## 仍損壞或未驗證

- 已知缺陷：`docs/COVERAGE.md` 有 66 個 fragment 因章節標題中文化而失效。
- 尚未驗證：完整桌面／行動瀏覽器端到端流程沒有自動化測試。
- 尚未完成：
  - CCAR-F 官方四個 hands-on exercises。
  - CCAR-P 端到端 RAG／evaluation／observability 練習。
  - 英文閉卷情境題與限時模擬考。
- 內容風險：Partner Academy 登入後 lesson body 不公開；教材是考綱與官方文件重建，
  不是官方逐頁中文翻譯。

## 下一步最佳動作

- 最高優先級：`nav-coverage-fragments`
- 原因：內容存在但覆蓋表無法精確跳轉，會讓使用者誤以為映射缺失。
- `passing` 條件：
  - 213 個本地連結皆有有效檔案目標。
  - 所有帶 fragment 的連結都能對應目前標題 slug。
  - 網站抽查 Basic、CCAR-F、CCAR-P、附錄跨頁跳轉成功。
  - fragment 驗證納入可重跑腳本或 validator。
- 不應變動：
  - 不開始 Lab、題庫或模擬考。
  - 不改官方 objective 編號與課程出版順序。
  - 不把知識覆蓋重新描述成通過保證。

## 命令

- 啟動與 smoke test：`./init.sh`
- 啟動網站：`python3 -m http.server 8000`
- 網站驗證：`python3 scripts/validate_site.py`
- JavaScript 語法：`node --check assets/app.js`
- EPUB 重建：`python3 scripts/build_listening_epub.py`
- 發布包：
  `python3 scripts/package_site.py && python3 scripts/validate_site.py --dist dist`
- 聚焦連結稽核：下一功能應把 fragment 掃描整理成持久 validator。
