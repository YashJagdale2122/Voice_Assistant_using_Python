import speech_recognition as sr
import time
import webbrowser
import playsound
import os
import random
from gtts import gTTS


def speak(text: str) -> None:
    """Convert text to speech and play it."""
    tts = gTTS(text=text, lang="en")
    filename = f"audio-{random.randint(1, 1000000)}.mp3"

    try:
        tts.save(filename)
        playsound.playsound(filename)
        print(text)
    finally:
        if os.path.exists(filename):
            os.remove(filename)


def record_audio(recognizer: sr.Recognizer, prompt: str | None = None) -> str | None:
    """Capture voice input and convert it to text."""
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        if prompt:
            speak(prompt)

        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        speak("Sorry, I did not understand that.")
    except sr.RequestError:
        speak("Speech recognition service is currently unavailable.")
    return None


def handle_command(command: str, recognizer: sr.Recognizer) -> bool:
    """
    Handle voice commands.
    Returns False if the program should exit.
    """
    command = command.lower()

    if "what is your name" in command:
        speak("My name is Assistant")
        return True

    if "what is the time" in command:
        speak(time.ctime())
        return True

    if "search" in command:
        query = record_audio(recognizer, "What do you want to search?")
        if query:
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
            speak(f"Here is what I found for {query}")
        return True

    if "find location" in command:
        location = record_audio(recognizer, "Which location do you want?")
        if location:
            url = f"https://www.google.com/maps/place/{location}"
            webbrowser.open(url)
            speak(f"Here is the location of {location}")
        return True

    if "exit" in command:
        speak("Goodbye.")
        return False

    speak("Sorry, I don't know how to help with that.")
    return True


def main():
    recognizer = sr.Recognizer()
    time.sleep(1)
    speak("How may I help you?")

    running = True
    while running:
        command = record_audio(recognizer)
        if not command:
            continue
        running = handle_command(command, recognizer)


if __name__ == "__main__":
    main()
