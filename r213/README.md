# iOS App 逆向概念 (r213)

## 目標
理解 iOS App 逆向分析的概念：Info.plist 權限（entitlements）、class-dump 產生的 Objective-C 類別與方法清單、加密區段（FairPlay 加密）與解密金鑰推導，並從模擬資料中還原旗標。

## 前置
iOS App 架構（ipa、Info.plist、entitlements）、Objective-C 類別/方法概念、位元組 XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬的 entitlements 權限字典、class-dump 類別與方法清單，以及一段經金鑰加密的資料區段。金鑰等於類別數量；加密資料與金鑰 XOR 後即為旗標內容。

## 任務步驟
1. 讀取類別清單，計算類別數量 N 作為 XOR 金鑰。
2. 讀取加密資料區段 ENC。
3. 將 ENC 逐位元組與 N 做 XOR，轉為 ASCII 字元並拼接。
4. 將結果組為 flag{r213_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
加密金鑰不是固定值，而是等於 class-dump 清單中 Objective-C 類別的總數。
</details>

<details>
<summary>提示 2（中度）</summary>
字元 = chr(ENC[i] ^ N)，N 為類別數量，全部拼接即得旗標內容。
</details>

<details>
<summary>提示 3（詳細）</summary>
拼接出的字串即為 r213 旗標內容，前綴為 flag{r213_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r213_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
