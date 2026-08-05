# 領域 2：模型、提示與上下文工程（概覽）

> 官方領域名稱：Claude Models, Prompting & Context Engineering（模型、提示與上下文工程）。
> CCAR-P 領域 2，考試權重 **13%**。
> 對應考試指南目標 2.1–2.5。
> 教學來源：官方備考課程第 4–5 章講稿；官方文件查核日期：2026-07-29。

領域 1 決定了「要建什麼」，領域 2 決定「用哪個模型、餵它什麼」。
這裡的核心紀律有兩條：**停留在仍能達到品質標準的最低模型層級**，
以及**把上下文視窗當成有限資源來預算**。兩者都與成本直接相關，
而且在高流量下，這些選擇對帳單的影響遠大於從提示（prompt）刪掉幾個詞元。

## 學習成果

完成本領域後，你應能：

- 用「層級」而非模型名稱思考模型選擇，並知道固定名稱（pinned name）
  帶來的可重現性與退役義務；
- 在能力、速度、成本之間做出可辯護的取捨，並知道調整推理強度（effort）
  通常比換更大的模型更划算；
- 設計模型路由層，讓每個請求落在仍能正確處理它的最便宜層級；
- 撰寫系統提示的角色、規則與輸出契約，並用指令階層與防護（guardrails）處理拒絕與注入；
- 判斷零樣本、少樣本、延伸思考（extended thinking）與迭代精進各自的適用時機；
- 把上下文視窗當成預算來分配，並用壓縮、上下文編輯與子代理隔離維持相關性；
- 用提示快取（prompt caching）、模組化提示與技能（Skills）讓穩定內容可重用。

## 本領域子章

| 子章 | 主題 | 對應課程 |
|---|---|---|
| [2.1 模型選型、路由與大規模成本](2-1-model-selection-routing.md) | 四個模型層級、固定快照與退役、能力／速度／成本取捨、effort 與 Fast Mode、路由三車道、批次與長上下文定價、tokenizer 陷阱 | §4.1–4.3 |
| [2.2 系統提示、防護與注入防禦](2-2-system-prompt-guardrails.md) | 系統提示的責任、指令階層、防護分層、拒絕處理、提示注入的攻擊面與防禦 | §4.4–4.6 |
| [2.3 提示技術與迭代精進](2-3-prompting-techniques.md) | 零樣本 vs 少樣本、範例設計、延伸思考、迭代精進迴圈 | §4.7–4.9 |
| [2.4 上下文預算、快取與提示重用](2-4-context-budget-reuse.md) | 上下文是有限資源、壓縮與上下文編輯、子代理隔離、提示快取基礎與經濟、模組化提示、技能與漸進式揭露 | §5.1–5.7 |

## 情境判斷

領域 2 的考題常在「應該換模型嗎」這個決策點設陷阱。正確的操作順序是：
**先選符合任務最困難推理需求的層級 → 調整 effort → 才考慮換層級**。
選項若直接跳到「改用最強模型」，通常是錯的。

## 官方來源

- [CCAR-P 考試指南](../README.md#官方來源)
- [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

[返回 CCAR-P 索引](../README.md)｜[下一章：模型選型、路由與大規模成本](2-1-model-selection-routing.md)
