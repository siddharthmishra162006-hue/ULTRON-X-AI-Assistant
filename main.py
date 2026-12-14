from datetime import datetime

from voice import speak, listen
from computer import open_google, open_youtube, open_calculator, take_screenshot


def ultron_response(command):

    command = command.lower()

    # Greeting
    if "hello" in command or "hi" in command:
        return "Hello! How can I help you?"

    # Time
    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}"

    # Date
    elif "date" in command:
        current_date = datetime.now().strftime("%d %B %Y")
        return f"Today is {current_date}"

    # Identity
    elif "who are you" in command:
        return "I am Ultron, your AI desktop assistant."

    # Google
    elif "open google" in command:
        open_google()
        return "Opening Google."

    # YouTube
    elif "open youtube" in command:
        open_youtube()
        return "Opening YouTube."

    # Calculator
    elif "open calculator" in command or "open calc" in command:
        open_calculator()
        return "Opening calculator."

    # Screenshot
    elif "take screenshot" in command or "screenshot" in command:
        file_path = take_screenshot()
        return f"Screenshot saved as {file_path}."

    # Exit
    elif "exit" in command or "shutdown" in command:
        return "Shutting down Ultron."

    else:
        return "I don't understand that command yet."


print("================================")
print("          U L T R O N")
print("     AI DESKTOP ASSISTANT")
print("================================")

speak("Hello. I am Ultron. Systems are online.")

while True:

    command = listen()

    if command == "":
        continue

    response = ultron_response(command)

    speak(response)

    if "exit" in command or "shutdown" in command:
        break