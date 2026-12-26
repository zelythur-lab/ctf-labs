import sys
import hashlib

EXPECTED = "8d8f010a7da77c4da6fdb3f0105796d5bf3a86421bcf76b7be15c8212d916f8e"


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
    print("[r208] VMProtect/Themida 原理與對抗 - 模擬虛擬化保護與 handler 分派表")
    XOR_KEY = 0x55
    HANDLER_TABLE = [
        (0x00, "VM_HALT", "0x90010000"),
        (0x01, "VM_PUSH", "0x90010010"),
        (0x02, "VM_XOR", "0x90010020"),
        (0x03, "VM_OUT", "0x90010030"),
    ]
    print("=== VM 處理常式分派表 ===")
    print("{:<7} {:<12} {:<14}".format("Opcode", "處理常式", "位址"))
    for opcode, name, addr in HANDLER_TABLE:
        print("{:<7} {:<12} {:<14}".format(hex(opcode), name, addr))
    print()
    print("0x01 PUSH imm : 將立即數壓入積存器")
    print("0x02 XOR imm  : 積存器與立即數 XOR")
    print("0x03 OUT      : 將積存器低位元組輸出為 ASCII 字元")
    print("0x00 HALT     : 停止執行")
    print()
    ENC = [0x23, 0x38, 0x0a, 0x3d, 0x34, 0x3b, 0x31, 0x0a, 0x3d, 0x34, 0x3b, 0x31, 0x39, 0x30, 0x21]
    print("模擬 VM 位元組碼（PUSH/XOR/OUT 重複，每組解碼為一個字元）：")
    print("ENC = {}".format(ENC))
    print()
    print("每個 PUSH 立即數經 XOR 0x55 後即為旗標內容的一個 ASCII 字元。")
    print("請推導出 flag，格式為 flag{r208_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
