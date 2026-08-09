# 進度日誌

## 目前已驗證狀態

- 日期：2026-08-09
- 儲存庫根目錄：`/home/brad/anthropic-certified`
- 分支：`main`
- 標準啟動與 smoke test：`./init.sh`
- 教材事實來源：`docs/zh-Hant/curriculum.yml`、各 domain 的 `domain.yml` 與 `knowledge/` Markdown。
- 已發布 domain：CCAO-F（178 題／30 objectives）、CCDV-F（261 題／25 weighted skills）、CCAR-F（187 題／30 objectives）、CCAR-P（218 題／37 objectives），共 844 題。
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

## 工作階段 007：全量知識點品質重編

- 依使用者要求，三個獨立代理分別逐點審編 Claude Basic、CCAR-F、CCAR-P；內容僅引用公開
  官方文件，不宣稱或推測未公開 Partner Academy lesson。
- Basic 將六門課改為主題子樹，重寫舊大綱殘段、導覽題與泛用完成標準，保留 284 個知識點。
- CCAR-F 保留 5 個考綱 domain／30 objectives，移除 19 個重複或非教材的 supplemental／備考頁，
  目前為 111 點；Bedrock 敘述改為仍受支援的 `InvokeModel`／`Converse` 原生 API。
- CCAR-P 保留 7 個考綱 domain／37 objectives，將 1.5 拆為多代理分解、交接契約與委派邊界三點，
  並分流重寫 D2–D4 的跨 objective 複製內容，現為 149 點。
- 新增三份逐點 audit，並由 compiler 強制每個發布點有 `approved` 紀錄、至少 100 字正文、無遺留
  導覽題、完全重複題／答案及明顯格式破損。MCP 以已發佈的 2025-11-25 規格為準；2026-07-28 僅為 RC。

## 工作階段 008：多 domain 首頁與閱讀控制

- 首頁改為通用的 domain 入口，移除全域知識點統計與只屬於 Claude 的範圍說明；卡片採 auto-fit
  grid，未來可直接新增其他領域，例如 DevSecOps。
- 恢復三段式字體大小控制（90%、100%、112%）；設定儲存在新的通用 localStorage key，並可讀取
  舊 key 的既有已掌握進度。
- CCAR-P 七個考綱 domain 皆改為繁中名稱；網站目錄顯示 YAML 中的繁中 objective 主題，
  考綱編號僅保留作為資料追蹤欄位。

## 工作階段 009：逐點語意複核

- 依使用者要求，再由三個獨立代理逐點複核 Claude Basic（284）、CCAR-F（111）與
  CCAR-P（149）的「問題—內容」配對；審核標準是初學者能獨立理解，複習者能以題目
  回想觀念，而不是只符合 YAML 或字數格式。
- 移除 Basic 179 個與題目無關的共用補字段、CCAR-P 64 個同類段落，並逐一改寫成該題
  專屬的條件、風險、決策或例子；另外清除 Basic 73 個殘留選型模板。
- CCAR-F 重寫 60 多個泛化問題為有情境的可回想問題；三個 domain 均修正不自然題名、
  殘留英文與未交代前提的敘述。上層抽讀後再補強 MCP Host／Client／Server 的安全責任，
  並將 CCAR-P 的公開考試資訊題目具體化。
- 全量驗收確認 544 點都有稽核紀錄、YAML/H1 一致、至少 100 字正文、無重複題／答案，
  且已知共用模板掃描為零。

## 工作階段 010：初學者順序走讀

- 將驗收標準由「單題合理」提升為「依目錄順序可學習」：三個獨立走讀者分別以零先備、
  具一般軟體常識與具基礎 LLM 知識的讀者假設，走讀 Basic 284、CCAR-F 111、CCAR-P 149 題。
- 新增三份 `*-beginner-walkthrough.yml`，逐題保存前提、術語、銜接與自我回想判定；並由
  compiler 強制每個發布 domain 的走讀 ID 必須精確對映教材樹且結果為通過。
- 修正走讀抓到的舊導覽殘留、提問與答案方向相反、一般英文、未解釋術語與 CCAR-P 的
  `Objective x.y` 目錄佔位字。CCAR-F 明示建議的學習前置能力，且不把它誤稱官方資格。
- 根層再抽讀各 domain 的開始、轉場與結尾；發現的三項殘留問題均已退回修正並完成同型掃描。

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
- 工作階段 007 另通過：三份 audit 的完整對映、答案最短長度掃描（Basic 100、CCAR-F 102、CCAR-P 102）、
  完全重複題／答案掃描、`python3 scripts/package_site.py` 與 `python3 scripts/validate_site.py --dist dist`。
- 工作階段 008：`python3 scripts/build_curriculum.py`、`python3 scripts/validate_site.py`、
  `node --check assets/app.js`、`git diff --check` 通過；Playwright 驗證首頁、字體設定持久化、
  CCAR-P 中文標籤及 390px 無水平溢位通過。
- 工作階段 009：`python3 scripts/build_curriculum.py`、`--check`、`validate_site.py`、
  `node --check assets/app.js`、`package_site.py`、`validate_site.py --dist dist`、`./init.sh` 與
  `git diff --check` 通過；另以程式確認三份 audit 精確覆蓋 544 點、無 H1 不一致、短答、
  完全重複題／答案或已知模板殘留。
- 工作階段 010：compiler 現額外驗證三份初學者走讀報告；全量結果為 Basic 284／284、
  CCAR-F 111／111、CCAR-P 149／149，皆精確對映。`build_curriculum.py`、`--check`、
  `validate_site.py`、`node --check assets/app.js`、`package_site.py`、dist 驗證、`./init.sh`
  與 `git diff --check` 通過。
- 工作階段 011：網站 objective 標籤改為直接顯示繁中學習主題，不再以「學習目標 1.1」等
  編號覆蓋目錄語意。答案的複製深連結改為右上角圖示；文字大小改為四個直接選取的
  `A` 控制（90%、100%、112%、125%）。`node --check assets/app.js`、網站驗證、compiler、
  發布包、localhost 靜態服務與 diff 檢查通過。

## 工作階段 012：恢復既有網站視覺語言

- 依使用者對既有公開網站的視覺偏好，首頁與閱讀頁恢復暖白底、青綠重點色、細邊框卡片與
  緊湊的上方工具導覽列；同時保留可擴充多 domain 的卡片入口、搜尋與新的閱讀功能。
- 品牌列改回「知識地圖」與 `KNOWLEDGE DOMAINS` 輔助標示；工具列保留所有 domain、搜尋、術語表
  和四個可辨識大小的 `A` 按鈕。複製深連結仍是答案右上角的圖示，避免干擾閱讀。
- 在本機服務以 Playwright 驗證桌面與 390px 行動版；行動版無水平溢位，四個按鈕的實際字級為
  11、13、15、17px。
- 程式碼區塊採回既有閱讀頁的樣式：深色面板、語言標籤與右上角複製按鈕；內層 `<code>` 明確使用
  透明底與高對比字色，避免再誤繼承行內程式碼的淺底而無法閱讀。

## 工作階段 013：CCAR-F／CCAR-P 教學故事樹

- 依使用者決策將藍圖方法由逐 Objective 技術設計收斂為兩份 domain 級 Markdown 故事樹；只保留
  Domain 主線、Objective 導讀、依序概念群、原子問題與必要的綜合判斷。
- 建立 `curriculum-blueprints/zh-Hant/ccar-f.md` 與 `ccar-p.md`。CCAR-F 以單一代理迴圈為起點，
  走到工具、Claude Code、結構化輸出與可靠性；CCAR-P 從業務問題一路走到架構、整合、評估、
  治理、生命週期及團隊營運。
- 移除先前未提交的 CCAR-F 1.1–1.7 細版草稿，避免同時存在兩套藍圖流程。正式 `domain.yml`
  與知識點 Markdown 均未修改。
- 程式比對確認故事樹完整包含 CCAR-F 30／30 與 CCAR-P 37／37 objectives，各出現一次，且巢狀
  清單沒有奇數層縮排。
- 使用者指出「概念群」不能只是現有問題的分類標籤後，改以 `ref/docs-ori/` 原始長文的 H2 順序
  恢復故事節拍；原文提供導入、因果與收束，Exam Guide／正式 `domain.yml` 仍決定範圍。
- 修訂版 CCAR-F 目前為 346 行／187 個候選問題，CCAR-P 為 412 行／218 個候選問題；新增問題是藍圖
  候選，不代表已發布知識點或通過內容審查。目前功能維持 `in_progress`，等待使用者走讀。
- 使用者再指出「三種多代理拓撲」等中層細節仍遺失，因此藍圖規則補為：原文每個具有獨立判斷
  價值的 H2 必須對應一個樹中問題，只有解釋同一問題的 H3／案例才留在答案。CCAR-F Domain 1
  已補回三種拆解模式、扇出／扇入、三種拓撲、交接驗證、狀態分層、檢查點與優雅降級。
- 完成一次原始長文章節走查：CCAR-F 18 章／121 個實質 H2、CCAR-P 24 章／139 個實質 H2；補回
  五種工作流程模式、MCP 正式環境、評估資料集、OpenTelemetry Span 階層、延遲最佳化順序、
  憲法式分類器、安全保證生命週期、NIST AI RMF、需求分類與團隊安全預設等遺漏的判斷框架。

## 工作階段 018：依核准故事樹發布 CCAO-F／CCDV-F

- 使用者完成兩份故事樹 review 後，兩位 `gpt-5.6-luna` 子代理分別只在 `/tmp/ccao-f-drafts/` 與
  `/tmp/ccdv-f-drafts/` 起草 178／261 個知識點；主審以實際抽讀拒絕跨題共用段落、題目插值回填、
  技術題答非所問與完全重複正文，修正後才寫入 `docs/zh-Hant/`。
- 新增 `scripts/materialize_story_tree.py`，只把已核准故事樹的 domain、objective、概念群與問題順序
  轉為 `domain.yml`；它不產生教材文字。新 domain 各有逐點品質 audit 與初學者順序走讀。
- CCAO-F 已發布 7 domains／30 objectives／178 題；CCDV-F 已發布 8 domains／25 weighted skills／261 題。
  CCDV-F 的資料安全樹明確保留個人識別資訊（PII）的最小化、遮罩、代碼化與保存限制。
- compiler 現明確驗證 CCAO-F 的 30 objectives 和 CCDV-F 的 25 weighted skills；繁中 manifest 現發布
  四個 domain、844 個知識點。
- 驗證通過：`build_curriculum.py`、`--check`、`validate_site.py`、`node --check assets/app.js`、
  `package_site.py`、`validate_site.py --dist dist`、`./init.sh` 與 `git diff --check`。

## 工作階段 019：精簡首頁學習入口

- 首頁 hero 移除「每個 domain 都有自己的知識樹、術語與學習進度」的系統狀態描述；domain 卡片則只
  顯示課程摘要，不重複顯示「依考綱與文件重建」的教材性質免責文字。domain 閱讀頁仍保留完整描述。
- `node --check assets/app.js`、`validate_site.py`、compiler `--check`、`./init.sh` 與 `git diff --check`
  通過。

## 工作階段 020：修復 CCAO-F 1.1 概念群 A 截斷內容

- 主審發現 CCAO-F 1.1 的三個提示基礎點含有先前草稿殘留的截斷片段，並依
  `ref/CCAO-F/en/2.1 Writing Prompts Claude Understands.txt` 重寫為完整的背景、明確任務與輸出格式教學。
- `build_curriculum.py`、`--check`、`validate_site.py`、`./init.sh` 與 `git diff --check` 通過。

## 工作階段 021：去除 CCAO-F 1.1 重複範例

- 走讀發現 1.1 的六個後續知識點仍重複使用同一個客訴案例，且含先前草稿的截斷模板。已將
  1.1 的九個點逐題改為各自的教學例子：主管摘要、會議紀錄、零樣本分類、邊界案例、風格設定與
  模糊會議需求等；保留客訴案例僅作 1.1.1 的整體提示示範。
- `build_curriculum.py`、`--check`、`validate_site.py`、`./init.sh` 與 `git diff --check` 通過。

## 工作階段 022：CCAO-F／CCDV-F 全量內容重審

- 使用者要求不只檢查例子，而是逐一確認 CCAO-F 與 CCDV-F 移除重複後仍能獨立回答問題。基線掃描
  發現 CCAO-F 有 105 篇非句號結尾的截斷正文及大量模板；CCDV-F 無截斷，但有 28 篇內容過短與模板／
  重複群組。
- 已逐點重寫 CCAO-F Domain 1 的 32 題（Objectives 1.1–1.4），移除模板、截斷片段與重複客訴例子；
  Domain 1 的模板與未結束句掃描為零。CCAO-F Domain 2 Objective 2.1 的 6 題也已重寫。
- 兩份唯讀逐檔報告分別保存於 `/tmp/ccao-remaining-audit.yml`（D2–D7：136/146 須重寫）與
  `/tmp/ccdv-full-audit.yml`（200/261 須重寫）；它們是後續逐 objective 修正順序的依據，不是完成證據。
- 完成後，`docs/zh-Hant/audits/ccao-f-content-review.yml` 與 `ccdv-f-content-review.yml` 分別保存
  178／261 點的逐檔後審；兩者均為全數 pass。全量掃描確認兩個 domain 均無重複段落、重複句群、
  模板或未結束句。
- compiler 現驗證兩份後審的路徑、結果、審查說明與每篇 Markdown 的 SHA-256；內容一旦變動，
  必須重做對應點審核。`build_curriculum.py`、`--check`、`validate_site.py`、JavaScript、發布包、
  dist 驗證、`./init.sh` 與 `git diff --check` 均通過。

## 工作階段 023：發布 Objective 導讀並微調閱讀頁

- 比對 `ref/CCAO-F/en`、`ref/CCDV-F/en` 與已發布教材後，確認原課程的概念細節大致保留；主要敘事缺口是
  已核准故事樹中的 Objective 導讀未進入正式網站。
- `scripts/materialize_story_tree.py` 現解析並保存 Objective 的 `intro`；以 `--sync-intros` 將 CCAO-F
  的 30 個、CCDV-F 的 25 個、CCAR-F 的 30 個與 CCAR-P 的 37 個導讀寫入各自 `domain.yml`，不修改任何
  知識點 Markdown 或加入段落銜接文字。
- 網站在展開 Objective 後、概念群之前顯示導讀；導讀取消過窄的字元寬度限制，首頁 hero 也可使用主內容全寬。
  內頁頂端僅顯示課程摘要，不再重複顯示教材性質免責說明。
- 驗證通過：`py_compile scripts/materialize_story_tree.py`、`node --check assets/app.js`、compiler、
  `--check`、`validate_site.py`、`./init.sh` 與 `git diff --check`。

## 工作階段 024：首次術語與拓撲圖的教材表達

- 依使用者對 CCAR-F「中心輻射、管線與點對點三種多代理拓撲」的走讀回饋，改為三個各自有中文／英文
  術語、資料流、優勢與失效模式的並列定義，再提供僅描繪通訊方向的小型 Mermaid 圖，最後才給選型判準。
- 補強 `AUTHORING.md`：首次建立技術心智模型的中文名詞要附英文；Mermaid 僅用於拓撲、資料流、生命週期
  或空間關係確實更清楚的情況，且文字離開圖仍必須完整可理解。

## 已知限制與下一步

## 工作階段 026：上層概念與模組的掌握標示

- 知識樹的每個概念群與模組現在會彙總所有後代知識點：尚未全數完成時顯示「已掌握 x / y」，全部完成後顯示「✓ 已掌握」並使用青綠重點色。
- 仍只以使用者手動標記的知識點為完成依據；上層標示是彙總結果，沒有把教材覆蓋率或閱讀行為誤稱為 exam readiness。
- `node --check assets/app.js`、`validate_site.py`、`./init.sh`、`git diff --check` 通過；本機 HTTP 的 Playwright smoke test 覆蓋桌面、390px 行動版與鍵盤開啟知識點。

## 工作階段 025：CCAO-F 呈現品質重審

- 兩位 Luna 在隔離目錄依主審規格重寫 CCAO-F 全部 178 點；主審後才以 H1 不變的 promotion script 合併。
- 比較與多項清單改為表格／條列（62 點）；首次技術名詞補上英文；僅「蒐集→處理→整合」因資料流與回補路徑需要，加入一張 Mermaid，文字仍能獨立理解。
- 更新 CCAO-F 內容審查雜湊。compiler、網站、發布包、dist、init 與 diff 檢查均通過。

- 目前只有繁體中文；簡體中文與英文需各自完成整個 domain 後再加入語系 manifest。
- CCAO-F、CCDV-F 已依核准故事樹發布；內容仍需隨公開官方文件演進持續維護。
- 內容仍是依公開文件重建，不是 Partner Academy 私有 lesson 翻譯。
- Lab、端到端練習與情境題／模擬考仍未開始；下一優先級為 `exam-f-hands-on`，但開始前需再次確認環境成本。

## 工作階段 014：封存舊教材並重建 CCAR-F

- 依使用者決策，舊 `docs/zh-Hant/` 教材已移除；重建工作只使用故事樹與 `ref/docs-ori/`，不保留舊版封存。
- 以已提交的 CCAR-F 故事樹為順序骨幹、`ref/docs-ori/CCAR-F/` 為敘事與細節來源，三位 `gpt-5.6-luna` 起草者在 `/tmp` 撰寫草稿；主審以題目順序、H1、100 字下限與完全重複答案檢查後才落入正式目錄。
- 新 `docs/zh-Hant/ccar-f/` 有 187 個知識點、5 個 exam domains、30 個 objectives 與概念群節點；草稿曾抓到 Domain 2 的重複題與 Domain 4 的泛用答案，均在暫存區退回修正後才採用。
- 已建立 CCAR-F 新版逐點品質 audit 與初學者順序走讀；`python3 scripts/build_curriculum.py` 與 `--check` 在單一已發布 CCAR-F manifest 下通過。
- 重建期間依使用者決策不支援網站：Basic、CCAR-P、Glossary 與完整 manifest 尚未建立，故 `validate_site.py`／`init.sh` 預期暫時失敗；不得將此狀態標為完成。

## 工作階段 015：重建 CCAR-P 並恢復雙 domain 網站契約

- 三位 `gpt-5.6-luna` 起草者依 `curriculum-blueprints/zh-Hant/ccar-p.md` 與 `ref/docs-ori/CCAR-P/` 撰寫 218 個暫存草稿；主審全量確認 7 domains／37 objectives、H1 順序、100 字下限，以及題目／答案完全重複均為零。
- 產生新的 `docs/zh-Hant/ccar-p/`、逐點品質 audit 與初學者走讀；現有繁中 manifest 發布 CCAR-F 187 題與 CCAR-P 218 題，共 405 題。
- 建立新的繁中術語表，並將網站驗證改為依 manifest 中實際 published domain 驗證，避免把已移除的 Basic 寫死成必要項目。
- `build_curriculum.py`、`--check`、`validate_site.py`、`node --check assets/app.js`、`./init.sh`、`package_site.py`、dist 驗證與 `git diff --check` 通過。Shell 無法連上使用者宣稱已開啟的 8000 服務，未將此當作內容或發布驗證失敗。

## 工作階段 016：修正 domain 卡片與動態知識樹編號

- CCAR-F／CCAR-P 的資料卡片現在以短代碼作 kicker，標題改為完整英文名稱，避免連續顯示兩次相同縮寫；描述保留「這是依考綱與文件重建的繁體中文教材」的範圍說明。
- `assets/app.js` 依現有樹狀位置產生 domain 與 objective 顯示序號（例如 `1`、`1.1`），不以 YAML 的 objective metadata 當作介面序號；metadata 仍保留給 compiler 的官方考綱完整性檢查。初次進入 domain 時只展開第一個最外層 domain；深連結仍會展開其完整祖先路徑。
- `python3 scripts/build_curriculum.py`、`node --check assets/app.js`、`python3 scripts/validate_site.py`、`./init.sh` 與 `git diff --check` 通過。執行環境無法連上使用者已啟動的瀏覽器側 8000 server，未重啟該服務。

## 工作階段 017：CCAO-F／CCDV-F 教學故事樹

- 下載並保存官方 CCAO-F 與 CCDV-F Exam Guide v1.0；兩份均為 2026 年 7 月生效的 8 頁 PDF，
  來源 URL 與 SHA-256 記錄於各自 `ref/<domain>/official/README.md`。
- 建立 `curriculum-blueprints/zh-Hant/ccao-f.md`：以官方 7 domains／30 objectives 限定範圍，
  並以 `ref/CCAO-F` 66 個實質課程章節恢復教學節拍，目前有 178 個候選問題。
- 建立 `curriculum-blueprints/zh-Hant/ccdv-f.md`：以官方 8 domains／25 weighted skills 限定範圍，
  並以 `ref/CCDV-F` 29 個實質課程章節恢復教學節拍，目前有 261 個候選問題。
- 兩份藍圖均附來源邊界與覆蓋／排除核對；Welcome、Quick Check-In、Practice Exam 與 Bonus
  等行政或評量內容不轉成知識點。機械檢查確認 objective／skill 數量完整、題目零重複、縮排合法。
- 當時功能維持 `in_progress` 等待使用者 review；其後已於工作階段 018 核准並發布，詳見後續紀錄。
