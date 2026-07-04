import psutil

PROCESS_MAP = {
    "chrome": "chrome.exe",
    "vscode": "Code.exe",
    "vs code": "Code.exe",
    "notepad": "notepad.exe",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
}


def close_app(name):

    name = name.lower()

    for key in PROCESS_MAP:
        if key in name:
            process_name = PROCESS_MAP[key]

            for proc in psutil.process_iter(['name']):
                try:
                    if proc.info['name'] == process_name:
                        proc.kill()
                        return f"Closed {key}"
                except:
                    pass

    return "Application not found"