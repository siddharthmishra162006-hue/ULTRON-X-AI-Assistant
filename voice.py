import speech_recognition as sr
import pyttsx3


def speak(text):
    print("ULTRON:", text)

    engine = pyttsx3.init()
    engine.say(str(text))
    engine.runAndWait()
    engine.stop()


def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except sr.UnknownValueError:
        print("ULTRON: I couldn't understand you.")
        return ""

    except sr.RequestError:
        print("ULTRON: Speech recognition service is unavailable.")
        return ""