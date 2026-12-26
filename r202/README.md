# Linux kernel module逆向 (r20x)

## 目標
理解 Linux 核心模組 (LKM) 如何透過修改 sys_call_table 掛鉤系統呼叫，並從模擬的系統呼叫表快照中辨識被掛鉤項目與模組處理常式內含的驗證資料。

## 前置
Linux 核心系統呼叫表 (sys_call_table)、LKM 掛鉤基本概念、位址區間判斷、XOR 運算。

## 材料說明
challenge.py：模擬系統呼叫表快照（索引/名稱/位址）與被掛鉤 sys_open 處理常式的 ENC 與 KEY 位元組陣列。

## 任務步驟
1. 掃描系統呼叫表，找出位址不屬於核心區間 (0xC0xxxxxx) 的掛鉤項目。
2. 鎖定被掛鉤的 sys_open 處理常式位址 0xF8001000。
3. 讀取該常式給出的 ENC 與 KEY，逐位元組 XOR 還原。
4. 組為 flag{r202_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
核心位址多為 0xC0xxxxxx，模組位址多為 0xF800xxxx；找出後者即為掛鉤點。
</details>

<details>
<summary>提示 2（中度）</summary>
sys_open 索引為 2，其位址 0xF8001000 落在模組區間，即為被掛鉤目標。
</details>

<details>
<summary>提示 3（詳細）</summary>
ENC[i] ^ KEY[i] 轉成字元即拼出 r202 的 flag 內容，前綴為 flag{r202_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r20x_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
