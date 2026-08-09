# 知識點教材編寫與出版規格

教材事實來源是 `docs/zh-Hant/`。每個發布中的 domain 必須有自己的 `domain.yml`，
以樹狀方式列出課程、exam domain、objective、主題與知識點。網站與出版包都由
`curriculum.json` 讀取；該檔案必須由 `python3 scripts/build_curriculum.py` 產生。

## 知識點格式

- 一個 Markdown 檔只回答一個簡短問題，第一個 H1 必須是該問題。
- 問題文字必須與 `domain.yml` 的 `question` 相同。
- 正文以自然繁體中文說明概念、條件、選型與失敗模式；必要產品名、API、協定與英文
  考試術語保留英文，首次出現附中文意義。中文譯名首次建立新的技術心智模型時，也應在後面
  以括號附上英文術語，例如「中心輻射（hub-and-spoke）」。
- 每一個答案至少要有清楚定義，並交代一項可用來判斷或行動的資訊：適用條件、選型取捨、
  失敗風險或簡短例子。正文（不含 H1）至少 100 個可見字元；這是下限，不以篇幅取代清楚度。
- 不要使用章節導覽、上一頁／下一頁、重複學習目標或 EPUB 專用文字。
- 若一段內容能拆成兩個可獨立回想的問題，就拆開；不可把多個無關概念塞進同一答案。
- 圖、Mermaid、表格與程式碼前後必須有文字說明，讓答案離開視覺元件仍可理解。只有拓撲、
  資料流、生命週期或多個項目的空間關係會因視覺化而明顯更清楚時才加入 Mermaid；不能把它當成
  每個知識點的裝飾或取代並列文字定義。

## 考綱與來源邊界

- CCAR-F 與 CCAR-P 的樹狀 objective 以當期公開 Exam Guide 為範圍邊界；編譯器檢查
  分別有 30 與 37 個 objective。
- `domain.yml` 的 guide 欄位記錄指南名稱、版本與網址；不要求逐知識點 source-id。
- 每個發布 domain 必須有 `docs/zh-Hant/audits/<domain>.yml`：逐點列出 `id`、`approved`
  狀態與具體 `review_note`，並記錄本輪採用的公開官方來源與稽核日期。這是內容品質的
  可追溯紀錄，不等同於私有課程的來源索引。
- 每個發布 domain 也必須有 `docs/zh-Hant/audits/<domain>-beginner-walkthrough.yml`：以明確的
  初學者讀者假設，依 `domain.yml` 順序逐點檢查前提、術語首次解釋、相鄰銜接與自我回想性。
  報告中的知識點 ID 必須精確對映目錄，且每點都要有通過結果與走讀註記；這份紀錄不能由
  字數或 YAML 格式檢查取代。
- 技術內容仍應依公開 Anthropic、Claude Platform、Claude Code、MCP、Engineering、
  Research、Cookbook 與 SDK 文件撰寫。
- Partner Academy 未公開的 lesson body 不得被描述成已翻譯或引用。
- objective coverage 不是 exam readiness；Lab、題庫與模擬考要另行追蹤。

## 發布前

1. 執行 `python3 scripts/build_curriculum.py`。
2. 執行 `python3 scripts/build_curriculum.py --check` 與 `python3 scripts/validate_site.py`。
3. 實際以本機 HTTP server 檢查受影響的樹狀展開、深連結、鍵盤操作與行動版。
4. 執行 `python3 scripts/package_site.py` 和 `python3 scripts/validate_site.py --dist dist`。
