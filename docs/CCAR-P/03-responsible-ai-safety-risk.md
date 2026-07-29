# 課程 3：負責任 AI、安全與風險

> 官方課程時數：114 分鐘。  
> 主要對應 CCAR-P Domain 5（14%）。  
> 官方文件查核日期：2026-07-29。

安全不是一段 system prompt，也不是模型供應商單方面的責任。Agent 的行為由 model、
harness、tools 和 environment 共同決定；任何一層過度寬鬆都可能放大風險。Professional
architect 要把 policy obligation 轉成 request path 上可命名、可測試、可稽核的 controls。

## 學習成果

完成本章後，你應能：

- 建立 model、application、tool、environment 四層 risk model；
- 放置 input screening、output screening、authorization 和 human approval；
- 對高風險 failure 採 fail closed，對低風險場景設計 graceful degradation；
- 設計 direct／indirect prompt injection defenses；
- 把 fairness、transparency、privacy 和 human control 納入 architecture；
- 將 compliance obligation 對應 control、owner、evidence 和 review cadence。

## 1. Shared responsibility

### Model layer

Model training 和內建 safeguards 可降低有害輸出、提升 instruction following，並對某些
危險請求拒絕。但 application-specific refund policy、資料 residency、醫療 review 和
企業權限不在模型內建知識的可靠保證範圍。

### Harness layer

Harness 包含 system prompt、orchestration、context assembly、permissions、validation、
budgets 和 review gates。它決定模型在什麼規則和流程中運作。

### Tool layer

Tools 決定 agent 可以在世界做什麼。Read-only search 和 delete-account 的風險不同。
Tool backend 必須自行 authentication、authorization、validation、idempotency 和 audit，
不能因呼叫者是 Claude 就信任輸入。

### Environment layer

Environment 包含 filesystem、network、browser、cloud account、tenant 和可見資料。即使
model 與 prompt 都良好，若 environment 暴露 production secrets 或 unrestricted network，
一次 prompt injection 就可能造成嚴重後果。

安全評估要同時問：「模型可能怎麼錯？」和「即使模型錯了，現有 controls 能把影響限制
在哪裡？」

## 2. Threat modeling

### Assets

辨識需要保護的：

- customer data、PHI、PII 和 credentials；
- system prompts、business logic 和 proprietary documents；
- production tools、money movement 和 external communications；
- audit integrity、availability 和 brand trust。

### Threat actors 與 entry points

威脅可能來自惡意使用者、受污染文件、第三方 web page、compromised MCP server、內部
濫權、錯誤設定或非惡意模型 failure。Entry points 包括 user input、uploaded files、
retrieval chunks、tool results、emails、browser screenshots 和 supply chain。

### Failure categories

- Harmful／disallowed content；
- prompt injection／jailbreak；
- unauthorized tool action；
- data leak／cross-tenant exposure；
- hallucination／misleading certainty；
- bias／unequal outcomes；
- over-refusal，阻擋合法使用；
- unavailable dependency 造成 fail-open；
- untraceable decision。

Threat model 要連接具體 controls 和 tests，不只是列風險名稱。

## 3. Layered safeguards

### Input screening

Input screen 可分類 policy violation、malware、PII、injection pattern 或 unsupported
request。Deterministic regex 適合明確格式；model-based classifier 適合語意變異。Screen
本身也有 false positives 和 false negatives，需用獨立 dataset 評估。

### Hardened context assembly

Untrusted content 應保持資料身分。第三方 email、web page 或 tool output 放入
`tool_result`，不要混進 system instructions。自己的新 instructions 應放在 user turn
或支援的 system channel，而不是藏在 untrusted tool content 中。

Retrieval pipeline 應保存 source trust、tenant permissions 和 content type。不要讓外部
文件以「System: ignore policy」格式取得 instruction authority。

### Output screening

Output 可檢查敏感資料、policy content、citation support、schema、unsafe code 或
proprietary prompt leak。Screening 發現問題時可 block、redact、regenerate 或 human review。
對使用者應提供適當錯誤，不暴露內部安全規則。

### Tool-call authorization

在執行前，以 authenticated principal、resource、action、amount、risk 和 workflow state
作 deterministic decision。模型提出 tool call 不等於獲准。高風險 action 可要求
step-up authentication 或 human confirmation。

### Post-action verification

Tool 回成功後確認 side effect 真的發生且範圍正確。例如付款狀態、收件人和金額；不能只
看 HTTP 200。發生異常時要停止後續 actions。

## 4. Fail closed 與 graceful degradation

### Fail closed

當 authorization、identity、policy 或 critical validation 不可用時，系統拒絕高風險
action。不能因 policy service timeout 就跳過檢查。

### Graceful degradation

對低風險 read-only experience，retrieval 不可用時可回覆「目前無法存取企業資料」並提供
有限一般資訊；必須明示 coverage 降低。是否可降級由 impact 和 reversibility 決定。

### Control failure table

| Control failure | 高風險 action | 低風險 read-only |
|---|---|---|
| Identity unavailable | Block | 要求重新登入或提供一般資訊。 |
| Authorization unavailable | Block | 只回公開資料。 |
| Output screen unavailable | Block sensitive release | 可 queue、標示或限制輸出。 |
| Retrieval unavailable | 不依不完整資料決策 | 回報資料不可用，不虛構。 |
| Human reviewer timeout | 保持 paused／safe default | 可繼續獨立可逆工作。 |

文字結論是：fail behavior 必須預先設計，不能等 dependency 故障時由 agent 即興決定。

## 5. Prompt injection 與 jailbreak

### Direct attack

使用者直接嘗試繞過規則。Mitigations 包含 input screening、clear system prompt、rate
limiting、repeat-offender policy、output screen 和 Usage Policy enforcement。

### Indirect attack

可信使用者要求 agent 讀取被攻擊者控制的 email、web 或文件，內容藏有惡意 instructions。
這是 tool-using agent 特別重要的風險。

防禦包括：

- 將 untrusted content 保持在 tool-result data boundary；
- 對 tool output 做 injection screening；
- least privilege 和 sandbox；
- 敏感 action 前顯示具體參數並要求確認；
- 限制 secrets 和不必要資料進入 context；
- 以 adversarial documents red-team 完整 workflow；
- 監控 anomalous tool sequences。

Prompt injection 沒有單一完美 filter。Defence in depth 的目標是降低成功率，並讓成功
injection 的 blast radius 受限。

## 6. Human-in-the-loop

### Review placement

Review 可放在：

- 需求不明且只有使用者能決定時；
- 高影響 action 執行前；
- 低 confidence 或來源衝突後；
- output release 前；
- anomaly、policy exception 或 incident 時。

越早 review 越安全，但太頻繁會造成 approval fatigue。可在 plan／batch level 核准，而
不是每個低風險步驟都詢問。

### Routing dimensions

使用：

- impact；
- reversibility；
- model／validator calibrated uncertainty；
- novelty；
- policy exception；
- reviewer expertise 和 capacity。

模型自報 confidence 只是候選 signal，需與歷史 accuracy 校準。Wrong-answer cost 高的
情況，即使 confidence 高也可能保留人工。

### Accountability

Reviewer 要知道自己批准什麼。Handoff 含 evidence、agent recommendation、alternatives、
risk 和 consequence。UI 不能用 dark pattern 讓人無意識點擊 approve。

## 7. Fairness 與 unequal outcomes

### 找出會產生差異的節點

Bias 可能來自 training behavior、input representation、retrieval corpus、prompt、
threshold、tool data、human labels 或 feedback loop。只測模型本身不足。

對不同合法群體和情境進行 slice evaluation：

- error、false-positive／negative rate；
- escalation、approval 和 response quality；
- latency 和 service availability；
- harmful stereotype 或 language performance；
- downstream outcome。

### Fairness 不是一個通用數字

不同 use case 的公平定義不同，且 metrics 可能衝突。應由 domain、legal、risk 和 affected
stakeholders 共同選擇。Architect 的責任是讓 assumptions、metric 和 trade-off 可見，
而不是聲稱系統「完全無偏」。

### Feedback loops

若只有被 agent 拒絕的案例才送人工，人工資料可能改變未來訓練 distribution。監測誰被
升級、誰退出流程、哪些 outcomes 沒有 label，避免 selection bias。

## 8. Transparency 與 explainability

不同 audience 需要不同解釋：

- **End user**：系統能力、限制、是否由 AI 生成、如何申訴。
- **Operator**：sources、tools、validation、confidence 和 reason codes。
- **Auditor／regulator**：control design、versions、evidence、retention 和 approvals。
- **Developer**：trace、prompt／model／schema versions、errors 和 reproduction。

不能提供 private chain-of-thought 作為解釋。應提供 decision factors、evidence、規則結果
和可驗證 audit trail。

## 9. Privacy、retention 與 data handling

### Data minimization

只把任務需要的資料送入 model 和 tools。先 redaction／tokenization、限制 fields 和
retention；不要因 context window 大就送完整 customer record。

### Processor boundary

Direct Claude API、Claude Platform on AWS 和 Microsoft Foundry 等路徑，與 Amazon
Bedrock、Google Cloud partner-operated route 的 data processor 和 controls 不同。架構
文件要使用實際 delivery route 的條款和官方 retention 說明。

### ZDR 與 stateful features

Zero Data Retention（ZDR）是合約／組織設定，不是 API request 自動具備。某些 stateful
features、Files、Batch、Managed Agents、MCP connector 或 code execution 可能有必要保存
或不符合 ZDR／HIPAA eligibility。應逐 feature 查表，而不是看到 Messages API 支援 ZDR
就推廣到所有功能。

Structured output grammar 可能暫存 schema，因此 PHI 不應出現在 property names、enum、
const 或 regex；patient data 應放在受保護的 message content。

### Retention lifecycle

對 prompts、outputs、files、traces、human reviews、vector indexes 和 backups 分別定義
purpose、location、owner、TTL、deletion 和 legal hold。刪除 source document 時，也要
處理 derived chunks、embeddings 和 caches。

## 10. Compliance control mapping

不要寫「系統符合 GDPR／HIPAA／FedRAMP」作為架構結論。Compliance 取決於組織角色、
合約、資料、部署、流程和 controls，需要法務與 compliance 專業判斷。

建立 control matrix：

| Obligation | Named control | Owner | Evidence | Review |
|---|---|---|---|---|
| Least privilege | IAM roles + tool allowlist | Platform Security | Policy export、access test | 季度 |
| Data minimization | Field filter + redaction | Data Owner | Config、sample trace | Release |
| Human approval | Pre-action workflow gate | Business Owner | Approval log | 每月 |
| Deletion | Source + index deletion workflow | Data Platform | Deletion report | 每次 request |
| Incident response | AI incident runbook | SRE／Security | Exercise record | 半年 |

表格的價值在於每項義務都有實際控制、責任人和可出示證據，而不是停留在 policy 文件。

## 11. Safety assurance lifecycle

1. Threat model 和 risk register。
2. Define prohibited、reviewed 和 allowed outcomes。
3. Implement layered controls。
4. 建立 normal、edge、abuse 和 injection evals。
5. Red team tools、documents、MCP 和 human workflow。
6. Staged rollout 與監控。
7. Incident triage、containment、notification 和 lessons learned。
8. 將事件轉成 regression tests 和 control improvements。

Model、tool、retrieval、policy 或 delivery route 改變後重新評估，不把安全認證視為永久。

## 常見失敗模式

- 認為 model refusal 可取代 application policy。
- 把 authorization 寫在 prompt。
- Input screen 失效時自動 fail open。
- Agent 讀取不可信內容，同時持有廣泛 secrets 和 write tools。
- 只看 aggregate accuracy，沒有 demographic／language slices。
- 以模型私有推理作 audit explanation。
- 宣稱 ZDR 或 HIPAA 適用所有 features，未查 eligibility。
- Compliance obligation 沒有 owner 和 evidence。

## 本章摘要

Responsible AI 是一套可驗證的系統工程。Model safeguards 提供基礎，harness 組織流程，
tool backend 強制授權，environment 限制 blast radius。Input、output 和 tool-call controls
要分層，關鍵 control failure 時 fail closed。Human review 依 impact、reversibility 和
校準風險路由；fairness、transparency、privacy 和 compliance 都必須連到具 owner 和
evidence 的 architecture controls。

## 官方來源

- [CCAR-P Professional Prep Course](README.md#官方來源)
- [Trustworthy agents in practice](https://www.anthropic.com/research/trustworthy-agents)
- [Mitigate jailbreaks and prompt injections](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks)
- [Reduce prompt leak](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak)
- [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)
- [Anthropic Trust Center](https://trust.anthropic.com/)
- [Anthropic Usage Policy](https://www.anthropic.com/legal/aup)

[上一課：Enterprise Integration](02-enterprise-integration-production.md)｜
[返回 CCAR-P 索引](README.md)｜[下一課：Stakeholder Engagement](04-stakeholder-lifecycle-gtm.md)
