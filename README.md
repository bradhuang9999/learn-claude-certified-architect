# Claude Knowledge

這是一個純靜態的繁體中文 Claude 知識點學習系統。教材以「簡短問題 → 可展開答案」
組成，不再以長篇章節或 EPUB 發布。

## 教材目錄

- `docs/zh-Hant/curriculum.yml`：語系與 domain manifest。
- `docs/zh-Hant/<domain>/domain.yml`：每個 domain 的獨立樹狀目錄。
- `docs/zh-Hant/<domain>/knowledge/`：原子知識點 Markdown；每檔第一個 H1 是問題。
- `docs/zh-Hant/curriculum.json`：由 compiler 產生、供靜態網站載入的索引。

目前發布 Claude Basic、CCAR-F、CCAR-P。CCAO-F 與 CCDV-F 已有資料骨架，但在沒有
公開 Study Guide 與教材前不會出現在網站。

## 本機閱讀與驗證

```bash
python3 scripts/build_curriculum.py
python3 -m http.server 8000
```

開啟 `http://localhost:8000/`。完整驗證：

```bash
./init.sh
python3 scripts/package_site.py
python3 scripts/validate_site.py --dist dist
```

完成狀態只存在瀏覽器本機，並以「手動標記已掌握」的知識點計算；不會從舊網站遷移。
