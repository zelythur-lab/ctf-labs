# 完整性檢查與自修改程式碼 (r211)

## 目標
理解程式完整性檢查（自我校驗碼/檔案雜湊）與自修改程式碼（self-modifying code，SMC）的概念：程式執行前先對自身程式區塊計算雜驗，並在執行時將區塊中的位元組修補（patch）後再計算，以產生驗證金鑰。

## 前置
位元組陣列操作、簡易雜驗（sum/檢核和）、記憶體修補概念、Python 基本語法。

## 材料說明
challenge.py：模擬的程式碼區塊位元組陣列、一處自修改補丁（修補位置與修補值）以及經該雜驗金鑰 XOR 加密的旗標片段。

## 任務步驟
1. 讀取程式碼區塊位元組陣列與補丁（修補位置 P 與修補值 V）。
2. 套用自修改：將 area[P] 置換為 V。
3. 對修補後的區塊計算簡易雜驗 K = sum(區塊) % 256。
4. 將加密片段 ENC 逐位元組與 K 做 XOR，轉為 ASCII 字元並拼接。
5. 將結果組為 flag{r211_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
自修改發生在雜驗計算之前：先把區塊中指定位置的位元組換成補丁值，再求和取模。
</details>

<details>
<summary>提示 2（中度）</summary>
K = sum(修補後區塊) % 256，字元 = chr(ENC[i] ^ K)，全部拼接即得旗標內容。
</details>

<details>
<summary>提示 3（詳細）</summary>
拼接出的字串即為 r211 旗標內容，前綴為 flag{r211_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r211_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
