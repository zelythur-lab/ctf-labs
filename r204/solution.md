# 記憶體管理與page table 解法

⚠️ 請先自己完成任務，再查看此解法。

## 解法步驟
1. 切出各級索引並逐層遍歷，確認 present=True。
2. 取最終 PTE pfn & 0xFF 再 chr() 轉成字元。
3. 依序拼接得到 "page_table_walk"。
4. flag = flag{r204_page_table_walk}。

## flag
`flag{r204_page_table_walk}`
