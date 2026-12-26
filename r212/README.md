# macOS/Mach-O 逆向 (r212)

## 目標
理解 macOS Mach-O 檔案結構：Load Commands（LC_SEGMENT_64 / 段）、段內節（Sections，__text / __data）、符號表（LC_SYMTAB）與符號位址，並從模擬的 Mach-O 載入資訊中找出目標符號並解碼旗標。

## 前置
Mach-O 檔案格式基本概念（段、節、Load Command、符號表）、位元組陣列索引、XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬的 Mach-O Load Commands 與段/節資訊、__text 節的原始位元組資料、以及符號表（符號名稱 / 在 __text 中的位移）。符號位移對應的位元組經固定金鑰 XOR 加密即為旗標內容。

## 任務步驟
1. 閱讀 Load Commands，找出 __text 段與其節的位元組資料。
2. 閱讀符號表，取得每個符號在 __text 中的位移（依表列順序）。
3. 將 __text 資料中各符號位移的位元組與 XOR 金鑰 0x2A 做 XOR，轉為 ASCII 字元並拼接。
4. 將結果組為 flag{r212_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
符號表列出的位移即為 __text 位元組陣列的索引；依序讀取該索引處的位元組。
</details>

<details>
<summary>提示 2（中度）</summary>
字元 = chr(__text[位移] ^ 0x2A)，將所有符號對應字元依表列順序拼接即得答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
拼接出的字串即為 r212 旗標內容，前綴為 flag{r212_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r212_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
