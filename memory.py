import json
from pathlib import Path


MEMORY_FILE = Path("ultron_memory.json")


def load_memory():

    if not MEMORY_FILE.exists():
        return {}

    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except Exception:
        return {}


def save_memory(memory):

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4)


def remember(key, value):

    memory = load_memory()

    memory[key] = value

    save_memory(memory)

    return f"I will remember that your {key} is {value}."


def recall(key):

    memory = load_memory()

    if key in memory:
        return f"Your {key} is {memory[key]}."

    return f"I don't remember your {key} yet."
