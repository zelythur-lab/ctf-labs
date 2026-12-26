# iOS App 逆向概念 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 計算 class-dump 類別數量 N = 10（作為 XOR 金鑰）。
2. 將 ENC 陣列逐位元組與 10 做 XOR，轉為 ASCII 字元並拼接。
3. 得到 "ios_class_dump"，flag = flag{r213_ios_class_dump}。

## flag
`flag{r213_ios_class_dump}`
