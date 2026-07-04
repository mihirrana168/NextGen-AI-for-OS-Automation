import subprocess
import webbrowser
import psutil
import os

# Real application paths (most common Windows installs)
APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "vscode": r"C:\Users\{}\AppData\Local\Programs\Microsoft VS Code\Code.exe".format(os.getlogin()),
    "vs code": r"C:\Users\{}\AppData\Local\Programs\Microsoft VS Code\Code.exe".format(os.getlogin()),
    "file explorer": "explorer.exe"
}


def open_app(name):

    name = name.lower()

    if name in APPS:

        path = APPS[name]

        try:
            subprocess.Popen(path)
            return True
        except:
            return False

    return False




# 🔥 Proper mapping (VERY IMPORTANT)
APP_PROCESS_MAP = {
    "notepad": "notepad.exe",
    "chrome": "chrome.exe",
    "browser": "chrome.exe",
    "youtube": "chrome.exe",
    "vs code": "Code.exe",
    "vscode": "Code.exe",
    "code": "Code.exe",
    "file explorer": "explorer.exe",
    "explorer": "explorer.exe",
    "settings": "SystemSettings.exe"
}


def close_app(name):

    name = name.lower().strip()

    # 🔥 find correct process
    process = None

    for key in APP_PROCESS_MAP:
        if key in name:
            process = APP_PROCESS_MAP[key]
            break

    # if not found → try raw name
    if not process:
        process = name + ".exe"

    try:
        subprocess.run(
            ["taskkill", "/F", "/IM", process],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        return f"Closed {name}"

    except Exception as e:
        return f"Could not close {name}"

def open_website(url):

    if not url.startswith("http"):
        url = "https://" + url

    webbrowser.open(url)


def close_everything():

    safe = ["explorer.exe", "System", "Registry"]

    closed = 0

    for proc in psutil.process_iter(['name']):
        try:
            if proc.info['name'] not in safe:
                proc.kill()
                closed += 1
        except:
            pass

    return f"Closed {closed} applications"