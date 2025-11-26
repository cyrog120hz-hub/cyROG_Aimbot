import logging
import os
import time
import psutil
import subprocess

# == 基本設定 ==
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
log_dir = os.path.join(BASE_DIR, "logs")
os.makedirs(log_dir, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(log_dir, 'monitor.log')),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


# 你要監控的 Python 程式
target_script_name = "cyROG.py"

# 是否自動重啟（True / False）
AUTO_RESTART = True


def is_program_running(name: str) -> bool:
    """檢查目標程式是否在 process list 中"""
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            if "python" in proc.info['name'].lower():
                cmd = " ".join(proc.info['cmdline'])
                if name in cmd:
                    return True
        except:
            pass
    return False


def restart_program(script: str):
    """重啟 Python 程式"""
    logger.info(f"重新啟動程式: {script}")
    subprocess.Popen(["python", script])


def monitor_loop():
    logger.info(f"開始監控程式: {target_script_name}")

    while True:
        if is_program_running(target_script_name):
            logger.info(f"[正常] {target_script_name} 正在運行")
        else:
            logger.warning(f"[警告] {target_script_name} 沒有在執行！")

            if AUTO_RESTART:
                restart_program(target_script_name)

        time.sleep(1)


if __name__ == "__main__":
    monitor_loop()
