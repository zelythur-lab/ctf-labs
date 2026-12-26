# DRM 保護概念 Denuvo 類 (r210)

## 目標
理解數位版權管理（DRM，Denuvo 類）以裝置指紋（HWID）綁定授權、經過混淆的授權驗證常式與權杖產生的概念，並從模擬的加密授權資料中還原驗證字串。

## 前置
裝置指紋 / HWID 概念、位元組 XOR 運算、授權檢查流程、Python 基本語法。

## 材料說明
challenge.py：模擬的裝置指紋與加密授權資料（ENC），以及固定 XOR 金鑰。授權資料經金鑰 XOR 還原後即為旗標內容。

## 任務步驟
1. 讀取裝置指紋與加密授權資料 ENC。
2. 將 ENC 中每個位元組與 XOR 金鑰 0x3C 做 XOR，轉為 ASCII 字元並拼接。
3. 將結果組為 flag{r210_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
DRM 授權常式通常會將授權權杖與裝置指紋混合；本題中裝置指紋為情境資訊，實際還原僅需對 ENC 進行 XOR 解碼。
</details>

<details>
<summary>提示 2（中度）</summary>
字元 = chr(ENC[i] ^ 0x3C)，將所有結果拼接即得旗標內容字串。
</details>

<details>
<summary>提示 3（詳細）</summary>
拼接出的字串即為 r210 旗標內容，前綴為 flag{r210_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r210_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
