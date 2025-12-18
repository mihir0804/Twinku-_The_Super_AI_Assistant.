import pyttsx3
import os
import requests
import pygame # For playing audio file

engine = pyttsx3.init()
voices = engine.getProperty('voices')
try:
    engine.setProperty('voice', voices[1].id)
except:
    engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 160)

# Initialize Pygame Mixer
try:
    pygame.mixer.init()
except:
    pass

from modules.avatar_window import avatar_app

def speak(text, app=None):
    if app: 
        app.set_state("talking", "Speaking...")
        app.update_content(f"Twinku: {text}")
    print(f"Twinku: {text}")
    
    # Start Lip Sync
    avatar_app.set_talking(True)

    # Check for ElevenLabs
    eleven_key = os.getenv("ELEVENLABS_API_KEY")
    if eleven_key:
        try:
            # Rachel Voice ID (Example)
            voice_id = "21m00Tcm4TlvDq8ikWAM" 
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
            headers = {
                "Accept": "audio/mpeg",
                "Content-Type": "application/json",
                "xi-api-key": eleven_key
            }
            data = {
                "text": text,
                "model_id": "eleven_monolingual_v1",
                "voice_settings": {"stability": 0.5, "similarity_boost": 0.5}
            }
            response = requests.post(url, json=data, headers=headers)
            if response.status_code == 200:
                with open("output.mp3", "wb") as f:
                    f.write(response.content)
                pygame.mixer.music.load("output.mp3")
                pygame.mixer.music.play()
                while pygame.mixer.music.get_busy():
                    pygame.time.Clock().tick(10)
                if app: app.set_state("idle", "Listening...")
                avatar_app.set_talking(False)
                return
        except Exception as e:
            print(f"ElevenLabs Error: {e}")
            avatar_app.set_talking(False)

    # Fallback to pyttsx3
    engine.say(text)
    engine.runAndWait()
    if app: app.set_state("idle", "Listening...")
    avatar_app.set_talking(False)
