import threading
import time
import os
from dotenv import load_dotenv
import PIL.Image
from modules.brain import think
from modules.tools import TwinkuHardware
from modules.vision_gui import TwinkuGUI
from modules.voice_in import listen
from modules.voice_out import speak
from modules.memory import save_memory, get_memory
from modules.imagination import generate_selfie
from modules.analyst import TwinkuAnalyst
from modules.avatar_window import avatar_app

# Load Environment Variables
load_dotenv()

# 1. Initialize System
hw = TwinkuHardware()
analyst = TwinkuAnalyst()

# Global App Reference
app = None

def process_command(query):
    # --- HARDWARE CONTROLS ---
    
    # Brightness
    if "brightness" in query:
        if "increase" in query: return hw.set_brightness(100)
        if "decrease" in query: return hw.set_brightness(30)
        nums = [int(s) for s in query.split() if s.isdigit()]
        if nums: return hw.set_brightness(nums[0])
            
    # Volume
    if "volume" in query:
        if "up" in query: return hw.system_volume("up")
        if "down" in query: return hw.system_volume("down")
        if "mute" in query: return hw.system_volume("mute")
        
    # Open Apps
    if "open" in query:
        app_name = query.replace("open", "").strip()
        return hw.open_app(app_name)

    # Close Apps
    if "close" in query:
        app_name = query.replace("close", "").strip()
        return hw.close_app(app_name)
    
    # --- WEB & SOCIAL ---
    
    # WhatsApp
    if "whatsapp" in query and "send" in query:
        speak("Okay, who should I send the message to? Please provide the number.", app)
        # It's better to get number dynamically, but for now, we can prompt.
        # A more advanced version would look up contacts.
        # For this version, let's assume the user will have to speak the number,
        # or we will use a default one.
        # Let's stick to the spec's simpler pywhatkit implementation for now.
        speak("Tell me the message.", app)
        msg = listen(app)
        if msg != "none":
            # --- IMPORTANT ---
            # REPLACE "PHONE_NUMBER_HERE" WITH A REAL WHATSAPP NUMBER
            # e.g. "+919876543210"
            return hw.send_whatsapp("PHONE_NUMBER_HERE", msg) 
        return "I didn't hear the message."

    # Google Search
    if "search for" in query or "google" in query:
        search_term = query.replace("search for", "").replace("google", "").strip()
        return hw.google_search(search_term)

    # Weather
    if "weather" in query:
        # Simple city extraction or default
        city = "Mumbai"
        words = query.split()
        if "in" in words:
            try:
                city_idx = words.index("in") + 1
                if city_idx < len(words):
                    city = words[city_idx]
            except:
                pass
        return hw.get_weather(city)

    # News
    if "news" in query:
        return hw.get_news()

    # --- V4.0 COMMANDS ---
    
    # Power Controls
    if "shutdown system" in query: return hw.system_power("shutdown")
    if "restart system" in query: return hw.system_power("restart")
    if "lock screen" in query: return hw.system_power("lock")
    
    # Memory - Remember
    if "remember that" in query:
        # User: "Remember that my birthday is in July"
        speak("Okay, memorizing that...", app)
        
        # We strip the "remember that" part
        clean_text = query.replace("remember that", "").strip()
        
        # Simple Logic: Save the whole sentence as a 'note'
        import random
        key = f"note_{random.randint(1,999)}" 
        save_memory(key, clean_text)
        
        return "Saved to my permanent memory!"
            
    # Memory - Recall
    if "what is" in query or "what do you remember about" in query:
        key = query.replace("what is", "").replace("what do you remember about", "").strip()
        mem_response = get_memory(key)
        if mem_response:
            return f"{key} is {mem_response}"

    # Ghost Hand (YouTube)
    if "play" in query and "youtube" not in query:
        song = query.replace("play", "").strip()
        speak(f"Playing {song} on YouTube.", app)
        return hw.play_on_youtube(song)

    # Walking Logic
    if "walk" in query or "move" in query:
        speak("Okay, moving to the other side!", app)
        t = threading.Thread(target=avatar_app.walk_across_screen)
        t.start()
        return "I have arrived."

    # Visual Imagination
    if "generate image" in query or "draw" in query or "selfie" in query:
        speak("Okay, let me use my imagination...", app)
        
        description = query.replace("generate image", "").replace("draw", "").replace("selfie", "").strip()
        
        if not description:
            description = "standing in a futuristic city"
            
        return generate_selfie(description)

    # The Analyst
    if "create a table" in query or "excel" in query or "compare" in query:
        speak("Okay, analyzing data and creating the sheet...", app)
        csv_data = think(f"{query}. Output strictly in CSV format.")
        
        if "," in csv_data:
            result = analyst.create_excel(csv_data)
            return result
        else:
            return "I couldn't generate the data format correctly."
            
    if "chart" in query or "graph" in query:
        speak("Drawing the graph now...", app)
        csv_data = think(f"{query}. Output strictly in CSV format with two columns.")
        return analyst.create_chart(csv_data)

    # Visual Intelligence
    if "look at screen" in query or "read screen" in query or "what is on my screen" in query:
        speak("Taking a look...", app)
        image_path = hw.get_screenshot()
        
        try:
            img = PIL.Image.open(image_path)
            img = img.resize((1024, 768))
            img.save(image_path)
        except:
            pass
            
        response = think("Describe what you see on my screen briefly.", image_path)
        return response

    # --- PREMIUM WORK FEATURES ---
    
    # Focus Mode / Privacy
    if "minimize" in query or "hide windows" in query or "focus mode" in query:
        return hw.minimize_windows()
        
    # Timer
    if "timer" in query and ("minute" in query or "min" in query):
        import re
        nums = re.findall(r'\d+', query)
        if nums:
            mins = int(nums[0])
            speak(f"Setting a timer for {mins} minutes.", app)
            return hw.set_timer(mins)
        else:
            return "How many minutes should I set the timer for?"
            
    # To-Do List
    if "todo" in query or "to-do" in query or "list" in query:
        if "add" in query:
            item = query.replace("add", "").replace("to my", "").replace("todo", "").replace("list", "").strip()
            return hw.manage_todo("add", item)
        elif "clear" in query:
            return hw.manage_todo("clear")
        elif "show" in query or "what" in query or "read" in query:
            return hw.manage_todo("list")
            
    # --- BRAIN (GEMINI) ---
    if app: app.set_state("thinking", "Thinking...")
    
    avatar_app.perform_gesture("think")
    response = think(query)
    
    if "look" in response.lower() or "table" in response.lower() or "here is" in response.lower():
        avatar_app.perform_gesture("point")
    else:
        avatar_app.perform_gesture("talk")
    
    # Code Interpreter
    if "```python" in response:
        try:
            code = response.split("```python")[1].split("```")[0].strip()
            speak("I am executing the code...", app)
            result = hw.run_python(code)
            if result:
                if app: app.update_content(f"Code Output:\n{result}")
                return f"Code executed. Output: {result}"
            else:
                return "Code executed successfully."
        except Exception as e:
            return f"I encountered an error executing the code: {e}"
            
    return response

def main_thread():
    # Allow GUI to fully initialize before starting the main loop
    time.sleep(4)
    speak("Hello Mihir! Twinku is online.", app)
    
    while True:
        query = listen(app)
        
        if query == "none":
            continue
            
        if app: app.update_content(f"User: {query}")
            
        if "exit" in query or "bye" in query:
            if app: app.set_state("happy", "Bye!")
            speak("Bye bye! See you soon.", app)
            if app: app.quit()
            os._exit(0) # Force exit
            
        response = process_command(query)
        speak(response, app)

if __name__ == "__main__":
    def start_gui():
        global app
        app = TwinkuGUI()
        app.mainloop()
        
    # GUI must run in the main thread for stability with tkinter
    # So, we start the logic in a background thread
    logic_thread = threading.Thread(target=main_thread)
    logic_thread.daemon = True
    
    # Start Avatar in its own thread
    avatar_thread = threading.Thread(target=avatar_app.start_window)
    avatar_thread.daemon = True

    # Start the threads
    logic_thread.start()
    avatar_thread.start()

    # Start GUI in the main thread
    start_gui()
