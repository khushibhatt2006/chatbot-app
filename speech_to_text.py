import speech_recognition as sr

def record_audio():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    print("Listening...")
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Sorry, could not understand audio."
    except sr.RequestError:
        return "Could not request results from Google Speech Recognition service."
