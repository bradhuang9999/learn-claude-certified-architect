# AI 的能力與限制

> 本頁翻譯 [官方課程](https://anthropic.skilljar.com/ai-capabilities-and-limitations)
> 公開說明。官方標示無先修要求，並建議與 AI Fluency 搭配學習。

## 四項模型特性

官方以四條「能力—限制」光譜解釋生成式 AI：

1. **Next Token Prediction（下一 token 預測）**  
   模型逐 token 產生答案。它擅長常見的摘要與重寫模式，也可能產生聽起來合理、
   實際不正確的內容。
2. **Knowledge（知識）**  
   模型通常較熟悉訓練資料中常見、反覆且一致的內容；對稀有、近期、利基或具爭議
   的內容較弱，此時應提供可信來源。
3. **Working Memory（工作記憶）**  
   Context window 是模型當下能處理的工作記憶。長內容中的注意力並不平均，
   新 session 也不會自動記得上一個 session。
4. **Steerability（可引導性）**  
   短、具體、可驗證的指示通常較可靠；冗長推理鏈、抽象要求或超高精度要求較容易
   偏離。

## 官方章節

| 章節 | Lessons | 官方重點的中文翻譯 |
|---|---:|---|
| Getting started | 3 | 聚焦大型語言模型，介紹 pretraining、fine-tuning 與四項特性框架。 |
| Next Token Prediction | 2 | 理解逐 token 預測的能力，以及「看似正確」輸出的成因。 |
| Knowledge | 2 | 判斷問題落在常見或稀有知識區域，決定何時必須提供來源。 |
| Working Memory | 2 | 估算 context window、長文件注意力與跨 session 記憶限制。 |
| Steerability | 2 | 分辨可靠與不可靠的指示，將模糊要求改寫為可執行要求。 |
| Putting it all together and next steps | 2 | 診斷多項特性同時作用的失敗，針對根因修正，而非只重試。 |

## 官方診斷法

遇到非預期輸出時：

1. 指認主要涉及哪一項特性。
2. 判斷任務位於該特性的能力端或限制端。
3. 採取對應修正，例如補來源、縮小 context、拆分工作或改寫指示。

[返回 BASIC 索引](README.md)｜[下一課：Claude API](04-building-with-claude-api.md)
