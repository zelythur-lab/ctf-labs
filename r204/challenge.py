import sys
import hashlib

EXPECTED = "0a9aeb23447e5861f6a9e0f119ab3aad1eb0413a2ba943f81f434cf91537dc3c"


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
    print("[r204] 記憶體管理與 page table - 模擬多級頁表與虛擬地址轉換")
    PAGES = {4096: (0, 0, 8, 0, 65648), 1073745920: (8, 0, 8, 0, 65889), 2147487744: (16, 0, 8, 0, 66151), 3221229568: (24, 0, 8, 0, 66405), 4294971392: (32, 0, 8, 0, 66655), 5368713216: (40, 0, 8, 0, 66932), 6442455040: (48, 0, 8, 0, 67169), 7516196864: (56, 0, 8, 0, 67426), 8589938688: (64, 0, 8, 0, 67692), 9663680512: (72, 0, 8, 0, 67941), 10737422336: (80, 0, 8, 0, 68191), 11811164160: (88, 0, 8, 0, 68471), 12884905984: (96, 0, 8, 0, 68705), 13958647808: (104, 0, 8, 0, 68972), 15032389632: (112, 0, 8, 0, 69227)}
    print("=== 模擬四級頁表項 (PGD, PUD, PMD, PTE 索引與最終 PTE pfn) ===")
    print("虛擬地址 -> (PGD索引, PUD索引, PMD索引, PTE索引, 最終PTE的pfn)")
    for va in sorted(PAGES):
        print(hex(va), "->", PAGES[va])
    print()
    print("給定以下虛擬地址，請逐層遍歷頁表：PGD->PUD->PMD->PTE。")
    print("每級都必須 present=True，否則該地址無效。")
    print("取最終 PTE 的 pfn，計算 pfn & 0xFF，轉成 ASCII 字元並依序拼接。")
    print("VAs = {}".format(sorted(PAGES)))
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r20x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
