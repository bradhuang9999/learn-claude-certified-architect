# 進度日誌

## 目前已驗證狀態

- 日期：2026-08-08
- 儲存庫根目錄：`/home/brad/anthropic-certified`
- 分支：`main`
- 標準啟動與 smoke test：`./init.sh`
- 教材事實來源：`docs/zh-Hant/curriculum.yml`、各 domain 的 `domain.yml` 與 `knowledge/` Markdown。
- 已發布 domain：Claude Basic（284 題）、CCAR-F（130 題／30 objectives）、CCAR-P（147 題／37 objectives）。
- Planned 且不可見：CCAO-F、CCDV-F。
- 網站：全新樹狀問答、答案 lazy loading、全文搜尋、深連結、手動已掌握與聚合進度。
- EPUB、長篇 `BOOK.md` reader、舊章節教材與舊 coverage table 已依使用者要求移除。

## 工作階段 006：多 domain 原子知識點重構

- 依使用者決策將原本長篇文章完整拆成 561 個繁中原子知識點。每個檔案第一個 H1 是問題，
  `domain.yml` 的問題與檔案 H1 由 compiler 強制一致。
- 建立 `scripts/build_curriculum.py`：驗證 YAML、唯一 id、檔案路徑、問題 H1、planned domain
  空目錄與 CCAR-F／CCAR-P 的 30／37 objective 計數，並產生瀏覽器索引 `curriculum.json`。
- 在 `docs/zh-Hant/migration-audit.yml` 保存舊文章段落到新知識點的遷移對照；舊來源檔已直接移除。
- 特別將「代理迴圈的四個階段」和「代理迴圈必須在哪四種情況停止」保存為兩個獨立知識點。
- 完全重寫首頁、domain tree 與問答 UI；首頁僅顯示 3 個已發布 domain，objective 預設收合，
  深連結會自動展開祖先與答案。
- 使用新的 `claudeKnowledgeCurriculumV1` localStorage key；舊進度、書籤與網址不遷移。
- 重寫 README、AUTHORING、AGENTS、CLAUDE、init 和網站驗證器；移除 EPUB 與相關腳本／產物。

## 已執行驗證

- `python3 scripts/build_curriculum.py`
- `python3 scripts/build_curriculum.py --check`
- `python3 scripts/validate_site.py`
- `node --check assets/app.js`
- `./init.sh`
- `python3 scripts/package_site.py`
- `python3 scripts/validate_site.py --dist dist`
- Playwright headless Chromium：首頁 3 cards、CCAR-F 問題展開、手動掌握、重載持久化、問題深連結、
  搜尋、desktop objective 預設收合、390px 行動版無水平溢位。
- `git diff --check`

## 已知限制與下一步

- 目前只有繁體中文；簡體中文與英文需各自完成整個 domain 後再加入語系 manifest。
- CCAO-F、CCDV-F 只有 hidden planned catalog，尚無公開 Study Guide 或教材內容。
- 內容仍是依公開文件重建，不是 Partner Academy 私有 lesson 翻譯。
- Lab、端到端練習與情境題／模擬考仍未開始；下一優先級為 `exam-f-hands-on`，但開始前需再次確認環境成本。
