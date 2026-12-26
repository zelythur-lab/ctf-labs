# DRM 保護概念 Denuvo 類 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 取出 ENC 陣列與 XOR 金鑰 0x3C（裝置指紋 HWID 僅為情境，不參與本題解碼）。
2. 逐位元組計算 chr(ENC[i] ^ 0x3C) 並拼接。
3. 得到 "drm_license_blob"，flag = flag{r210_drm_license_blob}。

## flag
`flag{r210_drm_license_blob}`
