import sys
import hashlib

EXPECTED = "679fb2f185b4f09737b407a2cf4820b4b6bc223dea9d683534b8108a0d735d49"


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
    print("[r212] macOS/Mach-O 逆向 - 模擬段、節與符號表解析")
    XOR_KEY = 0x2A
    print("=== Mach-O Load Commands（模擬）===")
    for cmd, name in [
        (0x1, "LC_SEGMENT_64 (__TEXT)"),
        (0x2, "LC_SEGMENT_64 (__DATA)"),
        (0xD, "LC_SYMTAB"),
    ]:
        print("  cmd={:<3} {}".format(cmd, name))
    print()
    TEXT = [
        165, 77, 75, 24, 37, 48, 187, 75, 109, 19, 71, 222, 214, 35, 70, 46,
        73, 30, 63, 114, 31, 69, 25, 113, 23, 68, 148, 78, 73, 60, 157, 69,
        52, 96, 190, 49, 117, 30, 105, 254, 218, 160, 238, 232, 71, 66, 127,
        92, 124, 41, 71, 68, 175, 229, 147, 37, 60, 75, 84, 73, 77, 250, 215,
        69, 39, 160, 174, 179, 254, 233, 78, 47, 138, 242, 33, 31, 158, 228,
        117, 197,
    ]
    print("__text 節位元組資料（長度 {}）：".format(len(TEXT)))
    print(TEXT)
    print()
    print("XOR 金鑰 = 0x2A。")
    print("=== 符號表（符號名稱 / 在 __text 中的位移）===")
    SYMTAB = [
        ("_macho_check", 44),
        ("_entry", 2),
        ("_verify_seg", 59),
        ("_load_cmd", 45),
        ("_crypt_rout", 21),
        ("_vm_prot", 78),
        ("_page_zero", 14),
        ("_dyld_bind", 63),
        ("_objc_msg", 7),
        ("_segment", 27),
        ("_section", 36),
        ("_symbols", 16),
        ("_strings", 31),
        ("_locale", 50),
        ("_version", 10),
        ("_build", 57),
        ("_flags", 51),
        ("_end", 70),
    ]
    for name, off in SYMTAB:
        print("  {:<14} offset={}".format(name, off))
    print()
    print("依符號表順序，取 TEXT[offset] 與 0x2A XOR 後轉為 ASCII 字元並拼接，")
    print("即為旗標內容。格式為 flag{r212_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
