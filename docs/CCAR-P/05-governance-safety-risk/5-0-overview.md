# 領域 5：治理、安全與風險管理（概覽）

> 官方領域名稱：Governance, Safety & Risk Management（治理、安全與風險管理）。
> CCAR-P 領域 5，考試權重 **14%**。
> 對應考試指南目標 5.1–5.5。
> 教學來源：官方備考課程 §11.5–11.6、第 12–13 章講稿；官方文件查核日期：2026-07-29。

本領域的核心命題只有一句：**防護能降低風險，但無法為風險設定上限。**
每一道依賴模型行為的控制都是機率性的，而機率永遠不會降為零；
真正在失敗時仍然成立的，是**環境層的硬邊界**與**人工審查閘門**。

領域 5 也把「安全」拆成三件常被混為一談的事：
模型產生的內容是否有害（safety）、系統是否抵抗對抗操弄（security）、
以及組織是否能對每一項義務指出具名的控制、負責人與證據（compliance）。

## 學習成果

完成本領域後，你應能：

- 設計縱深防禦的四層架構，並分辨機率性層與決定性層各自能承擔什麼；
- 把提示注入當成治理問題處理，區分直接與間接威脅並放對控制位置；
- 設計輸出篩檢與介入措施（封鎖、遮蔽、升級、限流），並依風險調整篩檢強度；
- 說明 LLM 系統實際上怎麼失敗，以及代理式系統的複合失敗為何更難察覺；
- 知道模型的能力邊界，並據此決定哪些工作根本不該交給它；
- 用信心、可逆性與錯誤成本三個維度決定何時必須要求人工審查；
- 把 GDPR、HIPAA、FedRAMP 的義務對應到具名控制、負責人與證據產物；
- 管理偏誤與公平性，並提供符合期待的透明度與可解釋性。

## 本領域子章

| 子章 | 主題 | 對應課程 |
|---|---|---|
| [5.1 分層防護、注入防禦與輸出篩檢](5-1-layered-guardrails-screening.md) | 縱深防禦四層、機率性 vs 決定性、憲法式分類器、直接與間接注入的治理控制、輸出分類器與四種介入、紅隊演練 | §11.5、§11.6、§12.1 |
| [5.2 故障模式、模型限制與人在迴圈](5-2-failure-modes-human-loop.md) | LLM 系統真實的失敗方式、代理式與複合失敗、模型能力邊界、人在迴圈驗證、何時必須要求人工審查 | §12.2–12.6 |
| [5.3 合規邊界、偏誤與透明度](5-3-compliance-bias-transparency.md) | GDPR、HIPAA、FedRAMP、選擇合規邊界、偏誤與公平性、透明度與可解釋性 | §13.1–13.6 |

## 情境判斷

領域 5 的考題常給你一個「已經加了很多防護」的系統，然後問還缺什麼。
兩個常見正解方向：

1. **決定性邊界**——沙箱、最小權限、出口限制，
   這些不依賴模型是否表現良好，是所有機率性層失效後唯一還在的東西；
2. **高風險用途的人工閘門與 AI 揭露**——法律、金融、就業、醫療決策，
   **不論防護多強都必須設在人工審查之後**。

## 官方來源

- [CCAR-P 考試指南](../README.md#官方來源)
- [Anthropic Responsible Scaling Policy](https://www.anthropic.com/news/anthropics-responsible-scaling-policy)
- [Constitutional classifiers](https://www.anthropic.com/news/constitutional-classifiers)
- [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [Anthropic Trust Center](https://trust.anthropic.com/)

[返回 CCAR-P 索引](../README.md)｜[下一章：分層防護、注入防禦與輸出篩檢](5-1-layered-guardrails-screening.md)
