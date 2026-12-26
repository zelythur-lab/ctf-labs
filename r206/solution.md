# ARM/MIPS韌體逆向 Ghidra設定 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. Ghidra 語言 ARM:LE:Thumb:32，基址 0x08000000。
2. 偏移 0x1000 即位址 0x08001000，取出 ENC 與 KEY。
3. bytes([e ^ k for e, k in zip(ENC, KEY)]) 解碼得到 "arm_mips_ghidra"。
4. flag = flag{r206_arm_mips_ghidra}。

## flag
`flag{r206_arm_mips_ghidra}`
