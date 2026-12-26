import sys
import hashlib

EXPECTED = "3dc73ebf3e5821579664aeec9291a4f1261d7d1a998798779d667c36fc05ebc2"


def check(flag):
    if not (flag.startswith("flag{") and flag.endswith("}")):
        print("WRONG")
        return
    h = hashlib.sha256(flag.encode()).hexdigest()
    print("CORRECT" if h == EXPECTED else "WRONG")


def main():
    argv = sys.argv[1:]
    if len(argv) == 2 and argv[0] == "--check":
        check(argv[1])
        return
    print("[r205] 韌體提取 binwalk/UART/JTAG - 模擬韌體掃描與 UART 日誌")
    UART_LOG_B64 = 'ZmlybXdhcmVfdWFydF9zdHJpbmdz'
    print("=== binwalk 模擬掃描結果 (偏移, 說明) ===")
    print("{:<10} {}".format("偏移", "發現項目"))
    for off, desc in [
        (0x0000, "韌體魔數 / 啟動載入程式標頭"),
        (0x1000, "Linux kernel uImage (ARM)"),
        (0x5000, "Squashfs 檔案系統 (0x73717368)"),
        (0x9000, "JTAG IDCODE 區域"),
        (0xA000, "UART 主控台日誌 (base64 編碼)"),
    ]:
        print("{:<10} {}".format(hex(off), desc))
    print()
    print("請依偏移 0xA000 提取 UART 日誌區段，並 base64 解碼：")
    print("UART_LOG_B64 = {!r}".format(UART_LOG_B64))
    print()
    print("解碼後的內容即為 flag 內容。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r20x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
