import sys
import hashlib

EXPECTED = "665969ce79929f740977e226e7d39327cb79251809cc9c2e617bae80aa75237d"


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
    print("[r206] ARM/MIPS 韌體逆向 Ghidra 設定 - 模擬 Flash 匯入與資料區解碼")
    BASE_ADDR = 134217728
    DATA_ADDR = 134221824
    KEY_ADDR = 134221888
    ENC = [169, 108, 30, 197, 34, 187, 123, 22, 190, 95, 244, 57, 172, 108, 18]
    KEY = [200, 30, 115, 154, 79, 210, 11, 101, 225, 56, 156, 80]
    print("=== Ghidra 匯入設定建議 ===")
    print("建議語言 (Language)：ARM:LE:Thumb:32 (或 MIPS:LE:32，視韌體而定)")
    print("建議載入位址 (Load Address): {}".format(hex(BASE_ADDR)))
    print("入口點：{}".format(hex(BASE_ADDR + 0x1000)))
    print()
    print("Flash 區段中，位於偏移 0x1000 (對應位址 {}) 的資料：".format(hex(DATA_ADDR)))
    print("ENC = {}".format(ENC))
    print()
    print("鍵值儲存於位址 {}：".format(hex(KEY_ADDR)))
    print("KEY = {}".format(KEY))
    print()
    print("請以正確語言與基址匯入後，以 (位址 - 載入基址) 定位資料，")
    print("將 ENC 與 KEY XOR 還原 ASCII 字串。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r20x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
