from memory import remember, recall
from plugin_manager import run_plugin

from system_control import (
    volume_up,
    volume_down,
    mute_volume,
    unmute_volume
)

from system_info import (
    get_battery,
    get_ram,
    get_cpu,
    get_system
)

from computer import (
    open_google,
    open_youtube,
    open_calculator,
    take_screenshot,
    search_google,
    open_notepad,
    open_file_explorer,
    open_vscode,
    open_downloads,
    open_documents,
    open_desktop,
    open_ultron_project,
    open_file,
    find_and_open_file,
    open_github,
    open_linkedin,
    open_chatgpt,
    open_gmail,
    open_google_classroom,
)


def handle_command(command):

    command = command.lower().strip()

    # =========================
    # YOUTUBE
    # =========================
    if any(word in command for word in [
        "open youtube",
        "launch youtube",
        "go to youtube",
        "start youtube",
        "watch youtube"
    ]):
        open_youtube()
        return "Opening YouTube."

    # =========================
    # SYSTEM INFORMATION
    # =========================

    if any(word in command for word in[
        "battery",
        "battery percentage",
        "battery level",
        "battery status"

    ]):
        return get_battery()

    if any(word in command for word in [
        "ram",
        "memory",
        "how much ram"

    ]):
        return get_ram()

    if any(word in command for word in [
        "cpu",
        "processor",
        "what processor"
    ]):
        return get_cpu()

    if any(word in command for word in [
        "operating system",
        "os",
        "windows version",
        "system information"
    ]):
        return get_system()

    # ========================
    # VOLUME CONTROL
    # ========================

    if any(word in command for word in [
        "volume up",
        "increase volume",
        "increase the volume",
        "turn up volume",
        "louder"
    ]):
        return volume_up()

    if any(word in command for word in [
        "volume down",
        "decrease volume",
        "decrease the volume",
        "turn down volume",
        "quieter"
    ]):
        return volume_down()

    if any(word in command for word in [
        "mute",
        "mute volume",
        "mute the volume"
    ]):
        return mute_volume()

    if any(word in command for word in [
        "unmute",
        "unmute volume",
        "unmute the volume"
    ]):
        return unmute_volume()

    # =========================
    # WEBSITE CONTROL
    # =========================

    if any(word in command for word in [
        "open github",
        "launch github",
        "go to github"
    ]):
        open_github()
        return "Opening GitHub."

    if any(word in command for word in [
        "open linkedin",
        "launch linkedin",
        "go to linkedin"
    ]):
        open_linkedin()
        return "Opening LinkedIn."

    if any(word in command for word in [
        "open chatgpt",
        "launch chatgpt",
        "go to chatgpt"
    ]):
        open_chatgpt()
        return "Opening ChatGPT."

    if any(word in command for word in [
        "open gmail",
        "launch gmail",
        "go to gmail"
    ]):
        open_gmail()
        return "Opening Gmail."

    if any(word in command for word in [
        "open google classroom",
        "launch google classroom",
        "go to google classroom"
    ]):
        open_google_classroom()
        return "Opening Google Classroom."

    # =========================
    # MEMORY
    # =========================

    if command.startswith("remember my "):

        data = command.replace("remember my ", "", 1).strip()

        if " is " in data:

            key, value = data.split(" is ", 1)

            key = key.strip()
            value = value.strip()

            if key and value:
                return remember(key, value)

        return "Tell me what you want me to remember."

    # ASK MEMORY
    if (
        command.startswith("what is my ")
        or command.startswith("what's my ")
        or command.startswith("tell me my ")
        or command.startswith("do you remember my ")
    ):

        if command.startswith("what is my "):
            key = command.replace("what is my ", "", 1).strip()

        elif command.startswith("what's my "):
            key = command.replace("what's my ", "", 1).strip()

        elif command.startswith("tell me my "):
            key = command.replace("tell me my ", "", 1).strip()

        else:
            key = command.replace("do you remember my ", "", 1).strip()

        if key:
            return recall(key)

        return "I don't know what you are asking me to remember."

    # =========================
    # GOOGLE
    # =========================
    if any(word in command for word in [
        "open google",
        "launch google",
        "go to google"
    ]):
        open_google()
        return "Opening Google."

    # =========================
    # CALCULATOR
    # =========================
    if any(word in command for word in [
        "open calculator",
        "launch calculator",
        "start calculator"
    ]):
        open_calculator()
        return "Opening calculator."

    # =========================
    # SCREENSHOT
    # =========================
    if any(word in command for word in [
        "take screenshot",
        "take a screenshot",
        "capture screen",
        "capture screenshot"
    ]):
        take_screenshot()
        return "Screenshot taken."

    # =========================
    # NOTEPAD
    # =========================
    if any(word in command for word in [
        "open notepad",
        "launch notepad",
        "start notepad"
    ]):
        open_notepad()
        return "Opening Notepad."

    # =========================
    # FILE EXPLORER
    # =========================
    if any(word in command for word in [
        "open file explorer",
        "open explorer",
        "launch file explorer"
    ]):
        open_file_explorer()
        return "Opening File Explorer."

    # =========================
    # VS CODE
    # =========================
    if any(word in command for word in [
        "open vs code",
        "open vscode",
        "open visual studio code",
        "launch vs code"
    ]):
        open_vscode()
        return "Opening Visual Studio Code."

    # =========================
    # DOWNLOADS
    # =========================
    if any(word in command for word in [
        "open downloads",
        "open download",
        "open downloads folder",
        "open download folder",
        "go to downloads"
    ]):
        open_downloads()
        return "Opening Downloads."

    # =========================
    # DOCUMENTS
    # =========================
    if any(word in command for word in [
        "open documents",
        "open document",
        "open documents folder",
        "open document folder",
        "go to documents"
    ]):
        open_documents()
        return "Opening Documents."

    # =========================
    # DESKTOP
    # =========================
    if any(word in command for word in [
        "open desktop",
        "go to desktop"
    ]):
        open_desktop()
        return "Opening Desktop."

    # =========================
    # ULTRON PROJECT
    # =========================
    if any(word in command for word in [
        "open ultron project",
        "open project ultron",
        "open my ultron project"
    ]):
        open_ultron_project()
        return "Opening the ULTRON project."

    # =========================
    # GOOGLE SEARCH
    # =========================
    search_words = [
        "search for",
        "search",
        "look up",
        "find information about"
    ]

    for word in search_words:

        if command.startswith(word):

            query = command.replace(word, "", 1).strip()

            if query:
                search_google(query)
                return f"Searching Google for {query}."

    # =========================
    # AUTOMATIC FILE OPENING
    # =========================
    if command.startswith("open "):

        filename = command.replace("open ", "", 1).strip()

        # Remove common words from voice commands
        filename = filename.replace("my ", "")
        filename = filename.replace("the ", "")
        filename = filename.replace("python file ", "")
        filename = filename.replace("python file named ", "")
        filename = filename.replace("file named ", "")

        # Add .py if user says only the filename
        if "." not in filename:
            filename = filename + ".py"

        if find_and_open_file(filename):
            return f"Opening {filename}."

        return f"I could not find {filename}."

    # =========================
    # ULTRON X PLUGIN COMMANDS
    # =========================

    if any(phrase in command for phrase in [
        "plugin battery",
        "battery plugin"
    ]):
        return run_plugin("battery")

    if any(phrase in command for phrase in [
        "plugin ram",
        "ram plugin",
        "plugin memory"
    ]):
        return run_plugin("ram")

    if any(phrase in command for phrase in [
        "plugin cpu",
        "cpu plugin",
        "plugin processor"
    ]):
        return run_plugin("cpu")
    

    return None
