# crash到根因 triage最小化 (r216)

## 目標
從模擬的 crash 紀錄中進行 triage 最小化：找出導致崩潰的最小觸發輸入與故障基本區塊索引，並從中推導根因驗證 Token。

## 前置
崩潰 dump 基本概念（故障位址、暫存器、存取違規）、位元組陣列與 XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬的 crash 報告（故障基本區塊索引陣列 crash_indices）與對應的 XOR triage KEY。

## 任務步驟
1. 閱讀 challenge.py 輸出的「crash_indices」與「triage_key」。
2. 逐位元區將 crash_indices[i] 與 triage_key[i] XOR，轉成 ASCII 字元。
3. 將結果拼接為字串，即為 flag 內容。
4. 組為 flag{r216_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
只處理 challenge.py 列出的 crash_indices 陣列，依序取出每個故障區塊索引。
</details>

<details>
<summary>提示 2（中度）</summary>
crash_indices 與 triage_key 長度相同，將 crash_indices[i] ^ triage_key[i] 轉成字元即可拼出答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
XOR 後的字串即為 r216 的 flag 內容，前綴為 flag{r216_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r216_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
