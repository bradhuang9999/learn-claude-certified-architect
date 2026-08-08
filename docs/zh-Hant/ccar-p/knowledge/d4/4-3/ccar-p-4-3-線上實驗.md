# 線上實驗是什麼？

安全順序可為：

```text
offline regression
→ shadow traffic
→ internal／allowlisted users
→ canary
→ controlled A/B
→ staged rollout
```

每階段有中止門檻和回復。高風險安全回歸問題不應等待統計顯著才停止。
