import sys
import hashlib

EXPECTED = "d8e822433388055fb7217e9fcde9586f4787dc4d66c455ef632a607b4d38a79b"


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
    print("[r201] Windows kernel 架構與 driver 逆向入門 - 模擬驅動程式 IRP 分派表")
    ENC = [169, 108, 30, 197, 34, 187, 123, 22, 190, 95, 244, 57, 172, 108, 18]
    KEY = [200, 30, 115, 154, 79, 210, 11, 101, 225, 56, 156, 80]
    print("=== 模擬驅動程式 IRP_MJ 主功能分派表 ===")
    print("{:<6} {:<32} {:<12}".format("代碼", "名稱", "處理常式"))
    for code_, name, addr in [
        (0x00,"IRP_MJ_CREATE","0x80011000"),
        (0x02,"IRP_MJ_CLOSE","0x80011020"),
        (0x03,"IRP_MJ_READ","0x80011040"),
        (0x04,"IRP_MJ_WRITE","0x80011060"),
        (0x0E,"IRP_MJ_DEVICE_CONTROL","0x800110A0"),
        (0x0F,"IRP_MJ_INTERNAL_DEVICE_CONTROL","0x800110C0"),
    ]:
        print("{:<6} {:<32} {:<12}".format(hex(code_), name, addr))
    print()
    print("IRP_MJ_DEVICE_CONTROL (0x0E) 對應處理常式位於 0x800110A0。")
    print("該常式的模擬位元組碼中，包含一組經 XOR 加密的驗證 Token：")
    print("ENC = {}".format(ENC))
    print("KEY = {}".format(KEY))
    print()
    print("請將 ENC 與 KEY 逐位元組 XOR，得到 ASCII 字串，即為 flag 內容。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r20x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
