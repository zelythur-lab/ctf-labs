# ARM/MIPS韌體逆向 Ghidra設定 (r20x)

## 目標
理解在 Ghidra 中為 ARM/MIPS 韌體指定正確語言與載入基址，並從 Flash 資料區提取經 XOR 混淆的字串。

## 前置
Ghidra 匯入流程 (Language/Load Address)、ARM Thumb 與 MIPS 位元組序、Flash 位址對檔案偏移的換算、XOR。

## 材料說明
challenge.py：Ghidra 建議設定（語言、載入基址、入口點）與位於 Flash 偏移 0x1000 的 ENC 與 KEY。

## 任務步驟
1. 在 Ghidra 中選擇 ARM:LE:Thumb:32，載入基址 0x08000000。
2. 以位址減去載入基址，定位資料至檔案偏移 0x1000。
3. 取出 ENC 與 KEY，逐位元組 XOR 還原。
4. 組為 flag{r206_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
正確的載入基址是 0x08000000，資料位址 = 基址 + 檔案偏移。
</details>

<details>
<summary>提示 2（中度）</summary>
檔案偏移 0x1000 對應位址 0x08001000，鍵值位於 0x08001040。
</details>

<details>
<summary>提示 3（詳細）</summary>
ENC[i] ^ KEY[i] 轉成字元即拼出 r206 flag 內容，前綴為 flag{r206_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r20x_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
