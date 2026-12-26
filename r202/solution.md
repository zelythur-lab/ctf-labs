# Linux kernel module逆向 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 找出位址為 0xF800xxxx 的掛鉤項目，sys_open (索引 2) 位於 0xF8001000。
2. 取出 ENC 與 KEY。
3. bytes([e ^ k for e, k in zip(ENC, KEY)]) 解碼得到 "lkm_syscall_hook"。
4. flag = flag{r202_lkm_syscall_hook}。

## flag
`flag{r202_lkm_syscall_hook}`
