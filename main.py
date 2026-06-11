from speech import listen, speak
from ai import ask_ai

print("Jarvis is starting...")

speak("Hello sir. I am Jarvis.")

while True:

    query = listen()

    if not query:
        continue

    if "stop" in query.lower():
        speak("Goodbye sir")
        break

    response = ask_ai(query)

    print("\nAI:", response)

    speak(response)