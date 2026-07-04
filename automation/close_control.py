import psutil
import os

PROCESS_NAMES = {
    "chrome": "chrome.exe",
    "vscode": "Code.exe",
    "vs code": "Code.exe",
    "notepad": "notepad.exe",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
    "edge": "msedge.exe",
}

def close_any(name: str):
    name = name.lower().strip()

    target = None
    for key, proc in PROCESS_NAMES.items():
        if key in name:
            target = proc
            break

    if not target:
        return "Application not found."

    closed = False
    for p in psutil.process_iter(["name"]):
        try:
            if p.info["name"] == target:
                p.kill()
                closed = True
        except:
            pass

    # Explorer sometimes restarts automatically; kill again if needed
    if target == "explorer.exe" and closed:
        os.system("taskkill /f /im explorer.exe")

    return f"Closed {name}" if closed else "Application not found."