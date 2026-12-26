# 反作弊系統 EAC/BattlEye 概念 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 將題目印出的記憶體重組為 bytes 序列。
2. 對特徵碼表中每個位元組模式，在記憶體中找出其起始位移（index）。
3. 字元 = chr(位移 ^ 0xAA)，依特徵表順序拼接。
4. 得到 "ac_integrity_scan"，flag = flag{r209_ac_integrity_scan}。

## flag
`flag{r209_ac_integrity_scan}`
