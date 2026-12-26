# 系統呼叫與syscall table (r20x)

## 目標
理解系統呼叫透過編號索引 syscall table 找到對應服務常式位址的機制，並從模擬的表格與追蹤序列推導出隱藏字串。

## 前置
系統呼叫分派 (syscall table)、編號對服務常式的映射、位元運算與 ASCII 編碼。

## 材料說明
challenge.py：模擬系統呼叫表與一組系統呼叫追蹤編號序列。

## 任務步驟
1. 依序讀取 TRACE 中的每個系統呼叫編號。
2. 在系統呼叫表中查出對應服務常式位址。
3. 取 addr & 0xFF 得到一個位元組，轉為字元。
4. 依序拼接得到字串，組為 flag{r203_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
表格的「位址」欄位才是關鍵，最低位元組才編碼了字元。
</details>

<details>
<summary>提示 2（中度）</summary>
對每個編號查表後，取位址的低八位 ( & 0xFF )，再用 chr() 轉成字元。
</details>

<details>
<summary>提示 3（詳細）</summary>
依 TRACE 順序拼接所有字元，即為 r203 的 flag 內容，前綴為 flag{r203_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r20x_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
