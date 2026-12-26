# 連網驗證實戰 PyInstaller解包/bytecode patch/CArchive重封裝（模擬資料） 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 取出 carchive_blocks 與 carchive_key 陣列。
2. bytes([c ^ k for c, k in zip(carchive_blocks, carchive_key)]) 解碼得到 "pyinstaller_repack_sim"。
3. flag = flag{r221_pyinstaller_repack_sim}。

## flag
`flag{r221_pyinstaller_repack_sim}`
