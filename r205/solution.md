# 韌體提取 binwalk/UART/JTAG 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 掃描結果顯示 UART 日誌位於偏移 0xA000。
2. base64 解碼 UART_LOG_B64 得到 "firmware_uart_strings"。
3. flag = flag{r205_firmware_uart_strings}。

## flag
`flag{r205_firmware_uart_strings}`
