import os
from automation.file_indexer import load_index

file_index = load_index()


def open_file(name):

    name = name.lower()

    for key in file_index:

        if name in key:
            path = file_index[key]

            try:
                os.startfile(path)
                return f"Opening {key}"
            except:
                return "File found but could not open."

    return None