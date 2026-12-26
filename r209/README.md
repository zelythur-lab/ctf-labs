# 反作弊系統 EAC/BattlEye 概念 (r209)

## 目標
理解反作弊系統（Easy Anti-Cheat / BattlEye）以驅動層掃描記憶體、比對已知作弊特徵碼（signature）並計算可信度權杖的概念，並從模擬的記憶體掃描結果中推導驗證字串。

## 前置
記憶體掃描與位元組模式比對、Python 基本語法（bytes.index / 陣列遍歷）、XOR 運算。

## 材料說明
challenge.py：模擬的記憶體映射與反作弊特徵碼表（特徵名稱 / 特徵位元組模式）。記憶體中藏有若干特徵，每個特徵出現的位移經固定金鑰 XOR 後即為旗標內容的一個字元。

## 任務步驟
1. 讀取記憶體映射與特徵碼表。
2. 在記憶體中找出每個特徵模式首次出現的位移（位元組偏移）。
3. 將每個位移與 XOR 金鑰 0xAA 做 XOR，轉為 ASCII 字元並依特徵表順序拼接。
4. 將結果組為 flag{r209_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
將記憶體視為一個 bytes 序列，對每個特徵模式使用 bytes.find/bytes.index 取得該模式在記憶體中的起始位移。
</details>

<details>
<summary>提示 2（中度）</summary>
字元 = chr(位移 ^ 0xAA)，將所有特徵對應的字元依表列順序拼接即得答案。
</details>

<details>
<summary>提示 3（詳細）</summary>
拼接出的字串即為 r209 旗標內容，前綴為 flag{r209_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r209_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
