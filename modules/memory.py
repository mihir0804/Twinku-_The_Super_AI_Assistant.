import json
import os

# This file stores her memories
MEMORY_FILE = "long_term_memory.json"

def load_memory():
    # If memory file doesn't exist, create an empty one
    if not os.path.exists(MEMORY_FILE):
        return {}
    try:
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    except:
        return {}

def save_memory(key, value):
    data = load_memory()
    data[key] = value
    with open(MEMORY_FILE, 'w') as f:
        json.dump(data, f, indent=4)
    return True

def get_memory(key):
    data = load_memory()
    return data.get(key, None)

def get_all_memories_as_text():
    data = load_memory()
    if not data:
        return "No past memories."
    # Converts {"name": "Mihir"} into "name is Mihir"
    text = ". ".join([f"{k} is {v}" for k, v in data.items()])
    return text
