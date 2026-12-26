# 寫自己的分析工具 Ghidra script/IDAPython (r219)

## 目標
從模擬的 Ghidra script / IDAPython 分析工具輸出中，提取反編譯變數位址陣列，並從位址推導驗證 Token。

## 前置
Ghidra script 或 IDAPython 基本使用概念、位元組陣列與 XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬的分析工具輸出 script_offsets（反編譯變數位址陣列）與對應的 offset_key。

## 任務步驟
1. 閱讀 challenge.py 輸出的「script_offsets」與「offset_key」。
2. 逐位元區將 script_offsets[i] 與 offset_key[i] XOR，轉成 ASCII 字元。
3. 將結果拼接為字串，即為 flag 內容。
4. 組為 flag{r219_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
只處理 challenge.py 列出的 script_offsets 陣列，依序取出每個位址。
</details>

<details>
<summary>提示 2（中度）</summary>
script_offsets 與 offset_key 長度相同，將 script_offsets[i] ^ offset_key[i] 轉成字元即可拼出答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
XOR 後的字串即為 r219 的 flag 內容，前綴為 flag{r219_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r219_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
