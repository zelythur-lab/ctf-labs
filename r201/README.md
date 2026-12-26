# Windows kernel架構與driver逆向入門 (r20x)

## 目標
理解 Windows kernel IRP（I/O Request Packet）分派機制，並從模擬驅動程式的 IRP_MJ 主功能表與 DEVICE_CONTROL 處理常式中，提取經 XOR 混淆的驗證 Token。

## 前置
Windows kernel 基本概念（IRP、Major Function、DriverObject、Dispatch Routine）、位元組 XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬的 IRP_MJ 分派表（代碼/名稱/處理常式位址）與 IRP_MJ_DEVICE_CONTROL 處理常式的 ENC 與 KEY 位元組陣列。

## 任務步驟
1. 找出 IRP_MJ_DEVICE_CONTROL (0x0E) 對應的處理常式位址。
2. 讀取該常式給出的 ENC 與 KEY。
3. 逐位元組 XOR 還原 ASCII 字串。
4. 將結果組為 flag{r201_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
只關注代碼為 0x0E 的那一列，其處理常式才是後續要分析的目標。
</details>

<details>
<summary>提示 2（中度）</summary>
ENC 與 KEY 長度相同，將 ENC[i] ^ KEY[i] 轉成字元即可拼出答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
XOR 後的字串即為 r201 的 flag 內容，前綴為 flag{r201_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r20x_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
