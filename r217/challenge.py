import sys
import hashlib

EXPECTED = "70f94da1e5971d0230731a27fab3c275e6f1c8ec64a8b967b457f01d0afa99d1"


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
    print("[r217] patch diffing - 模擬二進位修補差異分析")
    diff_blocks = [0x6a, 0x4a, 0x48, 0x2e, 0x36, 0x30, 0x14, 0xe8, 0xf4, 0xc5, 0xeb, 0xa7, 0xbf, 0x89, 0x9c, 0x60, 0x7c, 0x4d]
    diff_key = [0x1a, 0x2b, 0x3c, 0x4d, 0x5e, 0x6f, 0x70, 0x81, 0x92, 0xa3, 0xb4, 0xc5, 0xd6, 0xe7, 0xf8, 0x09, 0x1a, 0x2b]
    print("=== 模擬修補前後基本區塊位址差異 ===")
    print("diff_blocks = {}".format(diff_blocks))
    print("diff_key    = {}".format(diff_key))
    print()
    print("說明：diff_blocks 是修補後與原本二進位相比，位址發生變更的基本區塊，")
    print("與 diff_key 逐位元 XOR 後即得到 ASCII 字元，拼接即為 flag 內容。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r21x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
