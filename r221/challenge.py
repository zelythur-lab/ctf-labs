import sys
import hashlib

EXPECTED = "bc2b1fb95ff610d5104d33b0a259b7ab4de942a01bf8a43885fafea635f46327"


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
    print("[r221] 連網驗證實戰 PyInstaller解包/bytecode patch/CArchive重封裝 - 模擬資料（不碰真實授權繞過）")
    carchive_blocks = [0x20, 0x28, 0x3b, 0x3d, 0x27, 0x21, 0x17, 0x0b, 0x0c, 0x3c, 0x28, 0x04, 0x2e, 0x38, 0x2e, 0x1e, 0x0c, 0x0a, 0x11, 0x16, 0x0d, 0x08]
    carchive_key = [0x50, 0x51, 0x52, 0x53, 0x54, 0x55, 0x56, 0x57, 0x58, 0x59, 0x5a, 0x5b, 0x5c, 0x5d, 0x5e, 0x5f, 0x60, 0x61, 0x62, 0x63, 0x64, 0x65]
    print("=== 模擬 PyInstaller CArchive 區塊位元組 ===")
    print("carchive_blocks = {}".format(carchive_blocks))
    print("carchive_key    = {}".format(carchive_key))
    print()
    print("說明：carchive_blocks 是模擬 CArchive 區塊位元組，與 carchive_key 逐位元 XOR")
    print("後即得到 ASCII 字元，拼接即為 flag 內容。僅為模擬資料，不涉及真實授權繞過。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r21x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
