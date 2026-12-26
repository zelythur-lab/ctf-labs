# macOS/Mach-O 逆向 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 取出 __text 位元組陣列與符號表（名稱 / 在 __text 中的位移）。
2. 依符號表順序，讀取 TEXT[位移]，與 XOR 金鑰 0x2A 做 XOR，轉為 ASCII 字元。
3. 拼接得到 "macho_load_command"。
4. flag = flag{r212_macho_load_command}。

## flag
`flag{r212_macho_load_command}`
