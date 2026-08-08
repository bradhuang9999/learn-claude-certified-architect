# JSON 輸出與嚴格工具使用如何分工？

目前 Claude 平台的結構化輸出包含：

- **JSON 輸出**：透過 `output_config.format` 約束最終回應符合 JSON Schema。
- **嚴格工具使用**：在工具定義設定 `strict: true`，保證工具名稱與輸入參數
  符合結構描述。

前者控制「Claude 最後說什麼」，後者控制「Claude 如何呼叫函式」。兩者可同時使用，
但解決不同問題。
