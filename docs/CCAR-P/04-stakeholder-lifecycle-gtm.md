# 課程 4：利害關係人溝通、生命週期與市場策略

> 官方課程時數：178 分鐘。  
> 主要對應 CCAR-P Domain 6（14%）。  
> 官方文件查核日期：2026-07-29。

技術上可行的 system 仍可能因問題選錯、責任不清、reviewer 沒有容量、sponsor 不理解
trade-off 或團隊無法接手而失敗。Professional architect 要把 discovery、decision、
delivery、feedback 和 handoff 連成可追溯 lifecycle。

## 學習成果

完成本章後，你應能：

- 與 business、security、legal、operations 和 end users 進行 structured discovery；
- 把需求轉成 outcome、constraint、assumption、acceptance criteria 和 non-goals；
- 以 business language 呈現 cost、risk、reversibility 和 alternatives；
- 建立 SLA、feedback、governance 和 re-architecture triggers；
- 產出可由另一團隊實作與營運的 handoff package；
- 規劃 scenario-based demo、technical objection handling 和 multi-platform proposal。

## 1. Stakeholder map

### 不同角色擁有不同決策權

常見角色包括：

- **Executive sponsor**：business outcome、funding 和 risk appetite。
- **Product／process owner**：workflow、user experience 和 prioritization。
- **Domain expert**：正確性、例外和 ground truth。
- **End user**：實際工作摩擦、adoption 和 feedback。
- **Security／privacy／legal**：data、threat、contract 和 regulatory constraints。
- **Platform／SRE**：identity、network、capacity、observability 和 operations。
- **Data owner**：source quality、permission、retention 和 deletion。
- **Procurement／finance**：commercial terms、budget 和 vendor risk。
- **Human reviewer**：exception decision 和 accountability。

不要只訪談 sponsor。Sponsor 知道目標，frontline user 知道真實流程，domain expert 知道
錯誤代價，operations 知道系統能否持續運作。

### RACI 與 decision rights

對 model selection、data access、production approval、incident、policy exception 和
rollback 定義 Responsible、Accountable、Consulted、Informed。若每個人都「參與」但沒有
accountable owner，關鍵決策會在出事時才浮現。

## 2. Structured discovery

### Business outcome

詢問：

- 哪個結果需要改善？
- 現在 baseline 是什麼？
- 成功如何量測，多久要看到？
- 誰從改善中獲益，誰可能承受風險？
- 若不做，代價是什麼？

Outcome 應以時間、品質、成本、容量、風險或滿意度表達，不只說「導入 AI」。

### Workflow

請 stakeholder 逐步描述一個真實 case：

1. Trigger 是什麼？
2. 目前 inputs 從哪裡來？
3. 每一步由誰決定？
4. 哪裡等待、重做或例外最多？
5. 使用哪些系統和非正式 knowledge？
6. Output 到哪裡，誰核准？
7. 錯誤如何被發現和修復？

實際 shadowing、ticket samples 和 artifacts 通常比抽象 workshop 更能揭露流程。

### Risk 與 constraints

確認：

- 資料分類、residency、retention 和 consent；
- identity、tenant 和 least privilege；
- 不可逆 actions；
- regulatory／contract obligations；
- latency、availability、region 和 platform constraints；
- human review capacity；
- accessibility、language 和 fairness；
- change window 和 existing architecture。

### Assumptions 與 unknowns

每個未證實假設要有 owner 和 validation plan。例如「所有政策文件都有最新版」不是事實；
應指定 data owner 驗證 freshness 和 permissions。

Unknown 不必在 discovery 全部解決，但不能悄悄變成 architecture fact。

## 3. 將 discovery 轉成 requirements

### 四類 requirements

1. **Functional**：系統做什麼、哪些 actions 和 outputs。
2. **Quality attributes**：accuracy、latency、availability、cost 和 usability。
3. **Governance**：identity、authorization、audit、privacy、human review。
4. **Operational**：monitoring、support、rollback、ownership、training。

每個 requirement 應可驗證。比如「系統要很快」改成「標準 case 的 P95 首次可用回覆在
三秒內」。

### Prioritization

區分 must、should、could 和 non-goal。Foundation release 不一定支援所有 languages、
channels 和 rare exceptions；明確 non-goals 能防止 scope creep，也讓未來 roadmap
可管理。

### Traceability

建立鏈結：

```text
Business outcome
→ requirement
→ architecture decision
→ control／component
→ acceptance test
→ operational metric
```

若 production metric 失敗，可以追到受影響的 outcome 和 owner；若 stakeholder 改需求，
也能知道哪些 components 和 evals 要更新。

## 4. 溝通 architecture trade-offs

### 不只展示推薦方案

Decision presentation 至少包含：

- context 和 constraints；
- two or more credible options；
- quality、latency、cost、security、operations 和 timeline；
- recommendation 和 evidence；
- residual risks；
- reversal cost 和 trigger。

如果只展示一個方案，stakeholder 無法判斷 trade-off；如果展示十個沒有建議的方案，
architect 又沒有履行專業責任。

### Translate technical metrics

不要只說「多代理使用更多 tokens」。應說：「此架構預估每件 case 成本高三倍，但將覆蓋
率提高到 acceptance threshold；只對高價值 research cases 啟用，簡單查詢走單 agent。」

把 technical choice 連到 business effect：

- 更強 model → 較高成本，但可能降低人工 review；
- 更嚴 screen → 降低風險，但可能增加合法請求拒絕；
- cross-region → 提高 throughput，但改變 residency boundary；
- human approval → 提高 control，但增加 queue latency。

### Reversibility

偏好可逆的早期決策：model abstraction、versioned prompt、replaceable retriever 和 staged
rollout。不可逆或高遷移成本的 data model、vendor-specific workflow 和 broad permission
需要更強 evidence 和 review。

## 5. Architecture documentation

### 最低 handoff artifacts

- Problem statement 和 business case；
- stakeholder／RACI；
- requirements、assumptions、constraints 和 non-goals；
- context、component、sequence 和 data-flow diagrams；
- ADRs；
- threat model、data classification 和 control matrix；
- API／MCP／event contracts；
- eval plan 和 acceptance criteria；
- capacity、cost 和 SLA model；
- deployment、rollback 和 migration；
- observability、runbook 和 incident paths；
- known limitations 和 roadmap。

Documentation 應存放在團隊可維護的位置並進版本控制。完成日期不是終點，owner 和 review
cadence 才能避免失效。

### Diagram 的責任

Context diagram 說明人和外部系統；container/component diagram 說明責任邊界；sequence
diagram 說明 runtime 互動與 failure；data-flow diagram 說明敏感資料移動。單一方塊圖
無法取代全部視角。

## 6. Lifecycle feedback loop

### 階段

```text
Discover
→ Design
→ Validate
→ Pilot
→ Production rollout
→ Operate
→ Learn
→ Iterate or retire
```

每一階段有 entry／exit criteria 和 accountable owner。Pilot 不只是縮小 production；
它應回答最不確定的 business、quality、risk 或 adoption hypothesis。

### Feedback sources

- Automated evals 和 production metrics；
- human reviewer corrections；
- user satisfaction 和 complaints；
- support tickets、incidents 和 near misses；
- cost、latency 和 capacity；
- policy、model、data 和 platform changes；
- adoption 和 task completion。

將 feedback 分成 bug、prompt／retrieval improvement、training need、policy decision 或
architecture limitation，交給正確 owner。

### Review triggers

除了固定 cadence，以下事件應觸發 review：

- SLA／error budget breach；
- critical incident 或安全 near miss；
- model deprecation／upgrade；
- data source、policy 或 regulation 改變；
- sustained cost／latency drift；
- reviewer overturn 或 escalation 異常；
- use case 超出原 boundary；
- adoption 低於目標。

### Iterate、re-architect 或 retire

Prompt tuning 適合局部 behavior issue；retrieval 失敗應改 ingestion／index；shared-state
coordination 問題可能需要架構變更；business value 不存在則應 retire，而不是繼續優化。

## 7. SLA、expectation 與 escalation

### SLI／SLO／SLA

- SLI 是實際量測，例如 P95 latency。
- SLO 是內部目標，例如百分之九十九 requests 達標。
- SLA 是與客戶或業務承諾，可能含補償或義務。

不要把 model provider availability 直接當 end-to-end SLA。你的 system 還包含 identity、
retrieval、tools、network、review 和 downstream services。

### AI-specific indicators

除了傳統 availability：

- task success；
- grounded／citation support；
- invalid／unsafe action；
- escalation 和 abandonment；
- human overturn；
- cost per successful outcome；
- coverage gap 和 stale data。

### Expectation setting

對 stakeholder 清楚說明模型輸出具有變異、哪些 outcomes 不保證、什麼會送人工、資料如何
使用，以及 incidents 如何處理。把限制藏到 fine print 會在 production 轉成信任問題。

## 8. Handoff 與 operational ownership

### Knowledge transfer

有效 handoff 包含 walkthrough、shadow operation、incident simulation 和 reverse
shadowing。接手團隊應能：

- 部署和 rollback；
- 查 trace 和 request ID；
- 分辨 retrieval、prompt、tool、model 和 platform failure；
- 更新 prompts／policies 並跑 eval；
- 處理 human review queue；
- 升級給正確 vendor 或 internal owner。

### Exit criteria

Architect 不應因文件寄出就宣告 handoff。Exit evidence 包含：

- owners 接受責任；
- access 和 dashboards 可用；
- runbook drill 完成；
- alerts 到達正確 on-call；
- known risks 被接受；
- support 和 change process 已運作。

## 9. Scenario-based demo 與 technical objections

### Demo

Demo 使用 stakeholder 的真實 scenario，呈現：

1. 正常 outcome；
2. source／evidence；
3. tool 或 system integration；
4. ambiguous／failure case；
5. human control；
6. metrics 和 limitations。

不要只用 happy-path magic show。展示系統如何拒絕未授權 action、標示資料缺口，往往比
流暢文字更能建立 enterprise trust。

### 常見 objections

「會不會 hallucinate？」應回答 grounding、validation、eval 和 human review，而不是說
模型很強。「資料會去哪？」應展示 delivery route、processor、retention、tools 和 logs。
「成本是否失控？」應展示 volume model、budget、cache、routing 和 alerts。

若問題超出證據，記錄並由 Anthropic Applied AI、cloud provider、security 或 legal
共同確認，不應即席承諾。

## 10. Multi-platform 與 GTM

### Proposal 內容

- 客戶 outcome 和 target users；
- scoped use case 和 exclusions；
- reference architecture；
- platform／delivery route decision；
- security、compliance 和 data boundary；
- success metrics 和 pilot；
- implementation phases、roles 和 dependencies；
- pricing assumptions 和 operating model；
- reusable assets 和 customer-specific customization。

### Reusable partner IP

可重用的是 discovery questionnaire、ADR template、eval harness、control pattern、
deployment module 和 runbook，不是複製客戶敏感 prompt／data。Reusable asset 要版本化、
文件化並有 license／security review。

## 常見失敗模式

- 只訪談 sponsor，不訪談 end users 和 operators。
- 把 solution idea 當 requirement。
- Trade-off 簡報只列功能，不列 reversal cost。
- 架構文件沒有 owner 和 version。
- Pilot 成功後直接全量，沒有 production gates。
- SLA 只量 API uptime，不量 task outcome。
- Handoff 只寄文件，沒有演練。
- Demo 隱藏 failure 和 human-control path。
- 為成交承諾尚未驗證的 feature 或 compliance。

## 本章摘要

Stakeholder engagement 將 business outcome 轉成可驗證 requirements 和 decision rights。
Architect 必須提出 credible alternatives、說明 cost／risk／reversibility，並用 ADR 和
traceability 保留理由。Lifecycle 從 discovery 延伸到 monitoring、feedback、re-architecture
和 retirement；handoff 只有在接手團隊能獨立部署、診斷、變更和應變時才完成。

## 官方來源

- [CCAR-P Professional Prep Course](README.md#官方來源)
- [Enterprise AI Transformation Guide](https://resources.anthropic.com/enterprise-ai-transformation-guide)
- [Building Effective AI Agents](https://resources.anthropic.com/building-effective-ai-agents)
- [Claude Partner Network](https://www.anthropic.com/news/claude-partner-network)
- [Services Track and Partner Hub](https://www.anthropic.com/news/services-track-partner-hub)
- [Claude API overview](https://platform.claude.com/docs/en/api/overview)

[上一課：Responsible AI](03-responsible-ai-safety-risk.md)｜
[返回 CCAR-P 索引](README.md)｜[下一課：Team Enablement](05-team-enablement.md)
