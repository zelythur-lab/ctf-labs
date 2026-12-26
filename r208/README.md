# VMProtect/Themida 原理與對抗 (r208)

## 目標
理解虛擬化保護（VMProtect/Themida）將原生程式碼轉換為自訂位元組碼並經虛擬處理器（VM handler）執行的原理，並從模擬的 VM 處理常式表與位元組碼中還原驗證字串。

## 前置
位元組 XOR 運算、虛擬機/解釋器執行模型（opcode、handler 分派）、Python 基本語法。

## 材料說明
challenge.py：模擬的 VM 處理常式表（opcode / 處理常式名稱 / 處理常式位址）與一段自訂 VM 位元組碼。位元組碼中的每個數值皆經固定金鑰 XOR 混淆，經過 VM 解碼後即為旗標內容。

## 任務步驟
1. 閱讀 VM 處理常式表，確認 PUSH / XOR / OUT / HALT 對應的 opcode 與處理常式位址。
2. 讀取位元組碼，依序取出每個經加密的位元組。
3. 以 XOR 金鑰 0x55 逐位元組還原，將結果轉為 ASCII 字元並拼接。
4. 將結果組為 flag{r208_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
關注 opcode 0x01 (PUSH) 緊跟著 opcode 0x02 (XOR) 之後再由 opcode 0x03 (OUT) 輸出字元的模式，每三個位元組碼對應一個明文字元。
</details>

<details>
<summary>提示 2（中度）</summary>
每個 PUSH 後面的立即數即為經 XOR 0x55 加密的位元組，將其與 0x55 XOR 後轉成字元，依序拼接即得字串。
</details>

<details>
<summary>提示 3（詳細）</summary>
還原出的字串即為 r208 旗標內容，前綴為 flag{r208_，例如 flag{r208_vm_xxxx}。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r208_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
