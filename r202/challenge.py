import sys
import hashlib

EXPECTED = "783afefa939f29dfed996223240e37913bcd66ca7d9323e863dab316aa0490b0"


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
    print("[r202] Linux kernel module 逆向 - 模擬系統呼叫表與 LKM 掛鉤")
    ENC = [169, 108, 30, 197, 34, 187, 123, 22, 190, 95, 244, 57, 172, 108, 18]
    KEY = [200, 30, 115, 154, 79, 210, 11, 101, 225, 56, 156, 80]
    print("=== 模擬系統呼叫表快照 (index, 名稱, 位址) ===")
    print("{:<6} {:<20} {:<14}".format("索引", "系統呼叫", "位址"))
    for idx, name, addr in [
        (0,"read","0xC0105000"),
        (1,"write","0xC0105100"),
        (2,"open","0xF8001000"),
        (3,"close","0xC0105300"),
        (4,"stat","0xC0105400"),
        (5,"fstat","0xF8002000"),
        (6,"lstat","0xF8003000"),
        (7,"poll","0xC0105700"),
    ]:
        print("{:<6} {:<20} {:<14}".format(idx, name, addr))
    print()
    print("位址落在 0xF800xxxx 區間者為被核心模組 (LKM) 掛鉤的系統呼叫。")
    print("被掛鉤的 sys_open 處理常式位於 0xF8001000，其模組 .text 區段中包含：")
    print("ENC = {}".format(ENC))
    print("KEY = {}".format(KEY))
    print()
    print("請找出被掛鉤的 sys_open 處理常式，將 ENC 與 KEY XOR 還原 ASCII 字串。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r20x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
