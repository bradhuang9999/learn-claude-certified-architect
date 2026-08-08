# 如何用量模型？

估算至少包含：

```text
daily_requests
× average turns per request
× average input and output tokens
× model price
+ retrieval／tool／storage／egress cost
+ retries、evals 和 human review cost
```

平均值不足以設計容量，還要考慮峰值並行量、P95 詞元、快取命中比率、批次
比例、速率限制和季節性突發流量。代理的輪次具有變異性，應設最大預算並量測
每個成果的成本，而不是只看單次 API 呼叫。
