# 真實惡意程式完整分析進階 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 取出 suspicious_strings 與 string_key 陣列。
2. bytes([s ^ k for s, k in zip(suspicious_strings, string_key)]) 解碼得到 "malware_full_analysis"。
3. flag = flag{r218_malware_full_analysis}。

## flag
`flag{r218_malware_full_analysis}`
