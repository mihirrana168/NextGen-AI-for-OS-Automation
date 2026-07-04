import os
import subprocess
import webbrowser

APP_PATHS = {
    "vscode": r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe",
    "vs code": r"%LOCALAPPDATA%\Programs\Microsoft VS Code\Code.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "file explorer": "explorer.exe",
    "explorer": "explorer.exe",
}

def open_any(name: str):
    name = name.lower().strip()

    # Website
    if "." in name:
        webbrowser.open("https://" + name)
        return f"Opening website {name}"

    # Known apps
    for key, path in APP_PATHS.items():
        if key in name:
            path = os.path.expandvars(path)
            subprocess.Popen(path)
            return f"Opening {key}"

    # Direct open (files/folders if exact path/name works)
    try:
        os.startfile(name)
        return f"Opening {name}"
    except:
        pass

    # Windows search fallback
    subprocess.Popen(f'explorer search-ms:query={name}', shell=True)
    return f"Searching Windows for {name}"