import speech_recognition as sr
import pyttsx3

recognizer = sr.Recognizer()

engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone(device_index=1) as source:

            print("Listening...")

            recognizer.energy_threshold = 300
            recognizer.dynamic_energy_threshold = True

            recognizer.adjust_for_ambient_noise(
                source,
                duration=2
            )

            print("Speak now...")

            audio = recognizer.listen(
                source,
                timeout=20,
                phrase_time_limit=10
            )

        print("Recognizing...")

        text = recognizer.recognize_google(
            audio,
            language="en-US"
        )

        print("You:", text)

        return text

    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""

    except Exception as e:
        print("Error Type:", type(e).__name__)
        print("Error Details:", repr(e))
        return ""