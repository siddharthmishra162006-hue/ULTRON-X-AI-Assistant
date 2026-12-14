import requests

from conversation_memory import get_recent_history

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "llama3.2:3b"


def ask_local_ai(question):
    """Answer a question using local AI and recent conversation history."""

    try:
        messages = [
            {
                "role": "system",
                "content": (
                    "You are ULTRON, a helpful desktop voice assistant. "
                    "Answer clearly and naturally. "
                    "Use the recent conversation to understand follow-up "
                    "questions. Do not claim you performed an action unless "
                    "it was actually completed."
                )
            }
        ]

        # Add recent conversation history.
        history = get_recent_history()

        for item in history[-10:]:
            role = item.get("role", "")
            message = item.get("message", "")

            if role in ("user", "assistant") and message:
                messages.append({
                    "role": role,
                    "content": message
                })

        # Add the current question.
        messages.append({
            "role": "user",
            "content": question
        })

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "messages": messages,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        return response.json()["message"]["content"]

    except requests.exceptions.ConnectionError:
        return (
            "I cannot connect to my local AI brain. "
            "Please check whether Ollama is running."
        )

    except requests.exceptions.Timeout:
        return "My AI brain took too long to respond."

    except requests.exceptions.RequestException as error:
        print("Local AI Error:", error)
        return "Sorry, I could not process that question."