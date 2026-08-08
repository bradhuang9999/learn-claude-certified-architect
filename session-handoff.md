# 工作階段交接

## 已驗證

- `./init.sh`、curriculum compiler、網站驗證、JavaScript 檢查與發布包驗證已通過。
- 發布中的教材位於 `docs/zh-Hant/`：Claude Basic 284 題、CCAR-F 111 題／30 objectives、
  CCAR-P 149 題／37 objectives，共 544 題。每個 domain 均有逐點 `audits/<domain>.yml`。
- `docs/zh-Hant/curriculum.yml` 是語系 manifest；每個 domain 的 `domain.yml` 管理樹狀目錄；
  `curriculum.json` 為可重現的瀏覽器索引。
- CCAO-F、CCDV-F 的 planned catalogs 存在但不會出現在網站、搜尋或進度。
- 網站已完全重製為手風琴問答、搜尋、深連結與手動掌握進度；localStorage key 為
  `knowledgeDomainCurriculumV1`，並會讀取舊 Claude key 的既有進度。
- EPUB、舊長篇教材、BOOK.md、COVERAGE.md 與 EPUB build script 已移除。
- compiler 會阻擋未稽核、少於 100 字的答案、遺留導航題、完全重複題／答案與明顯 H1 格式錯誤。
  技術內容只採公開官方文件；MCP 目前穩定基準為 2025-11-25，2026-07-28 為 RC。
- 工作階段 009 已完成第二輪獨立逐題語意複核：移除共用湊字段，並改為題目相關的條件、
  風險、決策或例子。全量檢查顯示 audit 對映、H1、長度、重複與已知模板均無問題。
- 工作階段 010 已完成初學者順序走讀。`audits/<domain>-beginner-walkthrough.yml` 是每個發布
  domain 的必要持久證據；compiler 會驗證其知識點 ID 完整對映並且每點標記通過。新增或重排
  知識點時，必須同步更新一般品質 audit 與初學者走讀 audit。
- 首頁是可擴充的 domain 入口，不應重新加入全域題數或 Claude 專屬範圍文案。字體大小以
  `knowledgeDomainCurriculumV1` 保存，控制為四個直接選取的 A（90%、100%、112%、125%）；
  CCAR-P objective 在 UI 顯示 YAML 的繁中學習主題，而非「學習目標 <編號>」。答案的深連結
  使用右上角複製圖示，不顯示突兀的文字連結。網站視覺採既有的暖白／青綠色系、細邊框與
  緊湊上方工具列，保留這個基調以避免新頁面和既有網站脫節。
- 程式碼區塊沿用既有閱讀頁：`.code-block` 包含語言標籤、右上角複製按鈕與深色面板；必須保留
  `.code-block pre code` 的透明底覆寫，否則行內 `code` 的淺底會讓區塊內容無法閱讀。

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
