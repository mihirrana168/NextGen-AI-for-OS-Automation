import os
import subprocess
import webbrowser

def smart_open(name):

    name = name.strip()

    # open website
    if "." in name:
        webbrowser.open("https://" + name)
        return f"Opening website {name}"

    # try opening as program/file
    try:
        os.startfile(name)
        return f"Opening {name}"
    except:
        pass

    # fallback to Windows search
    try:
        subprocess.Popen(f'explorer search-ms:query={name}', shell=True)
        return f"Searching Windows for {name}"
    except:
        return f"I couldn't find {name}"