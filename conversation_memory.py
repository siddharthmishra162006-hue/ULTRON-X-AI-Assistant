import json
from pathlib import Path


HISTORY_FILE = Path("conversation_history.json")


def load_history():

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except Exception:
        return []


def save_message(role, message):

    history = load_history()

    history.append({
        "role": role,
        "message": message
    })

    # Keep only the last 20 messages
    history = history[-20:]

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def get_recent_history():

    return load_history()


def clear_history():

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump([], file, indent=4)

    return "Conversation history cleared."

def get_history_text():
    history = load_history()

    if not history:
        return "No previous conversation."

    text = ""

    for item in history:
        role = item["role"]
        message = item["message"]

        text += f"{role}: {message}\n"

    return text