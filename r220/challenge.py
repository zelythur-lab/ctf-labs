import sys
import hashlib

EXPECTED = "55c6b6e34a6a1f0d4247069f14ede019f084dff58ffe95bb1c8dcc522f58eb79"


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
    print("[r220] 進階綜合挑戰 FLARE-On後段 - 模擬多階段解碼")
    stage_bytes = [0x26, 0x2d, 0x23, 0x31, 0x21, 0x1a, 0x29, 0x2d, 0x17, 0x15, 0x2b, 0x3f, 0x29, 0x12, 0x3d, 0x3b, 0x31, 0x26]
    stage_key = [0x40, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x47, 0x48, 0x49, 0x4a, 0x4b, 0x4c, 0x4d, 0x4e, 0x4f, 0x50, 0x51]
    print("=== 模擬多階段解碼輸出位元組 ===")
    print("stage_bytes = {}".format(stage_bytes))
    print("stage_key   = {}".format(stage_key))
    print()
    print("說明：stage_bytes 是模擬多階段解碼後的位元組，與 stage_key 逐位元 XOR")
    print("後即得到 ASCII 字元，拼接即為 flag 內容。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r21x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
