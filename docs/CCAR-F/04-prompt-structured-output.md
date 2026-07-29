# 領域 4：提示工程與結構化輸出

> 官方領域名稱：Prompt Engineering & Structured Output。  
> CCAR-F Domain 4，考試權重 20%。  
> 對應 Exam Guide objectives 4.1–4.6。  
> 官方文件查核日期：2026-07-29。

Prompt engineering 的目的不是找到一段神奇文字，而是把成功標準、證據要求、輸出契約
與例外情況清楚交給模型，再用 evaluations 驗證。若系統需要機器可解析輸出，不能只要求
「請回 JSON」；應使用 structured outputs、strict tool use 和 downstream validation。

## 學習成果

完成本章後，你應能：

- 將模糊品質要求改寫成可量測 criteria；
- 選擇能涵蓋決策邊界的 few-shot examples；
- 區分 JSON outputs、strict tool use 與 semantic validation；
- 設計 optional、nullable、enum 和 evidence fields；
- 對可修復失敗實作有上限的 validation-retry loop；
- 判斷 Message Batches、multi-instance 與 multi-pass review 的適用範圍。

## 4.1 以明確準則提高 precision、降低 false positives

### 先定義成功，再改 prompt

官方 prompt engineering 指南將清楚 success criteria 和 empirical tests 視為前置條件。
如果團隊無法說明何謂好結果，就無法判斷新 prompt 是否改善。

對 code review，「找出所有可能問題」通常產生大量 false positives。更好的規格會定義：

- 要檢查的 issue categories；
- 每一類的 severity threshold；
- 必須出示的 code path、line 和可重現證據；
- 哪些 style、hypothetical 或既有風險應忽略；
- 不確定時應如何表達或不回報；
- 沒有符合項目時的合法空結果。

「只回報高信心問題」仍不夠，因為模型自報 confidence 未必校準。應把信心轉成可觀察
條件，例如「必須指出具體輸入如何到達危險 sink，且現有 validation 沒有攔截」。

### Precision、recall 與業務成本

Precision 是回報項目中實際正確的比例；recall 是所有真實問題中被找出的比例。安全掃描
可能偏向 recall，避免漏掉高影響漏洞；開發者日常 review 若 false positives 太多，使用者
會忽略所有提醒，實際效果反而下降。

架構師應依錯誤成本設定門檻，而不是追求抽象的百分之百。可將高風險類別採較高 recall，
低風險 style issue 採高 precision 或完全交給 deterministic linter。

### Prompt 的結構

可靠 prompt 通常明確分開：

1. 角色與任務；
2. 輸入資料；
3. 判斷準則；
4. 允許與禁止行為；
5. 輸出格式；
6. examples；
7. 例外和缺資料處理。

XML tags 或清楚 headings 可協助模型區分 instructions、context 和 examples，但標籤本身
不會彌補模糊 criteria。

### 量測

建立含 positive、negative、edge 和 adversarial cases 的標註 dataset，至少追蹤：

- per-category precision 和 recall；
- false-positive／false-negative patterns；
- 人工 reviewer overturn rate；
- latency、tokens 和 cost；
- 不同 model／prompt version 的差異。

若某一類問題尚未校準，可以暫時分開顯示或停用，避免它破壞整體信任。

## 4.2 使用 few-shot 提升一致性與品質

### Few-shot 解決什麼問題

Few-shot examples 適合：

- 類別邊界難以只用文字說清楚；
- 輸出格式經常漂移；
- 輸入文件有多種 layout；
- 需要展示缺值、拒絕和例外；
- 同一句話在不同 context 有不同標籤。

Examples 不是越多越好。每個 example 都消耗 tokens，也可能讓模型過度模仿表面格式。
通常應選少量但能區分相鄰決策的代表案例。

### Example 的組成

好的 example 同時包含 input、expected output 和簡短判斷依據。若只展示答案，模型可能
學到格式卻沒學到邊界。資料抽取 example 應涵蓋 narrative、table、inline citation、
bibliography、缺欄位和多候選值等真實變異。

應同時提供 positive 與 negative example。例如 fraud detection 不只示範明顯詐欺，也要
示範看似可疑但符合合法例外的案例，否則模型只學會積極回報。

### 避免 example leakage

測試資料不能和 few-shot examples 重複，否則量測只反映記憶。Examples 也不應包含會被
誤認為真實 instructions 的不可信內容。對長文件，使用一致 delimiter 將 example 與實際
input 分開。

## 4.3 用 JSON Schema 強制 structured output

### 兩種互補能力

目前 Claude Platform 的 structured outputs 包含：

- **JSON outputs**：透過 `output_config.format` 約束最終 response 符合 JSON Schema。
- **Strict tool use**：在 tool definition 設定 `strict: true`，保證工具名稱與輸入參數
  符合 schema。

前者控制「Claude 最後說什麼」，後者控制「Claude 如何呼叫 function」。兩者可同時使用，
但解決不同問題。

### Schema compliance 不等於 truth

Constrained decoding 可避免 malformed JSON、缺少 required field 和錯誤型別，但不能
保證抽取值存在於來源，也不能保證日期合理、總額正確或跨欄位一致。仍需要：

- semantic validation；
- range 和 cross-field checks；
- source evidence；
- business rules；
- 必要時的人類 review。

### Required、optional 與 nullable

若來源可能沒有某欄位，卻把它設成必填且只能是 string，模型可能被迫猜測。可依業務契約
選擇 optional，或將 value 設成 `string | null` 並要求缺資料時回 `null`。

Optional 表示欄位本身可以不存在；nullable 表示欄位存在但值可能是 null。Downstream
consumer 對兩者的處理不同，不能隨意混用。

Enum 適合封閉分類。若現實可能出現新類別，可加入 `other` 和 `other_details`，避免模型
把未知值硬塞進錯誤 enum。

### Evidence 與 provenance

Extraction schema 可包含：

- `value`；
- `source_quote` 或 evidence excerpt；
- `source_location`；
- `document_id`；
- `confidence_signal`；
- `notes` 或 `ambiguity_reason`。

Evidence field 讓 semantic validator 和人類能回查，不應只保存抽取後的孤立值。

### 重要限制

Structured outputs 初次使用新 schema 時需要編譯 grammar，之後會快取。Schema、tools
集合或 output configuration 改變可能使快取失效。過度複雜、optional 和 union 太多的
schema 可能超出 compilation limits，因此應保持 contract 聚焦。

Safety refusal 或 `max_tokens` 截斷可能優先於 schema，回覆不一定符合預期 JSON。應先檢查
`stop_reason`，不能假設 HTTP 200 就一定可解析成業務物件。

## 4.4 實作 validation、retry 與 feedback loop

### 分層驗證

完整 validation pipeline 可分為：

1. **Syntax／schema**：JSON 是否有效、型別與 required fields 是否正確。
2. **Constraint**：長度、範圍、pattern 和 enum 是否符合。
3. **Cross-field**：開始日期是否早於結束日期、明細總和是否等於總額。
4. **Semantic**：值是否真的由來源支持、分類是否合理。
5. **Business**：是否符合權限、政策、風險與 downstream contract。

Structured outputs 可大幅處理前兩層的一部分，但其餘仍由應用程式、另一個 evaluator 或
人類完成。

### Targeted retry

重試應包含原始 input、失敗 output 和具體 error，例如：

```text
validation_error:
- field: invoice_date
- value: "31/31/2026"
- expected: ISO 8601 calendar date
- instruction: correct only invalid fields; preserve validated fields
```

具體 feedback 比「格式錯了，重做」更容易修復，也能保留已驗證欄位。

### 哪些錯誤不可靠重試

來源不存在的資訊不能被 retry 創造；應回 null、unknown 或人工處理。Permission error、
政策禁止和超出 context 的文件也要先改變環境或輸入。

Retry policy 應限制次數、總時間和成本，並記錄 error taxonomy。如果第二次輸出犯同樣
semantic error，可能需要改善 prompt、schema、retrieval 或 model，而不是繼續循環。

### 避免 validator 與 generator 共犯

若同一模型以相同 prompt 同時產生和驗證，可能重複相同盲點。高風險任務可使用
deterministic checks、不同 rubric、independent pass 或人工 sample。是否值得多一次模型
呼叫，應由錯誤成本決定。

## 4.5 設計高效率 batch processing

### Message Batches 的適用情境

Message Batches API 適合大量、非即時且彼此獨立的 Messages requests，例如：

- 大型 evaluation suite；
- 文件抽取與分類；
- overnight analysis；
- 大量內容生成或 moderation。

Batch 提供標準 API 價格約百分之五十的折扣並提高 throughput，但它是非同步服務。大部分
batch 可能在一小時內完成，仍應按最長二十四小時窗口設計；超過期限的項目可能 expired。
因此它不適合 pre-merge 即時回饋、interactive chatbot 或嚴格低延遲 SLA。

### Request correlation

每筆 request 使用有意義且唯一的 `custom_id`。結果順序不保證與送出順序相同，必須以
ID 關聯原文件、版本和 downstream record。不要用 array index 猜測。

Batch 中每筆 request 獨立處理。完成後應把結果分成 succeeded、errored、expired 或
canceled，僅修正和重送失敗項，不必重送整批成功項。

### 容量與生命週期

目前單一 batch 有 request 數量和總 payload 大小上限，結果只保留有限天數。正式系統
應在官方保存期內下載並寫入自己的 artifact store，同時保存 model、prompt、schema、
input revision 和 batch ID。

大型文件仍需 chunking 或選擇可支援的 extended output；把所有資料放進一筆巨大 request
不會因為使用 batch 就自動解決 context 和 attention 問題。

### Platform availability

Batch、extended output 和特定模型的支援平台會變動。架構設計應在部署時查核 Claude API、
Claude Platform on AWS、Amazon Bedrock、Google Cloud 或 Microsoft Foundry 的當期
feature matrix，不能把某一平台的支援情況推廣到全部平台。

## 4.6 設計 multi-instance 與 multi-pass review

### Multi-instance

Multi-instance 讓多個獨立模型呼叫處理相同問題，可用於 voting、diverse perspectives 或
高風險查核。它可能提高 recall，但同時增加 tokens、latency、重複 findings 和 disagreement
處理。

多數模型同意不代表事實正確；若它們使用相同 prompt、model 和錯誤 context，可能共同
犯錯。Aggregation 必須有 rubric、evidence requirements 和 tie-breaking policy。

### Multi-pass

Multi-pass 將不同認知工作分開。例如大型 code review：

1. Per-file pass 找 local correctness、security 和 error-handling issues。
2. Cross-file pass 檢查資料流、authorization、transaction 和 interface consistency。
3. Verification pass 重新讀取證據，移除無法證實的 findings。
4. Synthesis pass 去重並依 severity 排序。

Multi-pass 適合一個大 context 中不同尺度的分析；multi-instance 適合需要獨立觀點。
兩者可以組合，但不應對所有低風險工作一律使用。

### Human review threshold

高影響、不可逆、來源衝突或模型 disagreement 可送人工。人類 review 不是最後一個沒有
定義的 fallback，而應有清楚 queue、SLA、所需 evidence 和決策權。

## 選型總表

| 需求 | 優先方法 | 原因 |
|---|---|---|
| 判斷標準模糊 | 先定義 criteria 與 evals | Prompt 無法彌補未知成功標準。 |
| 類別邊界不穩 | Few-shot boundary examples | 用具體案例展示差異。 |
| 最終回覆必須是 JSON | JSON outputs | Constrained schema-compliant response。 |
| Tool arguments 必須有效 | Strict tool use | 約束工具名稱與輸入 schema。 |
| 值必須真的來自文件 | Evidence + semantic validation | Schema 只保證形狀。 |
| 大量非即時獨立任務 | Message Batches | 降低成本並提高 throughput。 |
| 大型跨檔案 review | Multi-pass | 先 local，再 integration。 |
| 高風險需要獨立觀點 | Multi-instance + adjudication | 降低單次盲點，但需處理分歧。 |

文字結論是：格式問題用 structured outputs，語意問題用 validation 和 evidence，判斷邊界
用 criteria、examples 與 evals。不要期待一個更長 prompt 同時解決所有層次。

## 本章摘要

可靠 prompt 從可量測成功標準開始。Few-shot 應覆蓋真正決策邊界，而非堆積簡單案例。
Structured outputs 和 strict tool use 能保證 schema compliance，但不能保證 truth；
semantic、business 和 provenance validation 仍不可省略。Batch 適合大量非即時任務，
multi-pass 適合分離不同分析尺度，multi-instance 則只有在獨立觀點的價值高於成本時使用。

## 官方來源

- [CCAR-F Exam Guide](README.md#官方來源)
- [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
- [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)
- [Increase output consistency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency)

[上一領域：Claude Code Configuration](03-claude-code.md)｜[返回 CCAR-F 索引](README.md)｜
[下一領域：Context Management](05-context-reliability.md)
