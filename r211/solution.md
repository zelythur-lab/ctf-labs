# 完整性檢查與自修改程式碼 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 套用補丁：area[5] = 90。
2. K = sum(修補後 area) % 256 = 123。
3. 逐位元組 chr(ENC[i] ^ 123) 拼接，得到 "integrity_selfmod"。
4. flag = flag{r211_integrity_selfmod}。

## flag
`flag{r211_integrity_selfmod}`
