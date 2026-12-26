# GAP-ANALYSIS：our-titles vs hello-ctf-titles

## 1. 對照方法與限制

- 僅比對「主題標題」（our-titles.txt 的課程主題名稱 vs hello-ctf-titles.txt 的 Hello-CTF 目錄主題清單），不比對、不抄襲任何課程內文。
- **未讀過 Hello-CTF 任何內文**，Hello-CTF 僅以標題清單作為對照參考。
- 「缺」定義：Hello-CTF 標題中出現，而 our-titles 中未以同等主題涵蓋的項目。
- 分組方向：Web、Reverse、Pwn、Crypto、Forensics、Misc、ICS、AI、Blockchain、AWD。
- 套別：入門 / 基礎 / 中階 / 進階 / 專家；優先序：高 / 中 / 低。

## 2. 我們缺的主題（Hello-CTF 有，our-titles 沒有）

### Web
- Docker 安裝與 Docker 漏洞環境 [基礎] [高]：當代 Web CTF 幾乎全在 Docker 跑，缺環境建置主題會卡住實戰入門。
- 虛擬機網路模擬 [基礎] [中]：多層網路與內網橫向移動的前置技能。
- 敏感資訊洩漏 [入門] [中]：資訊收集第一步，我們 Web 資訊收集較薄弱。
- NoSQLi [基礎] [高]：我們僅有 SQLi，NoSQLi 是常見注入變體。
- SSTI [中階] [高]：模板注入常見於現代 Web 框架，我們未涵蓋。
- XXE [中階] [中]：XML 外部實體攻擊，我們未列。
- Python 沙箱逃逸 [中階] [中]：Python 語言擴展常見考點，我們無相關主題。
- 原型鏈污染 [中階] [中]：前端 JS 攻擊面，我們 Web 僅至 XSS 與 PortSwigger 基礎。
- JS 沙箱逃逸 [中階] [中]：與 JS 逆向相關，我們無瀏覽器沙箱主題。
- Java 基礎 / Java 反序列化 / Spring / Java 代碼審計 [中階/進階] [中]：企業 Web 常見，我們僅觸及 PHP 與 Python。
- WAF 繞過 [進階] [中]：進階 Web 注入常受 WAF 阻擋，缺繞過思路。
- 請求走私 [進階] [中]：HTTP 協議層攻擊，我們未涉及。
- 快取投毒 [進階] [低]：較邊緣進階主題。
- XS-Leaks [進階] [低]：側信道類 Web 攻擊，優先較低。
- 密碼學應用 [中階] [中]：Web 中的加解密場景，我們 Crypto 與 Web 未結合。
- 雲與容器 [進階] [中]：現代部署環境，我們無雲端主題。
- 滲透流程 / 立足點 / 內網資訊收集 / 代理隧道 / 橫向移動 / 多層網路 / 域滲透 [進階] [中]：實戰滲透完整鏈條，我們 Web 偏單點漏洞。
- Web + 二進制 / Nday [專家] [低]：混合攻擊面，屬專家級。
- Writeup 復盤 [基礎] [中]：題目復盤與複現方法論，我們有逆向流程但無 Web 復盤。

### Reverse
- C 基礎 [入門] [高]：我們直接從 x86 暫存器開始，缺 C 語言與記憶體模型基礎。
- 儲存結構 [基礎] [中]：程式記憶體佈局前置知識。
- 從零 IDA / IDA 動態調試 [基礎] [高]：IDA 是業界標準逆向工具，我們僅有 Ghidra、gdb、x64dbg。
- 花指令 [基礎] [中]：常見混淆手法，我們未列。
- 異常處理 [中階] [中]：SEH/VEH 等例外機制常用於反除錯與混淆。
- 多線程 [中階] [中]：多執行緒逆向分析，我們未涵蓋。
- TLS 回調 [中階] [中]：Windows 程式執行前回調，常用於反分析。
- Rust [進階] [中]：Rust 二進制逆向日漸常見，我們無相關主題。
- JavaScript 逆向 [中階] [中]：前端/Node.js 逆向，我們僅有瀏覽器引擎概念。
- 解題技巧 [基礎] [中]：CTF 逆向實戰竅門，我們有題解流程但缺技巧彙總。

### Pwn
- WSL2 環境 [入門] [高]：Pwn 實作的常見環境，我們 Pwn 直接開始缺環境建置。
- ROP 技巧 / ROP 進階 [進階] [高]：我們僅有 ROP 入門（ret2libc 概念），缺鏈構造與繞過保護技巧。
- 內核基礎（Pwn 角度）[進階] [中]：我們有 kernel 逆向但缺 kernel pwn 漏洞利用主題。

### Crypto
- 現代密碼 [進階] [中]：橢圓曲線等現代公鑰體制，我們僅至 RSA 基礎與對稱加密。

### Forensics
- 文件簽名表 [基礎] [中]：檔案類型判斷的底層知識，我們僅有 file/strings。
- 音頻隱寫 [基礎] [中]：我們有圖片隱寫，缺音頻隱寫。

### ICS（方向完全缺失）
- S7comm / COTP / MMS [基礎] [高]：PLC 工控協議，我們無任何 ICS 主題。
- Omron Fins / LSIS FEnet / JT/T 808 / MQTT [基礎] [中]：常見工控與物聯網協議。
- IC 卡 / 1527 晶片 / SCD 配置 [中階] [低]：硬體與配置類工控主題。

### AI（方向完全缺失）
- AI 安全入門 / 初識 AI / 第一個神經網路 [入門] [中]：AI 安全是新興方向，我們完全未涉及。

### Blockchain（方向完全缺失）
- Move 簽到 / 所有權 / 時鐘 / 對象與燃氣 / 泛型 [基礎] [中]：Move 語言與區塊鏈合約，我們完全未涉及。

### AWD（方向完全缺失）
- AWD 介紹 / 平台 / Web 技巧 / Pwn 技巧 [中階] [中]：攻防對抗模式，我們無 AWD 主題。

## 3. 我們已有但 Hello-CTF 沒有的優勢主題

- Linux/Arch 終端機入門與日常操作（intro/lesson 1-16）：Hello-CTF 無作業系統基礎方向。
- Bandit 循序漸進實戰（lessons/unit2）：Hello-CTF 無類似逐關闖關路徑。
- Natas Web 實戰系列（lessons/unit3-6）：Hello-CTF 有 Web 主題但無 Natas 這類逐階實戰平台。
- 完整 Reverse 階梯 R101-R312（基礎→0day 專家）：Hello-CTF Reverse 主題較碎片，缺這樣的大綱與階段劃分。
- Windows/Linux kernel 逆向系列（advanced/reverse2）：Hello-CTF Pwn 有內核基礎，但無完整 kernel 逆向主題。
- 惡意程式分析與 IOC 萃取（R125-R134）：Hello-CTF 無惡意代碼分析方向。
- Frida 動態插樁與 Android 逆向完整系列（R114, R126-R129）：Hello-CTF Android 主題較單薄。
- Fuzzing 完整系列（R215-R216, R302-R303）：Hello-CTF 無 fuzzing 主題。
- 側信道攻擊、故障注入、硬體攻擊入門（R307-R309）：Hello-CTF 無硬體/側信道方向。
- 瀏覽器引擎 / V8 JIT 漏洞研究（R214, R304）：Hello-CTF 有 JS逆向但無瀏覽器漏洞研究。
- 負責任揭露與寫研究報告（R311）：Hello-CTF 附錄僅有提問智慧，無負責任揭露主題。

## 4. 架構建議

每個方向底下建議分四層：**環境工具 / 專題 / 進階 / 實戰**。

### Reverse 範例
- 環境工具：x64dbg、Ghidra、IDA、Frida、pwndbg、angr/z3、APKtool/jadx
- 專題：C 基礎與儲存結構、PE/ELF 格式、x86-64/ARM64 指令、加密迴圈還原、殼與脫殼、控制流平坦化、VM 保護
- 進階：kernel 逆向、fuzzing、patch diffing、瀏覽器引擎、側信道、故障注入
- 實戰：CTF 逆向題解題流程、惡意程式完整分析、寫自己的 crackme/分析工具、FLARE-On 後段題

### Web 範例
- 環境工具：Docker 漏洞環境、Burp Suite、curl、瀏覽器開發者工具、Python 腳本
- 專題：HTTP/TLS、Cookie/Session、SOP、SQLi/XSS/SSRF、PHP/Python/Java 語言專題
- 進階：NoSQLi/SSTI/XXE、WAF 繞過、請求走私、快取投毒、XS-Leaks、雲與容器
- 實戰：Natas 系列、PortSwigger Lab、滲透流程、內網橫向移動、Web + 二進制、Writeup 復盤
