# ctf-labs

CTF 自學課程（[ctf-course](https://www.zelythur.me/ctf-course/)）的配套 lab 材料包。
目前是進階 Reverse R201–R221，一課一資料夾（`r201/` … `r221/`），全部在 main。

每課三個檔案：

- `README.md`：目標、任務步驟、分級提示（摺疊），不含 flag。
- `challenge.py`：純 Python 標準庫、無網路的模擬題目。
  `python3 challenge.py` 印題目資料，`python3 challenge.py --check flag{...}` 驗證。
- `solution.md`：解法與 flag，自己做完再看。

架構參考 Hello-CTF 的目錄編排方式（方向底下分環境工具／專題／進階／實戰），
只參考架構與主題，不抄內容。缺口對照見 `GAP-ANALYSIS.md`。

授權：GPL-3.0，見 `LICENSE`。
