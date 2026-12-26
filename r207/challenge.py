import sys
import hashlib

EXPECTED = "6e34955972010588f7423c865f763fac06b12832e1652ba5e16db9fe3b750f1e"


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
    print("[r207] IoT 裝置攻擊面 - 模擬裝置掃描與攻擊面枚舉")
    TOKEN_B64 = 'aW90X2F0dGFja19zdXJmYWNl'
    print("=== IoT 裝置攻擊面掃描結果 ===")
    print("開放埠與服務：")
    for port, svc, detail in [
        (22, "SSH", "預設帳號 admin / 密碼 admin"),
        (23, "Telnet", "未加密，預設帳號 root / 無密碼"),
        (80, "HTTP", "GET /config 回傳裝置設定 JSON"),
        (443, "HTTPS", "自簽憑證，/api/status 可查狀態"),
        (8080, "HTTP-Proxy", "管理介面，未設定驗證"),
        (1883, "MQTT", "topic devices/# 可發布/訂閱"),
    ]:
        print("  {:<5} {:<12} {}".format(port, svc, detail))
    print()
    print("HTTP GET /config 回傳內容 (模擬):")
    print("token = {!r}".format(TOKEN_B64))
    print()
    print("請從攻擊面中找出最弱環節 (預設弱密碼 / 未授權管理介面），")
    print("取得 /config 的 base64 權杖並解碼，內容即為 flag。")
    print()
    print("提示：請從以上模擬資料推導出 flag，格式為 flag{r20x_......}")
    print("用法：python3 challenge.py --check flag{...}")


if __name__ == "__main__":
    main()
