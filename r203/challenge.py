import sys
import hashlib

EXPECTED = "437af90040d23fc8e102107be45d8b9d378c12d8adc92ce21a9a46bccf584c52"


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
    print("[r203] 系統呼叫與 syscall table - 模擬系統呼叫表與追蹤紀錄")
    SYSCALLS = {0: ('read', 3222274160), 1: ('write', 3223126111), 2: ('open', 3222995052), 3: ('close', 3222863969), 4: ('stat', 3223191661), 5: ('fstat', 3222929506), 6: ('lstat', 3223257185), 7: ('poll', 3223060581)}
    TRACE = [0, 3, 5, 2, 7, 1, 4, 6]
    print("=== 模擬系統呼叫表 (編號, 名稱, 服務常式位址) ===")
    print("{:<6} {:<10} {:<14}".format("編號", "名稱", "位址"))
    for num in sorted(SYSCALLS):
        name, addr = SYSCALLS[num]
        print("{:<6} {:<10} {:<14}".format(num, name, hex(addr)))
    print()
    print("捕獲到的系統呼叫追蹤編號序列：")
    print("TRACE = {}".format(TRACE))
    print()
    print("請依序查表將每個編號解析為服務常式位址，取位址的最低位元組 (addr & 0xFF)，")
    print("轉成 ASCII 字元並依序拼接，即為 flag 內容。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r20x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
