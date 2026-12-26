import sys
import hashlib

EXPECTED = "7fbf98dd6c292135bd621fcdd995c2943500b8450562c4c557173d4d9c9ba544"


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
    print("[r215] fuzzing入門 AFL++/覆蓋率 - 模擬覆蓋率導引模糊測試")
    basic_blocks = [0x70, 0x44, 0x5f, 0x1b, 0x36, 0x09, 0x01, 0xd7, 0xfc, 0xc4, 0xcf, 0xbe, 0xa4]
    key = [0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77, 0x88, 0x99, 0xaa, 0xbb, 0xcc, 0xdd]
    print("=== 模擬 AFL++ 覆蓋率追蹤（有效輸入觸達的基本區塊）===")
    print("basic_blocks = {}".format(basic_blocks))
    print("xor_key      = {}".format(key))
    print()
    print("說明：每個 basic_block ID 是 AFL++ 記錄到的邊緣 ID，與 KEY 逐位元 XOR")
    print("後即得到 ASCII 字元，拼接即為 flag 內容。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r21x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
