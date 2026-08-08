# 工作階段交接

## 已驗證

- `./init.sh`、curriculum compiler、網站驗證、JavaScript 檢查與發布包驗證已通過。
- 發布中的教材位於 `docs/zh-Hant/`：Claude Basic 284 題、CCAR-F 130 題／30 objectives、
  CCAR-P 147 題／37 objectives，共 561 題。
- `docs/zh-Hant/curriculum.yml` 是語系 manifest；每個 domain 的 `domain.yml` 管理樹狀目錄；
  `curriculum.json` 為可重現的瀏覽器索引。
- CCAO-F、CCDV-F 的 planned catalogs 存在但不會出現在網站、搜尋或進度。
- 網站已完全重製為手風琴問答、搜尋、深連結與手動掌握進度；localStorage key 為
  `claudeKnowledgeCurriculumV1`，不相容舊網站資料。
- EPUB、舊長篇教材、BOOK.md、COVERAGE.md 與 EPUB build script 已移除。

## 操作命令

- 建置／驗證索引：`python3 scripts/build_curriculum.py`
- 嚴格確認生成物最新：`python3 scripts/build_curriculum.py --check`
- 啟動與 smoke：`./init.sh`
- 網站：`python3 -m http.server 8000`
- 發布包：`python3 scripts/package_site.py && python3 scripts/validate_site.py --dist dist`

## 風險與下一步

- 請勿在沒有完整翻譯內容時將 zh-Hans 或 en domain 加進 manifest。
- 請勿讓 CCAO-F、CCDV-F 的 planned domain 顯示為已發布。
- objective coverage 仍不代表 exam readiness；尚未完成 CCAR-F hands-on、CCAR-P 端到端練習和情境評量。
- 下一項功能是 `exam-f-hands-on`；依既有使用者決策，開始前仍須確認實作環境成本。
