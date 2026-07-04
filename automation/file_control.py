import os

SEARCH_LOCATIONS = [
    os.path.expanduser("~/Desktop"),
    os.path.expanduser("~/Documents"),
    os.path.expanduser("~/Downloads"),
    "C:/Projects"
]


def open_file(name):

    name = name.lower()

    for base in SEARCH_LOCATIONS:

        for root, dirs, files in os.walk(base):

            for f in files:
                if name in f.lower():
                    path = os.path.join(root, f)
                    os.startfile(path)
                    return f"Opening {f}"

            for d in dirs:
                if name in d.lower():
                    path = os.path.join(root, d)
                    os.startfile(path)
                    return f"Opening {d}"

    return None