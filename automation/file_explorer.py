import os
import subprocess


def open_item(name):

    try:
        os.startfile(name)
        return f"Opening {name}"
    except:
        try:
            subprocess.Popen(f'explorer search-ms:query={name}', shell=True)
            return f"Searching Windows for {name}"
        except:
            return None