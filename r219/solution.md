# 寫自己的分析工具 Ghidra script/IDAPython 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 取出 script_offsets 與 offset_key 陣列。
2. bytes([s ^ k for s, k in zip(script_offsets, offset_key)]) 解碼得到 "ghidra_idapython_tool"。
3. flag = flag{r219_ghidra_idapython_tool}。

## flag
`flag{r219_ghidra_idapython_tool}`
