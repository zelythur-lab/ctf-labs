import sys
import hashlib

EXPECTED = "af86db791b58c42f4e5320b4478127ea924f192a293869611def21ff09b99529"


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
    print("[r218] 真實惡意程式完整分析進階 - 模擬惡意程式靜態分析")
    suspicious_strings = [0x4d, 0x40, 0x4e, 0x54, 0x45, 0x57, 0x43, 0x78, 0x4e, 0x5c, 0x46, 0x41, 0x73, 0x4c, 0x40, 0x4e, 0x5c, 0x48, 0x41, 0x5a]
    string_key = [0x20, 0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x27, 0x28, 0x29, 0x2a, 0x2b, 0x2c, 0x2d, 0x2e, 0x2f, 0x30, 0x31, 0x32, 0x33]
    print("=== 模擬惡意程式可疑字串（經 XOR 混淆）===")
    print("suspicious_strings = {}".format(suspicious_strings))
    print("string_key         = {}".format(string_key))
    print()
    print("說明：suspicious_strings 是從模擬惡意程式中提取的可疑字串位元組，與")
    print("string_key 逐位元 XOR 後即得到 ASCII 字元，拼接即為 flag 內容。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r21x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
