# API 金鑰與客戶端邊界是什麼？

API 金鑰是伺服器認證資訊，不能放在瀏覽器 JavaScript、行動裝置應用程式、公開程式碼庫
或前端套件。典型資料流是：

```text
使用者介面 → 你的 backend → Claude API
```

後端應驗證使用者、套用配額、記錄請求中繼資料並決定可用工具。不同環境
使用不同金鑰；透過機密管理服務注入，不要寫入原始碼。

Python SDK 的最小設定：

```python
import os
from anthropic import Anthropic

client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
```
