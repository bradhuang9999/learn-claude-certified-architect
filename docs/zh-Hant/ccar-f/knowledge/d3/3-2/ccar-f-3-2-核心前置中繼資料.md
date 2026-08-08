# Skill 的核心前置中繼資料有哪些？

常見欄位包括：

- `name` 和 `description`：協助使用者及模型發現用途；
- `argument-hint` 或 `arguments`：說明必要參數；
- `disable-model-invocation`：只允許使用者手動啟動；
- `user-invocable`：是否顯示在使用者選單；
- `allowed-tools`：Skill 活躍時預先核准哪些工具；
- `model`：該輪次使用的模型；
- `context: fork`：在隔離子代理上下文執行；
- `agent`：分支時採用的代理類型。

`allowed-tools` 是預先核准，而不是完整拒絕列出。未列出的工具仍受一般權限
設定控制；若必須禁止工具，應在權限加入拒絕規則。程式碼庫中的 Skill
可能為自己預先核准高權限工具，因此接受工作空間信任前必須審查。
