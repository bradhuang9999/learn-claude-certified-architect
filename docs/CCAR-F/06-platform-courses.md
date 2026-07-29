# CCAR-F 雲端交付平台：Google Cloud 與 AWS

> 對應官方 prep list 的 Claude on Google Cloud 與 Claude with Amazon Bedrock。  
> 官方文件查核日期：2026-07-29。

Claude 的核心 Messages、prompt、tool use 與 RAG 概念跨平台相通，但 delivery route
會改變 authentication、billing、network boundary、model identifier、region、quota 和
feature availability。架構師不能只看模型名稱，也要確認企業治理需求由哪個平台承擔。

## 學習成果

完成本章後，你應能：

- 比較 direct Claude API、partner-operated cloud 與 Anthropic-operated cloud route；
- 說明 Google Cloud Vertex AI 與 Amazon Bedrock 的 identity 和治理邊界；
- 在 model、region、data residency、feature availability 和 procurement 間取捨；
- 避免把某一平台的 SDK、model ID 或 feature support 套用到另一平台。

## 共同的 Claude application layer

不論 delivery route，應用設計仍需要：

- 明確 prompt 和 success criteria；
- Messages 與 multi-turn state 管理；
- tool schemas、runtime execution 和 errors；
- RAG 的 chunking、retrieval、grounding 與 evaluation；
- context、caching、cost 和 latency 管理；
- least privilege、logging 和 human control。

雲端平台不會自動修正錯誤 prompt、低品質 retrieval 或缺少 validation。它提供 identity、
network、billing、regional deployment 與部分 managed services；application reliability
仍由 solution team 負責。

## Google Cloud 上的 Claude

### 交付方式

Google Cloud 透過 Vertex AI Model Garden 提供 Anthropic Claude partner models。它們是
managed、serverless APIs，不需自行 provision model infrastructure。應用呼叫 Vertex AI
endpoint，使用 Google Cloud project、location 與 identity。

Authentication 通常依 Application Default Credentials、service account 或 workload
identity；production 不應把長期 service-account key 寫入程式碼。IAM 應只授予需要的
model invocation 和相關資源權限。

### 課程能力範圍

官方課綱要求理解：

1. 透過 Vertex AI 與 Anthropic SDK 設定並驗證 Claude。
2. 依 intelligence、speed 和 cost 選擇 model。
3. 以客觀 metrics 建立 prompt evaluation。
4. 實作 web search、file operations 與 custom tool calling。
5. 以 chunking、embeddings、semantic 或 hybrid search 建立 RAG。
6. 使用 citations、prompt caching 與模型支援的 reasoning capabilities。
7. 用 MCP 連接外部服務。
8. 為固定步驟選 workflow，為開放問題選 agent。

### Vertex AI 架構考量

Model availability 和 supported location 會隨版本改變。部署前要查核：

- 目標 model 是否在所需 location 可用；
- on-demand 或 provisioned throughput 是否符合 SLA；
- project quota 與 regional capacity；
- request-response logging 是否啟用及其資料治理影響；
- VPC、service perimeter、audit logs 和 CMEK 等企業控制；
- Claude feature 在 Vertex AI 的支援時間是否和 direct API 相同。

Partner-operated platform 的 feature release 可能晚於 direct API。不能因 Anthropic
文件宣布新 feature 就假設 Vertex endpoint 已支援。

## AWS 上的 Claude

### 三種容易混淆的 AWS route

截至查核日期，AWS 上至少要區分：

1. **Claude in Amazon Bedrock**：AWS-managed infrastructure、AWS-native identity
   與 billing，較新的 surface 使用 Messages API shape。
2. **Legacy Bedrock integration**：使用 `InvokeModel`／`Converse` 和 ARN-versioned
   model identifiers；仍可用，但 feature 和 model support 不完全相同。
3. **Claude Platform on AWS**：Anthropic-operated，但部署於 AWS 並可走 AWS
   Marketplace 商務路徑，通常更接近 first-party feature 時程。

考題若只說 Amazon Bedrock，應依題目指定的 API、model identifier 和現有 environment
判斷，不能把三者視為同一 endpoint。

### Authentication 與 authorization

Bedrock 一般使用 AWS IAM role、temporary credentials 和 SigV4 或平台支援的短期 token。
Production workload 應使用 role 而非硬編 access key。Least privilege policy 需要限制
可呼叫的 model／inference profile、action 和 region。

### Cross-Region inference

Inference profile 可將 request 路由到多個 destination Regions，提高 throughput 和尖峰
韌性。Global profile 追求更廣泛 capacity；geographic profile 將路由限制在 US、EU、
APAC 等指定 geography，更適合 data residency 要求。

使用 cross-Region 時要同步檢查：

- source 和所有可能 destination Regions；
- IAM permissions；
- AWS Organizations Service Control Policies；
- prompt／completion 在 destination Region 處理或保留的政策；
- quota、output-token burndown 與成本；
- organization 是否允許該 geographic boundary。

若任一必要 destination 被 SCP 阻擋，profile 可能整體失敗。提高 throughput 的設計不能
跳過合規審查。

### 課程能力範圍

官方課綱涵蓋：

- 以 AWS SDK 或 Anthropic client 呼叫 Bedrock；
- multi-turn、streaming 和 structured extraction；
- prompt evaluation；
- custom tools 和 multi-step workflow；
- RAG、embeddings、semantic 與 BM25 hybrid search；
- MCP、Claude Code、computer use；
- prompt caching、image processing 和支援的 reasoning features。

這些 application patterns 與 Google Cloud 課程高度重疊；真正需要額外學習的是 AWS
identity、region、inference profile、model lifecycle 和 feature matrix。

## Delivery route 決策

| 條件 | 較可能的起點 | 仍需驗證 |
|---|---|---|
| 已全面採用 GCP IAM、Vertex 與統一 billing | Claude on Vertex AI | Model location、quota、feature parity。 |
| 已全面採用 AWS IAM、Bedrock 與 AWS governance | Claude in Bedrock | API surface、inference profile、region policy。 |
| 需要最新 first-party API feature | Direct Claude API 或相應 Anthropic-operated route | 商務條款、network 和 compliance。 |
| 需要既有 cloud procurement 與 committed spend | 對應 cloud route | 真實 cost、SLA 與功能差異。 |
| 嚴格 data residency | 可限制 geography 的合規 route | 實際 processing／retention region 和 policy。 |

文字結論是：先用 governance、data boundary 和 procurement 排除不合格 route，再比較
model、feature、latency、quota 和成本。個人熟悉度不是企業架構的充分理由。

## 常見失敗模式

- 把 direct API model ID 直接用在 Bedrock 或 Vertex。
- 認為 partner platform 與 first-party API 同日支援全部 features。
- 使用 cross-Region inference，卻未檢查 destination Regions 和 SCP。
- 為方便把 AWS access key 或 GCP service-account key 放進 source control。
- 只比較每 token 價格，不計 egress、provisioned throughput、logging 和營運成本。
- 誤以為雲端 managed service 會自動提供 application-level grounding 和 evaluation。

## 本章摘要

Claude 的 application architecture 可跨 delivery routes 重用，但 cloud integration
不是換一個 endpoint 就完成。Vertex AI 依 Google Cloud project、location 和 IAM 運作；
Amazon Bedrock 依 AWS IAM、API surface、model identifiers 和 inference profiles 運作。
架構師要以 governance、residency、feature availability、throughput 和 procurement
共同選擇平台，並在部署當下查核最新官方 feature matrix。

## 官方來源

- [Claude API overview](https://platform.claude.com/docs/en/api/overview)
- [Anthropic Claude models on Vertex AI](https://cloud.google.com/vertex-ai/generative-ai/docs/partner-models/use-claude)
- [Claude in Amazon Bedrock](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock)
- [Legacy Amazon Bedrock integration](https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock-legacy)
- [Amazon Bedrock cross-Region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html)
- [CCAR-F 官方 prep courses](README.md#官方-ccar-f-prep-courses)

[上一領域：Context Management](05-context-reliability.md)｜
[返回 CCAR-F 索引](README.md)｜[下一章：官方備考範圍](07-official-preparation.md)
