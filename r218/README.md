# 真實惡意程式完整分析進階 (r218)

## 目標
從模擬的惡意程式靜態分析資料中，提取經 XOR 混淆的可疑字串（如 API 名稱、C2 標誌），並還原驗證 Token。

## 前置
惡意程式靜態分析基本概念（字串、匯入表、混淆）、位元組陣列與 XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬從惡意程式中提取的 suspicious_strings 位元組陣列（經 XOR 混淆）與對應的 string_key。

## 任務步驟
1. 閱讀 challenge.py 輸出的「suspicious_strings」與「string_key」。
2. 逐位元區將 suspicious_strings[i] 與 string_key[i] XOR，轉成 ASCII 字元。
3. 將結果拼接為字串，即為 flag 內容。
4. 組為 flag{r218_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
只處理 challenge.py 列出的 suspicious_strings 陣列，依序取出每個位元組。
</details>

<details>
<summary>提示 2（中度）</summary>
suspicious_strings 與 string_key 長度相同，將 suspicious_strings[i] ^ string_key[i] 轉成字元即可拼出答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
XOR 後的字串即為 r218 的 flag 內容，前綴為 flag{r218_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r218_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
