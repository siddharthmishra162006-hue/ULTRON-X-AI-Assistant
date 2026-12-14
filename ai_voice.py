from voice import speak, listen
from local_ai import ask_local_ai
from router import handle_command
from conversation_memory import save_message


print("🤖 ULTRON AI VOICE MODE STARTED")

speak("Hello. I am Ultron. How can I help you?")


# Wake-word variations
wake_words = [
    "hey ultron",
    "hey ultra",
    "hi ultron",
    "high ultron",
    "hi ultra",
    "high electron",
    "ulron"
]


# Shutdown commands
exit_words = [
    "exit",
    "quit",
    "shutdown",
    "shut down",
    "stop",
    "goodbye",
    "bye",
    "close ultron",
    "stop ultron"
]


while True:

    # Listen for the wake word or a command
    command = listen()

    if not command:
        continue

    command = command.strip().lower()

    # Check shutdown commands
    if command in exit_words:
        speak("Okay. Shutting down. Goodbye.")
        break

    # Wake-word detection
    if any(word in command for word in wake_words):

        speak("Yes, I am listening.")

        # Listen for the actual command
        command = listen()

        if not command:
            continue

        command = command.strip().lower()

        # Allow shutdown immediately after the wake word
        if command in exit_words:
            speak("Okay. Shutting down. Goodbye.")
            break

    # Save user's command
    save_message("user", command)

    # Handle computer commands
    try:
        result = handle_command(command)

        if result:
            print("ULTRON:", result)
            speak(str(result))

            save_message("assistant", str(result))
            continue

    except Exception as e:
        print("Command Error:", e)
        speak("Sorry, I could not complete that command.")
        continue

    # Handle general AI questions using the local AI brain
    speak("I am thinking.")

    try:
        answer = ask_local_ai(command)

        print("\n🤖 ULTRON:")
        print(answer)

        speak(str(answer))

        save_message("assistant", str(answer))

    except Exception as e:
        print("AI Error:", e)
        speak("Sorry, I encountered an error.")
