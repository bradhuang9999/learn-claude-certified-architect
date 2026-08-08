# 知識點教材編寫與出版規格

教材事實來源是 `docs/zh-Hant/`。每個發布中的 domain 必須有自己的 `domain.yml`，
以樹狀方式列出課程、exam domain、objective、主題與知識點。網站與出版包都由
`curriculum.json` 讀取；該檔案必須由 `python3 scripts/build_curriculum.py` 產生。

## 知識點格式

- 一個 Markdown 檔只回答一個簡短問題，第一個 H1 必須是該問題。
- 問題文字必須與 `domain.yml` 的 `question` 相同。
- 正文以自然繁體中文說明概念、條件、選型與失敗模式；必要產品名、API、協定與英文
  考試術語保留英文，首次出現附中文意義。
- 不要使用章節導覽、上一頁／下一頁、重複學習目標或 EPUB 專用文字。
- 若一段內容能拆成兩個可獨立回想的問題，就拆開；不可把多個無關概念塞進同一答案。
- 圖、Mermaid、表格與程式碼前後必須有文字說明，讓答案離開視覺元件仍可理解。

## 考綱與來源邊界

- CCAR-F 與 CCAR-P 的樹狀 objective 以當期公開 Exam Guide 為範圍邊界；編譯器檢查
  分別有 30 與 37 個 objective。
- `domain.yml` 的 guide 欄位記錄指南名稱、版本與網址；不要求逐知識點 source-id。
- 技術內容仍應依公開 Anthropic、Claude Platform、Claude Code、MCP、Engineering、
  Research、Cookbook 與 SDK 文件撰寫。
- Partner Academy 未公開的 lesson body 不得被描述成已翻譯或引用。
- objective coverage 不是 exam readiness；Lab、題庫與模擬考要另行追蹤。

## 發布前

1. 執行 `python3 scripts/build_curriculum.py`。
2. 執行 `python3 scripts/build_curriculum.py --check` 與 `python3 scripts/validate_site.py`。
3. 實際以本機 HTTP server 檢查受影響的樹狀展開、深連結、鍵盤操作與行動版。
4. 執行 `python3 scripts/package_site.py` 和 `python3 scripts/validate_site.py --dist dist`。
