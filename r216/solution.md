# crash到根因 triage最小化 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 取出 crash_indices 與 triage_key 陣列。
2. bytes([c ^ k for c, k in zip(crash_indices, triage_key)]) 解碼得到 "triage_min_rootcause"。
3. flag = flag{r216_triage_min_rootcause}。

## flag
`flag{r216_triage_min_rootcause}`
