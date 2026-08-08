# 如何確認 Message Batches 的平台可用性？

批次、延伸輸出和特定模型的支援平台會變動。架構設計應在部署時查核 Claude API、
Claude 平台於 AWS、Amazon Bedrock、Google Cloud 或 Microsoft Foundry 的當期
功能矩陣，不能把某一平台的支援情況推廣到全部平台。

在設計評估或夜間工作前，將端點、模型版本、區域、批次生命週期與可接受延遲寫入
部署檢查表；任一條件不符時，改用同步流程或延後發布，而不是假設可自動降級。
