import speech_recognition as sr

def listen(app=None):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        if app: app.set_state("idle", "Listening...")
        r.pause_threshold = 0.6 # Faster response
        try:
            audio = r.listen(source, timeout=3, phrase_time_limit=5)
            query = r.recognize_google(audio, language='en-in')
            print(f"User: {query}")
            return query.lower()
        except:
            return "none"
