# 三種容易混淆的 AWS 路由是什麼？

截至查核日期，AWS 上至少要區分：

1. **Claude 在 Amazon Bedrock**：AWS 管理的基礎設施、AWS 原生身分
   與計費，較新的使用介面使用訊息 API 形式。
2. **舊版 Bedrock 整合**：使用 `InvokeModel`／`Converse` 和以 ARN 版本化的
   模型識別碼；仍可用，但功能和模型支援不完全相同。
3. **Claude 平台於 AWS**：Anthropic 營運，但部署於 AWS 並可走 AWS
   Marketplace 商務路徑，通常更接近第一方功能時程。

考題若只說 Amazon Bedrock，應依題目指定的 API、模型識別碼和現有環境
判斷，不能把三者視為同一端點。
