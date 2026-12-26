# patch diffing (r217)

## 目標
從模擬的修補前後二進位基本區塊位址對照中，找出被修補（不同）的區塊位址，並從差異位址推導驗證 Token。

## 前置
二進位位址與基本區塊概念、位元組陣列與 XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬的修補前後基本區塊位址對照，以及被標記為不同的 diff_blocks 位址陣列與 XOR KEY。

## 任務步驟
1. 閱讀 challenge.py 輸出的「diff_blocks」與「diff_key」。
2. 逐位元區將 diff_blocks[i] 與 diff_key[i] XOR，轉成 ASCII 字元。
3. 將結果拼接為字串，即為 flag 內容。
4. 組為 flag{r217_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
只處理 challenge.py 列出的 diff_blocks 陣列，依序取出每個差異位址。
</details>

<details>
<summary>提示 2（中度）</summary>
diff_blocks 與 diff_key 長度相同，將 diff_blocks[i] ^ diff_key[i] 轉成字元即可拼出答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
XOR 後的字串即為 r217 的 flag 內容，前綴為 flag{r217_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r217_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
