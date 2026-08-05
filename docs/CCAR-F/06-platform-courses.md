# CCAR-F 雲端交付平台：Google Cloud 與 AWS

> 對應官方備考列出的 Claude 於 Google Cloud 與 Claude 與 Amazon Bedrock。
> 官方文件查核日期：2026-07-29。

Claude 的核心訊息、提示詞、工具使用與 RAG 概念跨平台相通，但交付路由
會改變身分驗證、計費、網路邊界、模型識別碼、區域、配額和
功能可用性。架構師不能只看模型名稱，也要確認企業治理需求由哪個平台承擔。

## 學習成果

完成本章後，你應能：

- 比較直接 Claude API、合作夥伴營運的雲端與 Anthropic 營運的雲端路由；
- 說明 Google Cloud Vertex AI 與 Amazon Bedrock 的身分和治理邊界；
- 在模型、區域、資料駐留、功能可用性和採購間取捨；
- 避免把某一平台的 SDK、模型 ID 或功能支援套用到另一平台。

## 共用的 Claude 應用層

不論交付路由，應用設計仍需要：

- 明確提示詞和成功準則；
- 訊息與多輪狀態管理；
- 工具結構描述、執行階段執行和錯誤；
- RAG 的分塊、檢索、依據連結與評估；
- 上下文、快取、成本和延遲管理；
- 最小權限、日誌記錄和人工控制。

雲端平台不會自動修正錯誤提示詞、低品質檢索或缺少驗證。它提供身分、
網路、計費、區域部署與部分受管理服務；應用程式可靠性
仍由解決方案團隊負責。

## Google Cloud 上的 Claude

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

## AWS 上的 Claude

### 三種容易混淆的 AWS 路由

截至查核日期，AWS 上至少要區分：

1. **Claude 在 Amazon Bedrock**：AWS 管理的基礎設施、AWS 原生身分
   與計費，較新的使用介面使用訊息 API 形式。
2. **舊版 Bedrock 整合**：使用 `InvokeModel`／`Converse` 和以 ARN 版本化的
   模型識別碼；仍可用，但功能和模型支援不完全相同。
3. **Claude 平台於 AWS**：Anthropic 營運，但部署於 AWS 並可走 AWS
   Marketplace 商務路徑，通常更接近第一方功能時程。

考題若只說 Amazon Bedrock，應依題目指定的 API、模型識別碼和現有環境
判斷，不能把三者視為同一端點。

### 驗證與授權

Bedrock 一般使用 AWS IAM 角色、短期認證資訊和 SigV4 或平台支援的短期詞元。
正式環境工作負載應使用角色而非硬編存取金鑰。最小權限政策需要限制
可呼叫的模型／推論設定檔、動作和區域。

### 跨區域推論

推論設定檔可將請求路由到多個目的地區域，提高吞吐量和尖峰
韌性。全球設定檔追求更廣泛容量；地理區域設定檔將路由限制在 US、EU、
APAC 等指定地理區域，更適合資料駐留要求。

使用跨區域時要同步檢查：

- 來源和所有可能目的地區域；
- IAM 權限；
- AWS 組織服務控制政策；
- 提示詞／完成在目的地區域處理或保留的政策；
- 配額、輸出詞元配額消耗與成本；
- 組織是否允許該 geographic 邊界。

若任一必要目的地被 SCP 阻擋，設定檔可能整體失敗。提高吞吐量的設計不能
跳過合規審查。

### 課程能力範圍

官方課綱涵蓋：

- 以 AWS SDK 或 Anthropic 客戶端呼叫 Bedrock；
- 多輪、串流和結構化擷取；
- 提示詞評估；
- 自訂工具和多步驟工作流程；
- RAG、嵌入向量、語意與 BM25 混合搜尋；
- MCP、Claude Code、電腦使用；
- 提示詞快取、圖像處理和支援的推理功能。

這些應用程式模式與 Google Cloud 課程高度重疊；真正需要額外學習的是 AWS
身分、區域、推論設定檔、模型生命週期和功能矩陣。

## 交付路由決策

| 條件 | 較可能的起點 | 仍需驗證 |
|---|---|---|
| 已全面採用 GCP IAM、Vertex 與統一計費 | Claude 於 Vertex AI | 模型位置、配額、功能同等性。 |
| 已全面採用 AWS IAM、Bedrock 與 AWS 治理 | Claude 在 Bedrock | API 使用介面、推論設定檔、區域政策。 |
| 需要最新第一方 API 功能 | 直接 Claude API 或相應 Anthropic 營運路由 | 商務條款、網路和合規。 |
| 需要既有雲端採購與承諾支出 | 對應 cloud 路由 | 真實成本、SLA 與功能差異。 |
| 嚴格資料駐留 | 可限制地理區域的合規路由 | 實際處理／保留政策區域和政策。 |

文字結論是：先用治理、資料邊界和採購排除不合格路由，再比較
模型、功能、延遲、配額和成本。個人熟悉度不是企業架構的充分理由。

## 常見失敗模式

- 把直接 API 模型 ID 直接用在 Bedrock 或 Vertex。
- 認為合作夥伴平台與第一方 API 同日支援全部功能。
- 使用跨區域推論，卻未檢查目的地區域和 SCP。
- 為方便把 AWS 存取金鑰或 GCP 服務帳戶金鑰放進來源控制。
- 只比較每詞元價格，不計網路傳輸、provisioned 吞吐量、日誌記錄和營運成本。
- 誤以為雲端受管理服務會自動提供應用層級依據連結和評估。

## 本章摘要

Claude 的應用程式架構可跨交付路徑重用，但雲端整合
不是換一個端點就完成。Vertex AI 依 Google Cloud 專案、位置和 IAM 運作；
Amazon Bedrock 依 AWS IAM、API 使用介面、模型識別碼和推論設定檔運作。
架構師要以治理、駐留、功能可用性、吞吐量和採購
共同選擇平台，並在部署當下查核最新官方功能矩陣。

## 官方來源

- [Claude API overview](https://platform.claude.com/docs/en/api/overview)
- [Anthropic Claude models on Vertex AI](https://cloud.google.com/vertex-ai/generative-ai/docs/partner-models/use-claude)
- [Claude in Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock)
- [Legacy Amazon Bedrock 整合](https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock-legacy)
- [Amazon Bedrock 跨區域 inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html)
- [CCAR-F 官方備考課程](README.md#官方-ccar-f-prep-courses)

[上一領域：上下文管理](05-context-reliability/5-0-overview.md)｜
[返回 CCAR-F 索引](README.md)｜[下一章：官方備考範圍](07-official-preparation.md)
