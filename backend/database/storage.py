import json
import os

DATABASE_FILE = 'backend/database/messages.json'

def load_messages():
    if os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, 'r') as f:
            return json.load(f)
    return []

def save_messages(messages):
    with open(DATABASE_FILE, 'w') as f:
        json.dump(messages, f, indent=2)