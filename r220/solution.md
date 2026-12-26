# 進階綜合挑戰 FLARE-On後段 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 取出 stage_bytes 與 stage_key 陣列。
2. bytes([s ^ k for s, k in zip(stage_bytes, stage_key)]) 解碼得到 "flare_on_late_stage"。
3. flag = flag{r220_flare_on_late_stage}。

## flag
`flag{r220_flare_on_late_stage}`
