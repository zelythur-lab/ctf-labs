import sys
import hashlib

EXPECTED = "3ce517eb40f72c93efd72439996b91bd5e9ec0a6261175df38808dbf22a87c63"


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
    print("[r213] iOS App 逆向概念 - 模擬 class-dump 與加密區段解密")
    print("=== 模擬 Info.plist Entitlements ===")
    ENTITLEMENTS = {
        "get-task-allow": False,
        "application-identifier": "TEAMID.com.example.targetapp",
        "keychain-access-groups": ["TEAMID.com.example.targetapp"],
        "com.apple.developer.applesignin": ["Default"],
    }
    for k, v in ENTITLEMENTS.items():
        print("  {} = {}".format(k, v))
    print()
    print("=== 模擬 class-dump Objective-C 類別與方法 ===")
    CLASSES = [
        ("SpringBoard", ["applicationDidFinishLaunching:", "main"]),
        ("LicenseChecker", ["validateReceipt:", "isDeviceJailbroken", "checkSignature"]),
        ("ReceiptValidator", ["verifyWithAppStore:", "parseReceipt:"]),
        ("AntiTamper", ["integrityCheck", "patchDetected"]),
        ("KeychainHelper", ["loadKey:", "storeKey:"]),
        ("FairPlayCrypto", ["decryptSegment:key:", "deriveKey:"]),
        ("UIApplicationDelegate", ["didFinishLaunchingWithOptions:"]),
        ("UIViewController", ["viewDidLoad"]),
        ("NetworkManager", ["sendTelemetry:"]),
        ("CrashReporter", ["uploadCrash:"]),
    ]
    for name, methods in CLASSES:
        print("  {} : {}".format(name, ", ".join(methods)))
    print()
    print("XOR 解密金鑰 N = Objective-C 類別總數。")
    print("=== 加密資料區段（模擬 FairPlay 加密區段）===")
    ENC = [99, 101, 121, 85, 105, 102, 107, 121, 121, 85, 110, 127, 103, 122]
    print("ENC = {}".format(ENC))
    print()
    print("N 等於上方類別清單中的類別數目；字元 = chr(ENC[i] ^ N)，拼接後即為旗標內容。")
    print("格式為 flag{r213_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
