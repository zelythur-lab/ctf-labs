# VMProtect/Themida 原理與對抗 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 從 handler 分派表確認 0x01=PUSH、0x02=XOR、0x03=OUT。
2. 取出 ENC 陣列，每個元素與 XOR 金鑰 0x55 做 XOR，轉為 ASCII 字元。
3. 拼接得到 "vm_handler_table"。
4. flag = flag{r208_vm_handler_table}。

## flag
`flag{r208_vm_handler_table}`
