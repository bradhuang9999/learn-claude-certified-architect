# Google Cloud 上的 Claude是什麼？

### 交付方式

Google Cloud 透過 Vertex AI Model Garden 提供 Anthropic Claude 合作夥伴模型。它們是
受管理、無伺服器 API，不需自行佈建模型基礎設施。應用呼叫 Vertex AI
端點，使用 Google Cloud 專案、位置與身分。

驗證通常依 Application Default 認證資訊、服務帳戶或工作負載
身分；正式環境不應把長期服務帳戶金鑰寫入程式碼。IAM 應只授予需要的
模型呼叫和相關資源權限。

### 課程能力範圍

官方課綱要求理解：

1. 透過 Vertex AI 與 Anthropic SDK 設定並驗證 Claude。
2. 依智慧能力、速度和成本選擇模型。
3. 以客觀指標建立提示詞評估。
4. 實作網頁搜尋、檔案操作與自訂工具呼叫。
5. 以分塊、嵌入向量、語意或混合搜尋建立 RAG。
6. 使用引用、提示詞快取與模型支援的推理能力。
7. 用 MCP 連接外部服務。
8. 為固定步驟選工作流程，為開放問題選代理。

### Vertex AI 架構考量

模型可用性和支援區域會隨版本改變。部署前要查核：

- 目標模型是否在所需位置可用；
- 隨需或佈建式吞吐量是否符合 SLA；
- project 配額與區域容量；
- 請求—回應日誌是否啟用及其資料治理影響；
- VPC、服務邊界、稽核日誌和 CMEK 等企業控制；
- Claude 功能在 Vertex AI 的支援時間是否和直接 API 相同。

合作夥伴營運平台的功能發布可能晚於直接 API。不能因 Anthropic
文件宣布新功能就假設 Vertex 端點已支援。
