import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone(device_index=1) as source:
    print("Speak now...")

    audio = r.listen(
        source,
        timeout=20,
        phrase_time_limit=5
    )

with open("test.wav", "wb") as f:
    f.write(audio.get_wav_data())

print("Audio saved to test.wav")