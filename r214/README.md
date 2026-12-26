# 瀏覽器引擎逆向 V8/JavaScriptCore (r214)

## 目標
理解瀏覽器 JavaScript 引擎（V8 / JavaScriptCore）的位元組碼解釋器概念：handler 分派表、位元組碼操作碼與運算元、積存器運算，並從模擬的位元組碼程式中執行並還原旗標。

## 前置
位元組碼解釋器（opcode、操作碼、積存器）、XOR 運算、Python 基本語法。

## 材料說明
challenge.py：模擬的 V8/JSC 位元組碼處理常式表（opcode / 處理常式 / 位址）與一段位元組碼程式。程式使用 LOAD_CHAR / XOR / EMIT 指令，經 XOR 金鑰 0x5A 解碼後輸出旗標內容。

## 任務步驟
1. 閱讀位元組碼處理常式表，確認 LOAD_CHAR / XOR / EMIT / HALT 的 opcode。
2. 模擬執行位元組碼：LOAD_CHAR 載入立即數到積存器；XOR 與立即數 XOR；EMIT 輸出積存器低位元組為 ASCII 字元；HALT 停止。
3. 將輸出的字元拼接為旗標內容。
4. 將結果組為 flag{r214_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
每三個位元組碼為一組：LOAD_CHAR（載入經加密字碼）、XOR（與金鑰 0x5A 解碼）、EMIT（輸出一個字元）。
</details>

<details>
<summary>提示 2（中度）</summary>
積存器初始為 0；LOAD_CHAR 立即數後再 XOR 0x5A，EMIT 輸出 chr(積存器)，依序拼接即得答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
拼接出的字串即為 r214 旗標內容，前綴為 flag{r214_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r214_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
