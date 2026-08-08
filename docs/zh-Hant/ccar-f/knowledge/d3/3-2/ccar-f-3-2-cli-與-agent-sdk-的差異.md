# CLI 與 Agent SDK 的差異是什麼？

Claude Code CLI 支援 `SKILL.md` 的 `allowed-tools`。透過 Agent SDK 使用 Skills 時，
前置中繼資料的 `allowed-tools` 不負責工具限制；SDK 應用程式應用查詢 options 的
`allowedTools` 和權限 callback 控制。考試情境若明確說明 SDK 或 CLI，不能把兩者
設定方式混用。
