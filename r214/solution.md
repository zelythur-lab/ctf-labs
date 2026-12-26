# 瀏覽器引擎逆向 V8/JavaScriptCore 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 模擬位元組碼解釋器：積存器初始為 0；LOAD_CHAR 立即數；XOR 0x5A；EMIT 輸出 chr(積存器)；HALT 停止。
2. 逐組執行 LOAD_CHAR/XOR/EMIT，得到 "v8_bytecode_interp"。
3. flag = flag{r214_v8_bytecode_interp}。

## flag
`flag{r214_v8_bytecode_interp}`
