import json
import os

CONTEXT_FILE = "context.json"
MAX_HISTORY = 10

def get_context():
    if not os.path.exists(CONTEXT_FILE):
        return []

    with open(CONTEXT_FILE, "r") as f:
        return json.load(f)

def update_context(role, content):

    history = get_context()

    history.append({
        "role": role,
        "content": content
    })

    # Keep only last N messages
    history = history[-MAX_HISTORY:]

    with open(CONTEXT_FILE, "w") as f:
        json.dump(history, f)