import sys
import hashlib

EXPECTED = "29defb2bfa538f907c23fd95fed5f000a8be4a50b30136a2ff2e9ed010146bdb"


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
    print("[r216] crash到根因 triage最小化 - 模擬崩潰 triage 與根因分析")
    crash_indices = [0x7b, 0x7c, 0x64, 0x6d, 0x6c, 0x6f, 0x56, 0x65, 0x6e, 0x68, 0x5a, 0x76, 0x6c, 0x6d, 0x75, 0x63, 0x9e, 0x8b]
    triage_key = [0x0f, 0x0e, 0x0d, 0x0c, 0x0b, 0x0a, 0x09, 0x08, 0x07, 0x06, 0x05, 0x04, 0x03, 0x02, 0x01, 0x00, 0xff, 0xfe]
    print("=== 模擬崩潰報告（最小化後的觸發輸入觸及區塊）===")
    print("crash_indices = {}".format(crash_indices))
    print("triage_key    = {}".format(triage_key))
    print()
    print("說明：crash_indices 是最小化輸入觸達的故障基本區塊索引，與 triage_key")
    print("逐位元 XOR 後即得到 ASCII 字元，拼接即為 flag 內容。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r21x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
