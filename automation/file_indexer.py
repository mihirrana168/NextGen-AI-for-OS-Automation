import os
import json

INDEX_FILE = "file_index.json"

DRIVES = ["C:\\"]


def build_index():

    index = {}

    for drive in DRIVES:

        for root, dirs, files in os.walk(drive):

            for name in files + dirs:

                try:
                    path = os.path.join(root, name)
                    index[name.lower()] = path
                except:
                    pass

    with open(INDEX_FILE, "w") as f:
        json.dump(index, f)

    print("File index built successfully.")


def load_index():

    if not os.path.exists(INDEX_FILE):
        return {}

    with open(INDEX_FILE) as f:
        return json.load(f)