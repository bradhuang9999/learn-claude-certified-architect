# Claude Architect 中文學習網站

這是一個純靜態、無前端建置步驟的三階段學習網站。教材正文仍以 `docs/` 中的
Markdown 為唯一來源，網站會在瀏覽器中解析 `docs/BOOK.md` 建立 Basic、CCAR-F
與 CCAR-P 導覽。

## 本機閱讀

瀏覽器基於安全限制，不能直接用 `file://` 讀取 Markdown。請在 repository 根目錄執行：

```bash
python3 -m http.server 8000
```

然後開啟 `http://localhost:8000/`。

## 驗證

```bash
python3 scripts/validate_site.py
node --check assets/app.js
```

## 建立可部署靜態包

下列指令會重新建立 `dist/`，只放入網站 assets 與 `docs/`，不會包含 `ref/` PDF：

```bash
python3 scripts/package_site.py
python3 scripts/validate_site.py --dist dist
python3 -m http.server 8000 --directory dist
```

`dist/` 可直接上傳至任何靜態網站服務。進度、書籤與最後閱讀位置只保存在目前
瀏覽器的 `localStorage`。

## 建立聽讀版 EPUB

`epub/` 內的版本以朗讀為主要目標：表格會轉成逐列敘述、條列加入順序提示、
網址只保留來源名稱，程式碼與圖形則改為聽讀提示。重新產生 Markdown 與 EPUB：

```bash
python3 scripts/build_listening_epub.py
```

輸出檔案：

- `epub/claude-architect-listening-edition.md`
- `epub/claude-architect-listening-edition.epub`
