# 交付方式是什麼？

Google Cloud 透過 Vertex AI Model Garden 提供 Anthropic Claude 合作夥伴模型。它們是
受管理、無伺服器 API，不需自行佈建模型基礎設施。應用呼叫 Vertex AI
端點，使用 Google Cloud 專案、位置與身分。

驗證通常依 Application Default 認證資訊、服務帳戶或工作負載
身分；正式環境不應把長期服務帳戶金鑰寫入程式碼。IAM 應只授予需要的
模型呼叫和相關資源權限。
