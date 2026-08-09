# Claude Knowledge 工作規則

本檔與 `AGENTS.md` 同步；若有衝突以 `AGENTS.md` 為準。

- 教材事實來源為 `docs/zh-Hant/` 的 domain YAML 與知識點 Markdown。
- `docs/zh-Hant/curriculum.yml` 是語系 manifest；每個 domain 的 `domain.yml` 是獨立目錄。
- `scripts/build_curriculum.py` 驗證 YAML、問題 H1、檔案目標與 CCAR-F／CCAR-P objective
  計數、逐點品質稽核、短答與完全重複，並產生 `curriculum.json`。
- 每個發布 domain 的 `docs/zh-Hant/audits/<domain>.yml` 必須逐點對應目前的 YAML，記錄公開
  來源、稽核日期與 `approved` 狀態；不以此推測未公開 Partner Academy lesson。
- 網站是純靜態應用，讀取產生的 JSON；不在瀏覽器解析 YAML，並將逐點掌握狀態彙總到上層概念與模組。
- 目前只有 `zh-Hant`；簡中／英文必須完成整個 domain 才能發布。CCAO-F／CCDV-F、CCAR-F 與 CCAR-P
  均為已發布 domain。
- 教材不是 Partner Academy 私有 lesson 的翻譯，objective coverage 也不代表 exam readiness。
- EPUB 已由使用者要求移除，不得重新加入。

每次開始依序讀取 `claude-progress.md`、`feature_list.json`，執行 git 狀態與 `./init.sh`。
一次只處理一項功能；結束前更新三份持久工件，執行 `./init.sh`、功能驗證、
`git diff --check`，再建立本地提交但不推送。
