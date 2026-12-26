# 韌體提取 binwalk/UART/JTAG (r20x)

## 目標
學習韌體二進位分析：用 binwalk 類比掃描找出各區段偏移，定位 UART 主控台日誌並解碼，理解韌體提取與介面存取。

## 前置
binwalk 基本用法、韌體區段結構、UART 主控台、base64 編碼。

## 材料說明
challenge.py：模擬 binwalk 掃描結果（偏移/說明表）與位於 0xA000 的 base64 編碼 UART 日誌。

## 任務步驟
1. 閱讀掃描結果，找出標記為 UART 主控台日誌的偏移 0xA000。
2. 取得該區段的 base64 字串 UART_LOG_B64。
3. base64 解碼得到 ASCII 內容。
4. 組為 flag{r205_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
在掃描結果中定位偏移 0xA000 的「UART 主控台日誌」項目。
</details>

<details>
<summary>提示 2（中度）</summary>
將 UART_LOG_B64 用 base64 解碼，即可得到可讀字串。
</details>

<details>
<summary>提示 3（詳細）</summary>
解碼後的字串即為 r205 flag 內容，前綴為 flag{r205_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r20x_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
