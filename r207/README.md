# IoT裝置攻擊面 (r20x)

## 目標
理解 IoT 裝置攻擊面枚舉 (開放埠、預設憑證、未授權端點)，並從模擬的 /config 端點回傳中提取並解碼權杖。

## 前置
IoT 攻擊面概念、常見服務與預設帳密、HTTP endpoint 枚舉、base64 解碼。

## 材料說明
challenge.py：模擬裝置掃描結果與 HTTP /config 端點回傳的 base64 權杖。

## 任務步驟
1. 列出開放埠與服務，找出預設弱密碼與未授權管理介面。
2. 存取 HTTP /config，取得 base64 編碼的 token。
3. base64 解碼 token 得到 ASCII 內容。
4. 組為 flag{r207_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
埠 80 的 /config 與埠 8080 的管理介面是未授權的最弱環節。
</details>

<details>
<summary>提示 2（中度）</summary>
將 /config 回傳的 token 欄位用 base64 解碼。
</details>

<details>
<summary>提示 3（詳細）</summary>
解碼後的字串即為 r207 flag 內容，前綴為 flag{r207_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r20x_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
