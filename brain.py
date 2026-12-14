def think(command):
    """
    ULTRON's command interpretation system.
    """

    command = command.lower().strip()

    if "google" in command:
        return "open_google"

    elif "youtube" in command:
        return "open_youtube"

    elif "calculator" in command or "calc" in command:
        return "open_calculator"

    elif "screenshot" in command:
        return "take_screenshot"

    elif "time" in command:
        return "time"

    elif "date" in command:
        return "date"

    elif "who are you" in command:
        return "identity"

    elif "hello" in command or "hi" in command:
        return "greeting"

    elif "exit" in command or "shutdown" in command:
        return "exit"

    else:
        return "unknown"

if __name__ == "__main__":

    print(think("please open google"))

    print(think("can you launch youtube"))

    print(think("open calculator"))

    print(think("take a screenshot"))

    print(think("what is the time"))

    print(think("hello ultron"))