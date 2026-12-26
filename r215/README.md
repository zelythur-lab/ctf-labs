# fuzzing入門 AFL++/覆蓋率 (r215)

## 目標
理解 AFL++ 覆蓋率導引模糊測試的基本概念：基本區塊（basic block）、邊緣覆蓋率 bitmap、種子變異與路徑探索，並從模擬的覆蓋率追蹤資料中還原驗證 Token。

## 前置
Python 基本語法、位元組陣列與 XOR 運算、基本區塊與控制流圖概念、命令列引數處理。

## 材料說明
challenge.py：模擬 AFL++ 記錄的基本區塊 ID 陣列（經過有效輸入觸達的路徑）與對應的 XOR 覆蓋率 KEY。

## 任務步驟
1. 閱讀 challenge.py 輸出的「基本區塊 ID 陣列」與「XOR KEY」。
2. 逐位元區將 block_id[i] 與 KEY[i] XOR，轉成 ASCII 字元。
3. 將結果拼接為字串，即為 flag 內容。
4. 組為 flag{r215_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
只處理 challenge.py 列出的 basic_blocks 陣列，依序取出每個區塊 ID。
</details>

<details>
<summary>提示 2（中度）</summary>
block_id 與 KEY 長度相同，將 block_id[i] ^ KEY[i] 轉成字元即可拼出答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
XOR 後的字串即為 r215 的 flag 內容，前綴為 flag{r215_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r215_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
