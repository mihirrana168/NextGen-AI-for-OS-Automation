import pygetwindow as gw

def switch_to(name: str):
    name = name.lower().strip()

    for win in gw.getAllTitles():
        if name in win.lower():
            try:
                w = gw.getWindowsWithTitle(win)[0]
                if w.isMinimized:
                    w.restore()
                w.activate()
                return f"Switched to {win}"
            except:
                pass

    return "Window not found."