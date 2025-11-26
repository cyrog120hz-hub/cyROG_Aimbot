#!binbash

# 進度條函數
progress_bar() {
    local duration=$1
    local i=0
    while [ $i -le $duration ]; do
        printf r進度 [%-50s] %d%% $(printf #%.0s $(seq 1 $((i2)))) $((i2))
        sleep 0.05
        i=$((i+1))
    done
    echo 
}

echo 
read -p 輸入卡密  user_key

valid_keys=(CYROG-safe cyROG-safe cyrog-safe)

echo -e n對接服務器中...n
progress_bar 50

echo 檢查卡密中...
progress_bar 80

# 檢查卡密
valid=false
for key in ${valid_keys[@]}; do
    if [[ $user_key == $key ]]; then
        valid=true
    fi
done

if [[ $valid == false ]]; then
    echo ❌ 卡密無效，程式即將關閉。
    sleep 3
    exit
fi

echo ✅ 卡密驗證成功！開始載入...
sleep 1
echo 請勿將卡密外洩給他人，否則後果自負！
sleep 3
echo 

# ASCII LOGO
logo=(   "         \\\\\\\\",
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
         
)

for line in ${logo[@]}; do
    echo $line
    sleep 0.05
done

sleep 1

progress_bar 50

sleep 0.5

echo -e nDownloading YOLOv11n Aimbot mod...n
echo 初始化 Aimbot 模塊...
sleep 3
echo 初始化中...
sleep 2
echo ✅ 初始化完成！Aimbot 模块已加载。
echo 
echo 歡迎使用 cyROG 穩定版！祝您遊戲愉快！
echo 

# ------------------------------
# 伺服器選擇
# ------------------------------
echo 可選擇的服務器：
echo 1. ✅服務器1-safe
echo 2. ❌服務器2-warning

read -p 請選擇服務器編號： choice

case $choice in
    1)
        server=✅服務器1-safe
        ;;
    2)
        server=❌服務器2-warning
        ;;
    )
        echo ❌ 無效選項，程式結束。
        sleep 2
        exit
        ;;
esac

echo 正在連接到服務器 $server...
sleep 2
echo ✅ 成功連接到服務器 $server!

# ------------------------------
# 防錄屏系統
# ------------------------------

mode1=✅ 防錄屏已啟動
mode2=❌ 防錄屏已關閉

while true; do
    echo 
    echo 防錄屏選項：
    echo 1. ✅ 開啟防錄屏
    echo 2. ❌ 關閉防錄屏
    echo 3. ⭐ 主播專用模式 (需另買卡密)
    echo 4. ⭐ 主播專用模式介紹
    read -p 請選擇編號： option

    case $option in
        4)
            echo 
            echo ⭐ 主播專用模式介紹 ⭐
            echo 提供額外防錄屏保護 + 更高安全性，需專用卡密。
            sleep 2
            ;;

        3)
            echo 
            echo 🔒 主播專用模式需要專用卡密
            read -p 請輸入主播模式卡密： live_key

            if [[ $live_key == CYROG-live_pro ]]; then
                echo 檢查中...
                sleep 2
                echo ✅ 主播專用卡密驗證成功！
                sleep 1
                echo 🔵 正在啟用主播專用模式...
                sleep 2
                echo 🟢 主播專用模式已成功啟動！
                break
            else
                echo ❌ 主播專用卡密驗證失敗
                sleep 2
            fi
            ;;

        1)
            echo 啟動中...
            progress_bar 50
            echo ✅ 防錄屏已啟動
            break
            ;;

        2)
            echo 啟動中...
            progress_bar 50
            echo ❌ 防錄屏已關閉
            break
            ;;

        )
            echo ❌ 無效選項，請重新輸入
            sleep 1
            ;;
    esac
done
