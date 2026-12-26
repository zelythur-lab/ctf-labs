# 系統呼叫與syscall table 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 依 TRACE 順序查表取得每個系統呼叫的服務常式位址。
2. 取每個位址 & 0xFF 再 chr() 轉成字元，依序拼接得到 "syscall_table_map"。
3. flag = flag{r203_syscall_table_map}。

## flag
`flag{r203_syscall_table_map}`
