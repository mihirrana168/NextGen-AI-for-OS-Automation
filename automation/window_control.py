import pygetwindow as gw

def switch_app(name):

    name = name.lower()

    windows = gw.getWindowsWithTitle("")

    for win in windows:
        if name in win.title.lower():
            win.activate()
            return f"Switching to {win.title}"

    return "Window not found."