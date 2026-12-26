import sys
import hashlib

EXPECTED = "828b7699bd4a04bf0a77d186f16bf3ebfcd1c065ddaf819c0a2a76c462d1d350"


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
    print("[r219] 寫自己的分析工具 Ghidra script/IDAPython - 模擬反編譯分析工具輸出")
    script_offsets = [0x57, 0x59, 0x5b, 0x57, 0x46, 0x54, 0x69, 0x5e, 0x5c, 0x58, 0x4a, 0x42, 0x48, 0x55, 0x51, 0x51, 0x1f, 0x25, 0x4d, 0x4c, 0x28]
    offset_key = [0x30, 0x31, 0x32, 0x33, 0x34, 0x35, 0x36, 0x37, 0x38, 0x39, 0x3a, 0x3b, 0x3c, 0x3d, 0x3e, 0x3f, 0x40, 0x41, 0x42, 0x43, 0x44, 0x45]
    print("=== 模擬 Ghidra script / IDAPython 反編譯變數位址 ===")
    print("script_offsets = {}".format(script_offsets))
    print("offset_key     = {}".format(offset_key))
    print()
    print("說明：script_offsets 是模擬分析工具提取的變數位址，與 offset_key")
    print("逐位元 XOR 後即得到 ASCII 字元，拼接即為 flag 內容。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r21x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
