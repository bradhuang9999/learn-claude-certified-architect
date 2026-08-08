# 為何錯誤應被視為編排資料？

子代理失敗不是一段要被隱藏的日誌，而是協調代理決策所需資料。建議結構描述
包含：

- `status`：成功、部分或 failed；
- `error_category` 和 `code`；
- `retryable`；
- `attempts`；
- `partial_results`；
- `coverage_gap`；
- `sources_checked`；
- `recommended_next_action`。

協調代理根據全域目標決定是否重試、換工具、換工作代理、使用部分結果、降級或
升級。子代理不應自行終止整個工作流程。
