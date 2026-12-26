import sys
import hashlib

EXPECTED = "060b4178b4da6541d7ccbc8091c8e442acd98815a9c9c77bf1cc9ee89ed43414"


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
    print("[r210] DRM 保護概念 Denuvo 類 - 模擬裝置綁定授權驗證")
    XOR_KEY = 0x3C
    HWID = "A1B2-C3D4-E5F6-0718"
    print("=== 模擬 DRM 裝置指紋 ===")
    print("HWID = {}".format(HWID))
    print()
    print("授權驗證常式（經過控制流混淆與虛擬化保護）會將加密授權資料")
    print("與裝置指紋及固定金鑰進行運算，產生可執行權杖。")
    print("本題提供模擬後的加密授權資料 ENC：")
    ENC = [0x58, 0x4E, 0x51, 0x63, 0x50, 0x55, 0x5F, 0x59, 0x52, 0x4F, 0x59, 0x63, 0x5E, 0x50, 0x53, 0x5E]
    print("ENC = {}".format(ENC))
    print()
    print("XOR 金鑰為 0x3C。將 ENC 逐位元組與金鑰 XOR 後轉為 ASCII 字元，")
    print("拼接即為旗標內容。格式為 flag{r210_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
