# 記憶體管理與page table (r20x)

## 目標
理解多級頁表 (PGD/PUD/PMD/PTE) 與虛擬地址到實體頁框號 (PFN) 的逐層轉換，並從模擬頁表中提取隱藏字串。

## 前置
分頁記憶體管理、多級頁表結構、虛擬地址位元分割、present 位元、PFN。

## 材料說明
challenge.py：模擬四級頁表項與一組待轉換的虛擬地址。

## 任務步驟
1. 對每個虛擬地址，依 27/18/9/0 位切出 PGD/PUD/PMD/PTE 索引。
2. 逐層查表，確認每級 present=True。
3. 取最終 PTE 的 pfn，計算 pfn & 0xFF 轉為字元。
4. 依序拼接，組為 flag{r204_<字串>} 並用 --check 驗證。

## 分級提示
<details>
<summary>提示 1（輕微）</summary>
虛擬地址的高位位元分別對應 PGD、PUD、PMD、PTE 四級索引。
</details>

<details>
<summary>提示 2（中度）</summary>
任何一級 present=False 即中止；只有全部 present 才能取最終 PTE。
</details>

<details>
<summary>提示 3（詳細）</summary>
最終 PTE 的 pfn & 0xFF 轉成字元，依地址順序拼接即為 r204 flag 內容，前綴 flag{r204_。
</details>

## 驗收方式
執行 `python3 challenge.py` 閱讀題目資料，推導出 flag 後以
`python3 challenge.py --check flag{r20x_......}` 驗證，顯示 `CORRECT` 即為通過。
請不要在題目或檔案中直接寫出 flag。
