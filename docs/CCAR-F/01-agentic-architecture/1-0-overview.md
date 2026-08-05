# 領域 1：代理式架構與編排（概覽）

> 官方領域名稱：Agentic Architecture & Orchestration（代理式架構與編排）。
> CCAR-F 領域 1，考試權重 **27%**（五大領域中最高）。
> 對應考試指南目標 1.1–1.7。
> 教學來源：官方備考課程第 2–5 章講稿；官方文件查核日期：2026-07-29。

本領域討論的不是「如何讓 Claude 回答問題」，而是如何把 Claude 放進一個能觀察環境、
選擇行動、呼叫工具、處理結果並安全停止的系統。架構師必須能判斷何時該用固定工作流程、
何時需要代理（agent），也要能設計多代理分工、錯誤傳遞、人工接手與工作階段延續。

## 學習成果

完成本領域後，你應能：

- 用 `stop_reason` 與內容區塊實作完整的代理迴圈（agentic loop），並設計正確的終止條件；
- 比較工作流程（workflow）、單一代理與多代理的適用情境，並用決策框架為特定任務選型；
- 把複雜目標拆解成循序、平行或自適應的子任務，並選對粒度；
- 設計協調代理（orchestrator）與子代理（subagent）的委派、上下文傳遞、聚合與衝突處理；
- 判斷哪些規則可由提示詞引導、哪些必須以程式或 Hook 強制執行；
- 為長時間任務設計錯誤偵測、重試、備援、升級與可恢復的工作階段狀態。

## 本領域子章

| 子章 | 主題 | 對應課程 |
|---|---|---|
| [1.1 代理基礎：迴圈、工具與架構選型](1-1-agent-fundamentals.md) | 代理 vs 工作流程 vs 聊天機器人、工具使用生命週期、感知–推理–行動–觀察迴圈、迴圈控制、架構選型 | §2 |
| [1.2 任務拆解](1-2-task-decomposition.md) | 把目標拆成子任務、階層/循序/平行拆解、自適應規劃、處理模糊需求 | §3 |
| [1.3 多代理編排](1-3-orchestration.md) | 協調代理角色、子代理設計、拓撲選擇、訊息結構描述、交接協定、狀態與延續 | §4 |
| [1.4 可靠性與升級](1-4-reliability-escalation.md) | 多代理成本、錯誤分類、偵測、重試、備援、程式化強制執行、升級與中斷審查 | §5 |

## 官方來源

- [CCAR-F 考試指南](../README.md#官方來源)
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Claude Agent SDK overview](https://platform.claude.com/docs/en/agent-sdk/overview)

[返回 CCAR-F 索引](../README.md)｜[下一章：代理基礎](1-1-agent-fundamentals.md)
