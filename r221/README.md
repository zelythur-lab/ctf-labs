# 連網驗證實戰 PyInstaller解包/bytecode patch/CArchive重封裝（模擬資料） (r221)

## 目標
從模擬的 PyInstaller CArchive 區塊資料中，提取位元組並推導驗證 Token。本課僅使用模擬資料，不碰觸真實授權繞過。

## 前置
PyInstaller 打包與 CArchive 基本概念、位元組陣列與 XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬的 PyInstaller CArchive 區塊位元組 carchive_blocks 與對應的 carchive_key。

## 任務步驟
1. 閱讀 challenge.py 輸出的「carchive_blocks」與「carchive_key」。
2. 逐位元區將 carchive_blocks[i] 與 carchive_key[i] XOR，轉成 ASCII 字元。
3. 將結果拼接為字串，即為 flag 內容。
4. 組為 flag{r221_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
只處理 challenge.py 列出的 carchive_blocks 陣列，依序取出每個位元組。
</details>

<details>
<summary>提示 2（中度）</summary>
carchive_blocks 與 carchive_key 長度相同，將 carchive_blocks[i] ^ carchive_key[i] 轉成字元即可拼出答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
XOR 後的字串即為 r221 的 flag 內容，前綴為 flag{r221_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r221_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
