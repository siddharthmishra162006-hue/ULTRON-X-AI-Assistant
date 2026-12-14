from face_recognition_module import recognize_enrolled_face
from command_understanding import normalize_command
from pdf_reader import read_pdf, summarize_pdf, ask_pdf_question

from computer import (
    open_youtube,
    open_google,
    open_calculator,
    open_notepad,
    open_file_explorer,
    open_vscode,
    open_downloads,
    open_documents,
    open_desktop,
    open_project_folder,
    take_screenshot,
    search_google,
    open_github,
    open_linkedin,
    open_chatgpt,
    open_gmail,
    open_classroom,
    find_file,
)

from system_info import (
    get_battery,
    get_ram,
    get_cpu,
    get_system_info,
)

from system_control import (
    volume_up,
    volume_down,
    mute_volume,
    unmute_volume,
)

from memory import remember, recall
from plugin_manager import run_plugin, list_plugins

from vision import (
    start_object_detection,
    describe_visible_objects,
    ask_about_object,
    count_visible_objects,
)

from face_detection import count_faces


def handle_command(command):
    """Route supported ULTRON X commands."""

    command = normalize_command(command)

    # FEATURE: START WEBCAM
    camera_commands = [
        "open camera",
        "open webcam",
        "start camera",
        "start webcam",
        "turn on camera"
    ]

    if any(cmd in command for cmd in camera_commands):
        import cv2

        camera = cv2.VideoCapture(0)

        if not camera.isOpened():
            camera.release()
            return "Sorry, I could not open the webcam."

        while True:
            success, frame = camera.read()

            if not success:
                break

            cv2.imshow("ULTRON X - Camera", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        camera.release()
        cv2.destroyAllWindows()

        return "Camera closed successfully."


    # FEATURE 8C: ASK QUESTIONS ABOUT A PDF
    pdf_question_commands = [
        "ask my pdf",
        "ask pdf",
        "question about my pdf",
        "question about pdf",
    ]

    if any(phrase in command for phrase in pdf_question_commands):
        pdf_path = input("Enter the full path of your PDF: ").strip().strip('"')

        question = input("Enter your question about the PDF: ").strip()

        if not question:
            return "Please enter a question about the PDF."

        return ask_pdf_question(pdf_path, question)
        
    
    # FEATURES 13:PDF READER
    pdf_summary_commands = [
        "summarize my pdf",
        "summarize pdf",
        "summarise my pdf",
        "summarise pdf",

    ]
    if any(phrase in command for phrase in pdf_summary_commands):
        pdf_path = input("Enter the full path of your PDF: ").strip().strip('"')
        return summarize_pdf(pdf_path)

    pdf_read_commands = [
        "read my pdf",
        "read pdf",
        "extract pdf text",

    ]

    if any(phrase in command for phrase in pdf_read_commands):
        pdf_path = input("Enter the full path of your pdf: ").strip().strip('"')
        text = read_pdf(pdf_path)

        if text.startswith("I could not") or text.startswith("Please provide"):
            return text

        return "I extracted the PDF text successfully.Here are the first 2000 characters:" + text[:2000]


    # FEATURES 12 : FACE RECOGNITION
    if any(phrase in command for phrase in [
        "recognise me",
        "recognise my face",
        "who am i",
        "identify me",
    ]):
        return recognize_enrolled_face()

    # FEATURES 11: FACE COUNTING
    face_count_commands =[
        "how many faces",
        "count faces",
        "number of faces",
        "how many face",
    ]

    if any(phrase in command for phrase in face_count_commands):
        return count_faces()

    # 1. Check whether a specific object is visible.
    object_questions = {
        "laptop": [
            "can you see a laptop",
            "do you see a laptop",
            "is there a laptop",
        ],
        "cell phone": [
            "can you see a phone",
            "can you see a mobile",
            "do you see a phone",
            "do you see a mobile",
            "is there a phone",
            "is there a mobile",
        ],
        "bottle": [
            "can you see a bottle",
            "do you see a bottle",
            "is there a bottle",
        ],
        "person": [
            "can you see a person",
            "do you see a person",
            "is there a person",
        ],
        "chair": [
            "can you see a chair",
            "do you see a chair",
            "is there a chair",
        ],
        "cup": [
            "can you see a cup",
            "do you see a cup",
            "is there a cup",
        ],
        "book": [
            "can you see a book",
            "do you see a book",
            "is there a book",
        ],
        "keyboard": [
            "can you see a keyboard",
            "do you see a keyboard",
            "is there a keyboard",
        ],
        "mouse": [
            "can you see a mouse",
            "can you see a computer mouse",
            "do you see a mouse",
            "is there a mouse",
        ],
    }

    for object_name, phrases in object_questions.items():
        if any(phrase in command for phrase in phrases):
            return ask_about_object(object_name)

    # 2. Describe objects visible through the webcam.
    if any(phrase in command for phrase in [
        "what can you see",
        "what do you see",
        "describe what you see",
        "identify visible objects",
        "describe the objects",
        "what is in front of you",
    ]):
        return describe_visible_objects()

    # 3. Start real-time object detection.
    if any(phrase in command for phrase in [
        "start object detection",
        "activate vision",
        "start vision",
        "detect objects",
        "open object detection",
    ]):
        start_object_detection()
        return "Object detection session ended."

    # 4. Open websites and applications.
    if "youtube" in command and any(word in command for word in [
        "open", "launch", "start", "youtube"
    ]):
        open_youtube()
        return "Opening YouTube."

    if any(phrase in command for phrase in [
        "open google",
        "open browser",
    ]):
        open_google()
        return "Opening Google."

    if "open calculator" in command or command == "calculator":
        open_calculator()
        return "Opening calculator."

    if "open notepad" in command or command == "notepad":
        open_notepad()
        return "Opening Notepad."

    if any(phrase in command for phrase in [
        "open file explorer",
        "open explorer",
    ]):
        open_file_explorer()
        return "Opening File Explorer."

    if any(phrase in command for phrase in [
        "open vscode",
        "open vs code",
        "open visual studio code",
    ]):
        open_vscode()
        return "Opening Visual Studio Code."

    if "open downloads" in command:
        open_downloads()
        return "Opening Downloads."

    if "open documents" in command:
        open_documents()
        return "Opening Documents."

    if "open desktop" in command:
        open_desktop()
        return "Opening Desktop."

    if any(phrase in command for phrase in [
        "open project folder",
        "open ultron folder",
    ]):
        open_project_folder()
        return "Opening the project folder."

    # 5. Open social and productivity websites.
    if "open github" in command:
        open_github()
        return "Opening GitHub."

    if "open linkedin" in command:
        open_linkedin()
        return "Opening LinkedIn."

    if "open chatgpt" in command:
        open_chatgpt()
        return "Opening ChatGPT."

    if "open gmail" in command:
        open_gmail()
        return "Opening Gmail."

    if any(phrase in command for phrase in [
        "open classroom",
        "open google classroom",
    ]):
        open_classroom()
        return "Opening Google Classroom."

    # 6. Search Google.
    search_phrases = [
        "search google for ",
        "search for ",
        "google search ",
        "search ",
    ]

    for phrase in search_phrases:
        if command.startswith(phrase):
            query = command[len(phrase):].strip()

            if query:
                search_google(query)
                return f"Searching Google for {query}."

    # 7. Screenshot and file search.
    if any(phrase in command for phrase in [
        "take screenshot",
        "capture screenshot",
        "take a screenshot",
    ]):
        take_screenshot()
        return "Screenshot captured."

    if command.startswith("find file "):
        filename = command[len("find file "):].strip()

        if filename:
            return str(find_file(filename))

    # 8. System information.
    if any(phrase in command for phrase in [
        "battery status",
        "battery percentage",
        "battery level",
        "check battery",
    ]):
        return get_battery()

    if any(phrase in command for phrase in [
        "ram status",
        "ram usage",
        "how much ram",
        "memory usage",
    ]):
        return get_ram()

    if any(phrase in command for phrase in [
        "cpu status",
        "cpu information",
        "processor information",
    ]):
        return get_cpu()

    if any(phrase in command for phrase in [
        "system information",
        "system info",
        "computer information",
        "pc information",
    ]):
        return get_system_info()

    # 9. Plugins.
    if any(phrase in command for phrase in [
        "list plugins",
        "show plugins",
        "available plugins",
    ]):
        return "Available plugins: " + ", ".join(list_plugins())

    if "plugin" in command and "battery" in command:
        return run_plugin("battery")

    if "plugin" in command and "ram" in command:
        return run_plugin("ram")

    if "plugin" in command and "cpu" in command:
        return run_plugin("cpu")

    # 10. Volume control.
    if any(phrase in command for phrase in [
        "increase volume",
        "volume up",
        "turn volume up",
    ]):
        volume_up()
        return "Volume increased."

    if any(phrase in command for phrase in [
        "decrease volume",
        "volume down",
        "turn volume down",
    ]):
        volume_down()
        return "Volume decreased."

    if command in ["mute", "mute volume", "mute sound"]:
        mute_volume()
        return "Volume muted."

    if command in ["unmute", "unmute volume", "unmute sound"]:
        unmute_volume()
        return "Volume unmuted."

    # 11. Personal memory.
    if command.startswith("remember that "):
        fact = command[len("remember that "):].strip()

        if fact:
            remember(fact)
            return f"I will remember that {fact}."

    if command.startswith("remember "):
        fact = command[len("remember "):].strip()

        if fact:
            remember(fact)
            return f"I will remember that {fact}."

    if command.startswith("what do you remember"):
        result = recall()

        if result:
            return str(result)

        return "I do not have anything saved in my memory yet."

    if command.startswith("recall "):
        fact = command[len("recall "):].strip()

        if fact:
            return str(recall(fact))

    # 12. Unknown commands go to the local AI brain.
    return None