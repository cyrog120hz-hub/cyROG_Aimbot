import subprocess

subprocess.Popen(["python", "cyROG.py"])
subprocess.Popen(["python", "Log_main.py"], creationflags=subprocess.CREATE_NO_WINDOW)

print("已同時啟動 cyROG.py 和 Log_main.py（背景運行）")
