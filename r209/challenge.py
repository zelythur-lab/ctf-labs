import sys
import hashlib

EXPECTED = "17ee66c35e973ff78bdf375ee5ae98113c924887ab862e31156b30b09978bb1c"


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
    print("[r209] 反作弊系統 EAC/BattlEye 概念 - 模擬記憶體特徵掃描與可信度權杖")
    XOR_KEY = 0xAA
    MEMORY_SIZE = 512
    memory = bytearray(MEMORY_SIZE)
    SIGNATURES = [
        ("aimbot_signature", b"\xAA\xBB\xCC\xDD"),
        ("esp_signature", b"\x11\x22\x33\x44"),
        ("wallhack_signature", b"\xDE\xAD\xBE\xEF"),
        ("triggerbot_signature", b"\xCA\xFE\xBA\xBE"),
        ("noclip_signature", b"\x13\x37\x13\x37"),
        ("speedhack_signature", b"\xDE\xAD\xC0\xDE"),
        ("injector_signature", b"\xBA\xAD\xF0\x0D"),
        ("internal_cheat_signature", b"\x5C\x5C\x5C\x5C"),
        ("external_cheat_signature", b"\xEE\xEE\xEE\xEE"),
        ("menu_hack_signature", b"\xAB\xAB\xAB\xAB"),
        ("skid_tool_signature", b"\xCD\xCD\xCD\xCD"),
        ("dll_inject_signature", b"\xDC\xDC\xDC\xDC"),
        ("kernel_cheat_signature", b"\xE7\xE7\xE7\xE7"),
        ("driver_cheat_signature", b"\xFB\xFB\xFB\xFB"),
        ("memory_edit_signature", b"\x0D\x0D\x0D\x0D"),
        ("process_hollow_signature", b"\xFE\xFE\xFE\xFE"),
        ("anti_ac_signature", b"\x99\x99\x99\x99"),
    ]
    # 旗標內容：ac_integrity_scan
    CHARS = "ac_integrity_scan"
    for i, (name, pat) in enumerate(SIGNATURES):
        offset = (ord(CHARS[i]) ^ XOR_KEY) & 0xFFFF
        memory[offset:offset + len(pat)] = pat
    print("=== 模擬反作弊記憶體掃描區塊（大小 {} 位元組）===".format(MEMORY_SIZE))
    print("記憶體（十六進位，每 16 位元組一行）：")
    for base in range(0, MEMORY_SIZE, 16):
        chunk = memory[base:base + 16]
        print("{:04x}: {}".format(base, " ".join("{:02x}".format(b) for b in chunk)))
    print()
    print("=== 特徵碼掃描表 ===")
    print("{:<28} {}".format("特徵名稱", "位元組模式"))
    for name, pat in SIGNATURES:
        print("{:<28} {}".format(name, pat.hex()))
    print()
    print("XOR 金鑰為 0xAA。每個特徵在記憶體中的出現位移與 0xAA XOR 後，")
    print("依特徵表順序拼接為 ASCII 字串，即為旗標內容。")
    print("格式為 flag{r209_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
