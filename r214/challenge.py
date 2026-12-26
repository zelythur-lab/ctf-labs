import sys
import hashlib

EXPECTED = "8bb96ab52fe7b31eeb4f6f5e1b6c2db1421794f50aa2751ebabd8f70650be81f"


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
    print("[r214] 瀏覽器引擎逆向 V8/JavaScriptCore - 模擬位元組碼解釋器執行")
    XOR_KEY = 0x5A
    HANDLER_TABLE = [
        (0x00, "HALT", "0xA0010000"),
        (0x01, "LOAD_CHAR", "0xA0010010"),
        (0x02, "XOR", "0xA0010020"),
        (0x03, "EMIT", "0xA0010030"),
    ]
    print("=== 位元組碼處理常式分派表（模擬 V8 Interpreter / JSC LLInt）===")
    print("{:<7} {:<12} {:<14}".format("Opcode", "處理常式", "位址"))
    for opcode, name, addr in HANDLER_TABLE:
        print("{:<7} {:<12} {:<14}".format(hex(opcode), name, addr))
    print()
    print("0x01 LOAD_CHAR imm : 積存器 = imm")
    print("0x02 XOR imm       : 積存器 ^= imm")
    print("0x03 EMIT          : 輸出 chr(積存器 & 0xFF)")
    print("0x00 HALT          : 停止執行")
    print()
    print("XOR 金鑰 = 0x5A。模擬位元組碼程式（op, operand）：")
    BYTECODE = [
        (0x01, 44), (0x02, 0x5A), (0x03, 0),
        (0x01, 98), (0x02, 0x5A), (0x03, 0),
        (0x01, 5), (0x02, 0x5A), (0x03, 0),
        (0x01, 56), (0x02, 0x5A), (0x03, 0),
        (0x01, 35), (0x02, 0x5A), (0x03, 0),
        (0x01, 46), (0x02, 0x5A), (0x03, 0),
        (0x01, 63), (0x02, 0x5A), (0x03, 0),
        (0x01, 57), (0x02, 0x5A), (0x03, 0),
        (0x01, 53), (0x02, 0x5A), (0x03, 0),
        (0x01, 62), (0x02, 0x5A), (0x03, 0),
        (0x01, 63), (0x02, 0x5A), (0x03, 0),
        (0x01, 5), (0x02, 0x5A), (0x03, 0),
        (0x01, 51), (0x02, 0x5A), (0x03, 0),
        (0x01, 52), (0x02, 0x5A), (0x03, 0),
        (0x01, 46), (0x02, 0x5A), (0x03, 0),
        (0x01, 63), (0x02, 0x5A), (0x03, 0),
        (0x01, 40), (0x02, 0x5A), (0x03, 0),
        (0x01, 42), (0x02, 0x5A), (0x03, 0),
        (0x00, 0),
    ]
    for op, operand in BYTECODE:
        print("  {:<10} {}".format({0x00: "HALT", 0x01: "LOAD_CHAR", 0x02: "XOR", 0x03: "EMIT"}[op], operand))
    print()
    print("模擬執行上述位元組碼，輸出的字元拼接即為旗標內容。")
    print("格式為 flag{r214_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
