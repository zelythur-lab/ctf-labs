# fuzzing入門 AFL++/覆蓋率 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 取出 basic_blocks 與 xor_key 陣列。
2. bytes([b ^ k for b, k in zip(basic_blocks, key)]) 解碼得到 "afl_cov_entry"。
3. flag = flag{r215_afl_cov_entry}。

## flag
`flag{r215_afl_cov_entry}`
