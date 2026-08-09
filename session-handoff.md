# 工作階段交接

## 已驗證

- `./init.sh`、curriculum compiler、網站驗證、JavaScript 檢查與發布包驗證已通過。
- 發布中的教材位於 `docs/zh-Hant/`：CCAO-F 178 題／30 objectives、CCDV-F 261 題／25 weighted skills、
  CCAR-F 187 題／30 objectives、CCAR-P 218 題／37 objectives，共 844 題。每個 domain 均有逐點
  `audits/<domain>.yml` 與 `*-beginner-walkthrough.yml`。
- `docs/zh-Hant/curriculum.yml` 是語系 manifest；每個 domain 的 `domain.yml` 管理樹狀目錄；
  `curriculum.json` 為可重現的瀏覽器索引。
- Claude Basic 尚未重建；CCAO-F、CCDV-F 已完成故事樹 review 並已加入 manifest、網站、搜尋與進度。
- 網站已完全重製為手風琴問答、搜尋、深連結與手動掌握進度；localStorage key 為
  `knowledgeDomainCurriculumV1`，並會讀取舊 Claude key 的既有進度。概念群與模組會彙總其所有後代
  知識點：未全數完成時顯示「已掌握 x / y」，全數完成時顯示「✓ 已掌握」。這仍是手動掌握的彙總，
  不代表 exam readiness。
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
- 首頁 hero 只保留學習入口標題；不要重新加入 domain／術語／進度的系統狀態介紹。domain 卡片只顯示
  課程摘要，閱讀頁才顯示完整 domain 描述與教材性質說明。
- CCAO-F 1.1 概念群 A 的三個提示基礎點已改用 `ref/CCAO-F/en/2.1 Writing Prompts Claude Understands.txt`
  重寫；新增 CCAO-F 內容時，應抽讀實際 Markdown 尾端，不能只依 H1、字數與重複檢查判定合格。
- CCAO-F 1.1 的九個點已逐題採不同例子；保留客訴案例只作「背景、任務、格式」的整體示範。若改動
  同一概念群，需檢查案例是否教的是不同概念，而不是只把同一情境換成另一種題目。
- CCAO-F 178 點與 CCDV-F 261 點已完成逐檔後審，記錄於 `audits/*-content-review.yml`。compiler 會
  驗證每筆 review 的路徑、通過結果、說明與 Markdown SHA-256；修改任一審核過的教材後，需更新對應
  審核雜湊並重新確認該點移除重複後仍能獨立回答 H1。
- 四個發布 domain 的 Objective `intro` 都已由已核准 story blueprint 同步至 `domain.yml`：CCAO-F 30、
  CCDV-F 25、CCAR-F 30、CCAR-P 37。網站在展開 Objective 後、概念群之前顯示導讀。不要為了補轉場而把
  「下一段」提示寫進知識點；導讀的責任只是在本節開始時交代要解決的問題。`scripts/materialize_story_tree.py --sync-intros`
  可重跑此同步。
- 內頁的 domain 標題只顯示學習摘要；教材性質免責說明仍保存在 YAML `description`，但不在首頁卡片或
  內頁頁首重複顯示。首頁 hero 與 Objective 導讀不應加回狹窄的 `max-width`，避免繁中過早換行。
- 首次建立技術心智模型的中文名詞需在後面標示英文術語；例如「中心輻射（hub-and-spoke）」。Mermaid
  僅在拓撲、資料流、生命週期或空間關係確實能降低理解成本時使用；每張圖前後都要有能獨立成立的文字。
- domain 卡片以 CCAR-F／CCAR-P 作短代碼，並以完整英文名稱作標題；描述須保留
  「這是依考綱與文件重建的繁體中文教材」。知識樹的 domain／objective 序號由 `app.js` 依目前位置
  動態產生（`1`、`1.1`），不要將顯示序號寫回 YAML；`objective` metadata 仍用於 compiler 考綱檢查。
  預設只展開第一個最外層 domain，深連結則必須自動展開至目標題。
- `curriculum-blueprints/` 是正式教材產生前的非出版設計工件。目前以 `zh-Hant/ccar-f.md` 與
  `zh-Hant/ccar-p.md` 兩棵簡潔故事樹取代逐 Objective 細版設計；兩份檔案完整涵蓋 30／37 個
  objectives。故事樹已依 `ref/docs-ori/` 的原始長文節拍重整，原文只提供敘事、Exam Guide 仍是
  範圍邊界。原文中具有獨立判斷價值的 H2 必須在樹中有對應問題，不能因精簡故事而遺失；目前
  已完成 18／24 章的 H2 層走查，故事樹目前有 187／218 個候選問題。
- CCAO-F／CCDV-F 官方 Exam Guide v1.0 已保存於 `ref/<domain>/official/`，來源 URL 與 SHA-256
  記錄於同目錄 README。`curriculum-blueprints/zh-Hant/ccao-f.md` 與 `ccdv-f.md` 是已核准的出版順序
  骨架；分別完整涵蓋 7 domains／30 objectives 與 8 domains／25 weighted skills。正式教材與 audit
  已生成並加入 manifest；日後重排必須先更新並 review 這兩份故事樹。
- 依使用者決策，舊 `docs/zh-Hant/` 教材已移除；CCAR-F 只依故事樹與 `ref/docs-ori/CCAR-F/` 重建為 187 題、5 domains、30 objectives。
  起草草稿位於 `/tmp/ccar-f-drafts/`，不屬出版物；主審已擋下並修正 Domain 2 重複題與 Domain 4 共用答案。

## 操作命令

- 建置／驗證索引：`python3 scripts/build_curriculum.py`
- 嚴格確認生成物最新：`python3 scripts/build_curriculum.py --check`
- 啟動與 smoke：`./init.sh`
- 網站：`python3 -m http.server 8000`
- 發布包：`python3 scripts/package_site.py && python3 scripts/validate_site.py --dist dist`

## 風險與下一步

- 請勿在沒有完整翻譯內容時將 zh-Hans 或 en domain 加進 manifest。
- 請勿將未完成的 future domain 顯示為已發布；CCAO-F、CCDV-F 已是已發布 domain。
- 新增或大幅重排 CCAO-F／CCDV-F 時，先修改並 review 故事樹，再同步重建 `domain.yml`、知識點、
  audit 與初學者走讀；可用 `scripts/materialize_story_tree.py` 轉換已審稿的暫存草稿，不可讓它產生內容。
- objective coverage 仍不代表 exam readiness；尚未完成 CCAR-F hands-on、CCAR-P 端到端練習和情境評量。
- 下一項功能是 `exam-f-hands-on`；依既有使用者決策，開始前仍須確認實作環境成本。
- CCAR-P 已依故事樹與 `ref/docs-ori/CCAR-P/` 重建為 218 題、7 domains、37 objectives；目前 manifest 發布
  CCAR-F 187 題與 CCAR-P 218 題，共 405 題。Basic 仍依使用者決策暫不重建。
- 新術語表已恢復，`validate_site.py` 改為從 manifest 導出已發布 domain；compiler、網站驗證、發布包與 init 已通過。
