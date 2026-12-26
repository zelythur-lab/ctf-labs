# patch diffing 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 取出 diff_blocks 與 diff_key 陣列。
2. bytes([d ^ k for d, k in zip(diff_blocks, diff_key)]) 解碼得到 "patch_diff_bindiff"。
3. flag = flag{r217_patch_diff_bindiff}。

## flag
`flag{r217_patch_diff_bindiff}`
