# Windows kernel架構與driver逆向入門 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 查表得 IRP_MJ_DEVICE_CONTROL (0x0E) -> 處理常式 0x800110A0。
2. 取出 ENC 與 KEY 陣列。
3. bytes([e ^ k for e, k in zip(ENC, KEY)]) 解碼得到 "irp_dispatch_ctl"。
4. flag = flag{r201_irp_dispatch_ctl}。

## flag
`flag{r201_irp_dispatch_ctl}`
