# 如何使用 XML 標籤建立結構？

當提示詞有多種內容時：

```xml
<instructions>
比較兩個方案。只使用 source 中的事實。
</instructions>
<criteria>
可用性、成本、資料治理、營運複雜度
</criteria>
<source>
...
</source>
```

標籤名稱要一致且有意義。XML 結構提升可讀性，不是安全沙箱；不可信來源仍可能
包含注入。
