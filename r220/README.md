# 進階綜合挑戰 FLARE-On後段 (r220)

## 目標
從模擬的 FLARE-On 後段多階段解碼資料中，逐層還原位元組並推導驗證 Token。

## 前置
多階段位元組解碼概念、位元組陣列與 XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬的多階段解碼輸出 stage_bytes 與對應的 stage_key。

## 任務步驟
1. 閱讀 challenge.py 輸出的「stage_bytes」與「stage_key」。
2. 逐位元區將 stage_bytes[i] 與 stage_key[i] XOR，轉成 ASCII 字元。
3. 將結果拼接為字串，即為 flag 內容。
4. 組為 flag{r220_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
只處理 challenge.py 列出的 stage_bytes 陣列，依序取出每個位元組。
</details>

<details>
<summary>提示 2（中度）</summary>
stage_bytes 與 stage_key 長度相同，將 stage_bytes[i] ^ stage_key[i] 轉成字元即可拼出答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
XOR 後的字串即為 r220 的 flag 內容，前綴為 flag{r220_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r220_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
