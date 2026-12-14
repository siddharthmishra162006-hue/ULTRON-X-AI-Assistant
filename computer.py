from fileinput import filename
import webbrowser
import pyautogui
from pathlib import Path


def open_google():
    webbrowser.open("https://www.google.com")


def open_youtube():
    webbrowser.open("https://www.youtube.com")


def open_calculator():
    pyautogui.hotkey("win", "r")
    pyautogui.write("calc")
    pyautogui.press("enter")


def take_screenshot():
    screenshot = pyautogui.screenshot()

    screenshot_folder = Path("screenshots")
    screenshot_folder.mkdir(exist_ok=True)

    file_path = screenshot_folder / "ultron_screenshot.png"
    screenshot.save(file_path)

    return str(file_path)

def search_google(query):
    import webbrowser
    import urllib.parse

    encoded_query = urllib.parse.quote(query)
    url = f"https://www.google.com/search?q={encoded_query}"

    webbrowser.open(url)

def open_notepad():
    import subprocess
    subprocess.Popen("notepad.exe")


def open_file_explorer():
    import subprocess
    subprocess.Popen("explorer.exe")


def open_vscode():
    import subprocess
    subprocess.Popen("code")


def open_downloads():
    import subprocess
    subprocess.Popen("explorer.exe shell:Downloads")


def open_documents():
    import subprocess
    subprocess.Popen("explorer.exe shell:Personal")


def open_desktop():
    import subprocess
    subprocess.Popen("explorer.exe shell:Desktop") 

    
def open_ultron_project():

    import subprocess

    folder = r"C:\Users\ASUS\DataAnalysis\Project Ultron"

    subprocess.Popen(["explorer.exe", folder])


def open_file(file_path):

    import subprocess

    subprocess.Popen(["cmd", "/c", "start", "", file_path])

    
    
    
def find_and_open_file(filename):

    import subprocess
    from pathlib import Path

    project_folder = Path(r"C:\Users\ASUS\DataAnalysis\Project Ultron")

    

    # Search inside the project folder
    matches = list(project_folder.rglob(filename))

    if not matches:
        return False

    file_path = matches[0]

    subprocess.Popen(["cmd", "/c", "start", "", str(file_path)])


def open_github():
    webbrowser.open("https://github.com")


def open_linkedin():
    webbrowser.open("https://www.linkedin.com")


def open_chatgpt():
    webbrowser.open("https://chatgpt.com")


def open_gmail():
    webbrowser.open("https://mail.google.com")


def open_google_classroom():
    webbrowser.open("https://classroom.google.com")

    
    return True

def open_project_folder():
    import os

    project_path = r"C:\Users\ASUS\DataAnalysis\Project Ultron"

    if os.path.exists(project_path):
        os.startfile(project_path)
    else:
        print("ULTRON: Project folder not found.")


def open_classroom():
    import webbrowser
    webbrowser.open("https://classroom.google.com")

def find_file(filename):
    import os

    search_locations = [
        os.path.expanduser("~/Desktop"),
        os.path.expanduser("~/Documents"),
        os.path.expanduser("~/Downloads"),
    ]

    matches = []

    for folder in search_locations:
        if not os.path.exists(folder):
            continue

        for root, dirs, files in os.walk(folder):
            # Skip common folders that do not need searching
            dirs[:] = [
                d for d in dirs
                if d not in ["node_modules", ".git", "__pycache__"]
            ]

            for file in files:
                if filename.lower() in file.lower():
                    matches.append(os.path.join(root, file))

    if matches:
        print("ULTRON: Files found:")
        for path in matches[:10]:
            print(path)
        return "\n".join(matches[:10])

    return f"Sorry, I could not find a file named {filename}."