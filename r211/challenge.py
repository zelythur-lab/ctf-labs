import sys
import hashlib

EXPECTED = "bf4a444d5e891f0fdaaa88d0bc201df130f9bffc392cd58748665edd29a5be61"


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
    print("[r211] 完整性檢查與自修改程式碼 - 模擬自我校驗與執行時修補")
    AREA = [16, 32, 48, 64, 80, 96, 112, 128, 144, 160, 176, 192, 208, 224, 240, 1]
    PATCH_ADDR = 5
    PATCH_VALUE = 90
    print("=== 模擬程式碼區塊（16 位元組）===")
    print("AREA = {}".format(AREA))
    print()
    print("自修改補丁（執行前會修改自身程式碼）：")
    print("  修補位置 P = {}".format(PATCH_ADDR))
    print("  修補值     V = {}".format(PATCH_VALUE))
    print()
    print("完整性檢查：套用補丁後，對整個區塊計算 K = sum(區塊) % 256。")
    print("加密旗標片段 ENC（經 K XOR 加密）：")
    ENC = [18, 21, 15, 30, 28, 9, 18, 15, 2, 36, 8, 30, 23, 29, 22, 20, 31]
    print("ENC = {}".format(ENC))
    print()
    print("步驟：area[P] = V；K = sum(area) % 256；旗標 = ''.join(chr(e ^ K) for e in ENC)。")
    print("格式為 flag{r211_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
