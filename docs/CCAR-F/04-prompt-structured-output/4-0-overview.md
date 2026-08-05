# 領域 4：提示工程與結構化輸出（概覽）

> 官方領域名稱：Prompt Engineering & Structured Output（提示工程與結構化輸出）。
> CCAR-F 領域 4，考試權重 **20%**。
> 對應考試指南目標 4.1–4.6。
> 教學來源：官方備考課程第 13–15 章講稿；官方文件查核日期：2026-07-29。

本領域教你如何可靠地塑造模型的行為與輸出：從清晰度與具體性、系統提示結構、XML 標籤，到範例、
思維鏈、擴展思考、輸出引導，再到 JSON 模式與結構化輸出、驗證迴圈與評估工作流程。這裡有多個
「已改變的實務」——預填已被棄用、取樣參數不再可調——是本領域的重要更新。

## 學習成果

完成本領域後，你應能：

- 用具體性、指令分解與約束消除模糊、以五段式系統提示與 XML 標籤結構化複雜提示；
- 設計高品質 few-shot 範例、用思維鏈與擴展思考處理需要推理的任務、以受支援機制引導輸出；
- 用結構化輸出（structured outputs）與 JSON Schema 保證輸出結構、設計可靠擷取的 schema；
- 用驗證迴圈、驗證閘門與重試防止幻覺、設計多階段審查；
- 建立提示評估工作流程、產生測試資料集並以模型評分。

## 本領域子章

| 子章 | 主題 | 對應課程 |
|---|---|---|
| [4.1 提示基礎](4-1-prompt-fundamentals.md) | 清晰度與具體性、指令分解與約束、系統提示、角色與人格、XML 標籤、多文件結構 | §13 |
| [4.2 範例、推理與輸出引導](4-2-examples-reasoning-sampling.md) | 為何範例有效、設計 few-shot、思維鏈、擴展思考、輸出引導（預填棄用）、取樣參數、多輪互動與狀態 | §14 |
| [4.3 結構化輸出與評估](4-3-structured-output-eval.md) | JSON 模式與 schema 約束、擷取 schema 設計、結構化輸出限制、用工具定義擷取、驗證迴圈與閘門、多階段審查、評估工作流程與測試資料 | §15 |

## 官方來源

- [CCAR-F 考試指南](../README.md#官方來源)
- [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
- [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
- [Extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)

[返回 CCAR-F 索引](../README.md)｜[上一領域：Hooks、SDK 與 CI/CD](../03-claude-code/3-4-hooks-sdk-cicd.md)｜[下一章：提示基礎](4-1-prompt-fundamentals.md)
