import re

FILLER_PHRASES = [
    "hey ultron",
    "hi ultron",
    "hello ultron",
    "please",
    "could you",
    "would you",
    "will you",
    "for me",
    "ultron",
]

def normalize_command(command):
    """Clean common filler phrases from a voice command."""
    command = command.lower().strip()

    for phrase in FILLER_PHRASES:
        command = re.sub(
            rf"\b{re.escape(phrase)}\b",
            " ",
            command
        )

    command = re.sub(r"[^\w\s]", " ", command)
    command = re.sub(r"\s+", " ", command).strip()

    # convert common application-opening synonyms.
    command = re.sub(
        r"^(launch|start|run)\s+(youtube|google|calculator|notepad|vscode)\b",
        r"open \2",
        command  
    )

    return command.strip()