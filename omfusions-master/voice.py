import speech_recognition as sr

r = sr.Recognizer()
with sr.Microphone() as source:
    print("Say something:")
    audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        print("You said:", command)
    except sr.UnknownValueError:
        print("Could not understand audio")
    except sr.RequestError:
        print("API unavailable")
