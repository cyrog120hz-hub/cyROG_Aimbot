import time
from typing import Self
from tqdm.rich import tqdm


print("對接服務器中...\n")
for i in tqdm(range(50), desc="", leave=False):
    time.sleep(0.05)
# 取得使用者輸入
print("")
user_key = input("輸入卡密: ")

class KeyChecker:
    def __init__(self, key):
        self.key = key

    def check_key(self):
        valid_keys = ["CYROG-safe", "cyROG-safe", "cyrog-safe"]
        return self.key in valid_keys


print("檢查卡密中...")
# 檢查金鑰
for i in tqdm(range(30), desc="檢查進度", leave=False):
    time.sleep(0.05)

checker = KeyChecker(user_key)

if not checker.check_key():
    print("❌ 卡密無效，程式即將關閉。")
    time.sleep(3)
    exit()
print("please wait... 正在云更新自瞄邏輯...")
for i in tqdm(range(200), desc="更新進度", leave=False):
    time.sleep(0.05)

print("✅ 卡密驗證成功！開始載入...\n")
time.sleep(1)
print("請勿將卡密外洩給他人，否則後果自負！")
time.sleep(3)
print("")

# ASCII LOGO
logo = [
    "         \\\\\\\\",
    "      \\\\\\",
    "    \\\\",
    "   \\\\",
    "  \\\\",
    "  \\\\",
    "  \\\\",
    "   \\\\",
    "    \\\\",
    "      \\\\\\",
    "         \\\\\\"
]

for line in logo:
    print(line)
    time.sleep(0.05)

time.sleep(1)

# 彩色進度條
print("\nDownloading YOLOv11n Aimbot mod...\n")

for i in tqdm(range(50), desc="下載進度", leave=False):
    time.sleep(0.05)

# 延遲
time.sleep(0.5)
print("初始化 Aimbot 模块...")
time.sleep(5)
print("✅ 初始化完成！Aimbot 模块已加载。\n")
print("歡迎使用 cyROG 穩定版！祝您遊戲愉快！\n")

# ----------------------------------------------------------------------
# 伺服器選擇系統
# ----------------------------------------------------------------------

class Server:
    def __init__(self, name: str):
        self.name = name

    def connect(self) -> Self:
        print(f"正在連接到服務器: {self.name}...")
        time.sleep(2)
        print(f"✅ 成功連接到服務器: {self.name}!")
        return self

print("可選擇的服務器：")
print("1. ✅服務器1-safe")
print("2. ❌服務器2-warning")

choice = input("請選擇服務器編號：")

server_map = {
    "1": "✅服務器1-safe",
    "2": "❌服務器2-warning",
}

if choice not in server_map:
    print("❌ 無效選項，程式結束。")
    time.sleep(2)

selected = Server(server_map[choice])
selected.connect()

# -------------------- 防錄屏類別 --------------------
class ScreenBlocker:
    def __init__(self, mode):
        self.mode = mode

    def activate(self):
        print(f"正在執行：{self.mode}...")
        for i in tqdm(range(50), desc="啟動中", leave=False):
            time.sleep(0.05)
        print(f"✅ {self.mode}完成！")
        print("防錄屏功能已啟動，請安心遊玩！")


# -------------------- 防錄屏選單 --------------------
mode_map = {
    "1": "✅ 防錄屏已啟動",
    "2": "❌ 防錄屏已關閉",
}

while True:
    print("\n防錄屏選項：")
    print("1. ✅ 開啟防錄屏")
    print("2. ❌ 關閉防錄屏")
    print("3. ⭐ 主播專用模式 (需另買卡密)")
    print("4. ⭐ 主播專用模式介紹")
    choice = input("請選擇編號：")

    if choice == "4":
        print("\n⭐ 主播專用模式介紹 ⭐")
        print("主播專用模式提供額外的防錄屏保護，且性能更強，適合主播使用。")
        print("此模式需要專用卡密，請確保您已購買並擁有有效的主播專用卡密。")
        time.sleep(2)
        continue

    elif choice == "3":
        print("\n🔒 主播專用模式需要專用卡密")
        live_key = input("請輸入主播模式卡密：")
        if live_key == "CYROG-live_pro":
            print("檢查中...")
            time.sleep(2)
            print("✅ 主播專用卡密驗證成功！")
            time.sleep(0.5)
            print("\n🔵 正在啟用主播專用模式...")
            time.sleep(2)
            print("🟢 主播專用模式已成功啟動！")
            break
        else:
            time.sleep(2)
            print("❌ 主播專用卡密驗證失敗，請重新選擇")
            continue

    elif choice in ["1", "2"]:
        screen = ScreenBlocker(mode_map[choice])
        screen.activate()
        break

    else:
        time.sleep(2)
        print("❌ 無效選項，請重新輸入")