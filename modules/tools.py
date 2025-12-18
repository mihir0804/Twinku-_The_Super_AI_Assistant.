import os
import screen_brightness_control as sbc
import pyautogui
import pywhatkit
import webbrowser
import requests
import json
import time
import threading

class TwinkuHardware:
    
    def set_brightness(self, level):
        try:
            sbc.set_brightness(level)
            return f"Brightness set to {level}%."
        except Exception as e:
            return "I couldn't change the brightness, sorry!"

    def system_volume(self, action):
        if action == "up":
            pyautogui.press("volumeup", presses=5)
            return "Turning volume up!"
        elif action == "down":
            pyautogui.press("volumedown", presses=5)
            return "Turning volume down."
        elif action == "mute":
            pyautogui.press("volumemute")
            return "Muted the audio."

    def open_app(self, app_name):
        # Common Apps Map
        app_map = {
            "chrome": "chrome.exe",
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "vlc": "vlc.exe",
            "word": "winword.exe",
            "excel": "excel.exe",
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "instagram": "https://www.instagram.com",
            "vscode": "code",
            "spotify": "spotify"
        }
        
        target = app_map.get(app_name.lower())
        
        if target:
            try:
                os.system(f"start {target}")
                return f"Opening {app_name}..."
            except:
                return f"I tried to open {app_name}, but failed."
        else:
            # Generic Windows Search
            pyautogui.press('win')
            pyautogui.sleep(0.5)
            pyautogui.write(app_name)
            pyautogui.press('enter')
            return f"Searching and opening {app_name}."

    def close_app(self, app_name):
        # Common Apps Map for Closing (Process Names)
        # Note: Process names often don't have .exe for taskkill, but some do. 
        # taskkill /IM name.exe /F
        
        # Simple mapping for common apps
        app_map = {
            "chrome": "chrome.exe",
            "notepad": "notepad.exe",
            "calculator": "CalculatorApp.exe", # Windows 10/11 calc
            "vlc": "vlc.exe",
            "word": "winword.exe",
            "excel": "excel.exe",
            "vscode": "Code.exe",
            "spotify": "Spotify.exe"
        }
        
        target = app_map.get(app_name.lower(), f"{app_name}.exe")
        
        if target.startswith("http"):
            return f"I cannot close websites like {app_name}, only desktop apps."

        try:
            os.system(f"taskkill /f /im {target}")
            return f"Closing {app_name}..."
        except:
            return f"I couldn't close {app_name}."

    def send_whatsapp(self, phone_no, message):
        # NOTE: WhatsApp Web must be logged in on Chrome
        try:
            # wait_time=15 gives 15 seconds for web.whatsapp.com to load
            pywhatkit.sendwhatmsg_instantly(phone_no, message, wait_time=15)
            return f"Message sent to {phone_no}."
        except Exception:
            return "I faced an error sending the WhatsApp message."

    def google_search(self, query):
        api_key = os.getenv("GOOGLE_SEARCH_API_KEY")
        cx = os.getenv("SEARCH_ENGINE_ID")
        
        if api_key and cx:
            try:
                url = f"https://www.googleapis.com/customsearch/v1?key={api_key}&cx={cx}&q={query}"
                response = requests.get(url)
                data = response.json()
                
                if "items" in data:
                    results = data["items"][:3]
                    summary = "Here are the top results:\n"
                    for i, item in enumerate(results):
                        summary += f"{i+1}. {item['title']}: {item['snippet']}\n"
                    return summary
                else:
                    return "I found no results via the API."
            except Exception as e:
                print(f"Search API Error: {e}")
                # Fallback
        
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Here is what I found for {query} (opened in browser)."

    def get_weather(self, city="Mumbai"):
        api_key = os.getenv("OPENWEATHER_API_KEY")
        if not api_key:
            return "I don't have a weather API key."
        
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        try:
            response = requests.get(url)
            data = response.json()
            if data["cod"] != 200:
                return f"I couldn't find weather for {city}."
            
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            return f"The weather in {city} is {desc} with a temperature of {temp} degrees Celsius."
        except Exception as e:
            return "I faced an error fetching the weather."

    def get_news(self):
        api_key = os.getenv("NEWS_API_KEY")
        if not api_key:
            return "I don't have a news API key."
        
        url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}"
        try:
            response = requests.get(url)
            data = response.json()
            if data["status"] != "ok":
                return "I couldn't fetch the news."
            
            articles = data["articles"][:3]
            headlines = [f"{i+1}. {art['title']}" for i, art in enumerate(articles)]
            return "Here are the top headlines: " + " ".join(headlines)
        except Exception as e:
            return "I faced an error fetching the news."

    # --- V4.0 FEATURES ---

    def system_power(self, action):
        if action == "shutdown":
            os.system("shutdown /s /t 5")
            return "Shutting down the system in 5 seconds."
        elif action == "restart":
            os.system("shutdown /r /t 5")
            return "Restarting the system in 5 seconds."
        elif action == "lock":
            os.system("rundll32.exe user32.dll,LockWorkStation")
            return "Locking the screen."
        elif action == "sleep":
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
            return "Going to sleep."

    def remember(self, key, value):
        try:
            with open("memory.json", "r") as f:
                data = json.load(f)
        except:
            data = {}
        
        data[key] = value
        
        with open("memory.json", "w") as f:
            json.dump(data, f)
            
        return f"I have remembered that {key} is {value}."

    def recall(self, key):
        try:
            with open("memory.json", "r") as f:
                data = json.load(f)
            return data.get(key, "I don't remember that.")
        except:
            return "My memory is empty."

    def get_screenshot(self):
        # Save screenshot to assets
        path = "assets/screenshot.png"
        screenshot = pyautogui.screenshot()
        screenshot.save(path)
        return path

    # --- V5.0 FEATURES ---

    def play_on_youtube(self, song_name):
        try:
            pywhatkit.playonyt(song_name)
            return f"Playing {song_name} on YouTube."
        except:
            return "I couldn't access YouTube."

    def run_python(self, code):
        try:
            # Capture stdout
            import io
            import sys
            old_stdout = sys.stdout
            redirected_output = sys.stdout = io.StringIO()
            
            # Execute
            exec(code, globals())
            
            sys.stdout = old_stdout
            return redirected_output.getvalue()
        except Exception as e:
            return f"Error executing code: {e}"

    # --- PREMIUM FEATURES (Productivity) ---
    
    def minimize_windows(self):
        pyautogui.hotkey('win', 'd')
        return "I've minimized all windows for you."
        
    def set_timer(self, minutes, app_callback=None):
        def timer_thread():
            time.sleep(minutes * 60)
            # Use os.system to play a sound or notify
            # For now, we can just print or better, if app_callback is passed (like speak function)
            # Since we can't easily callback without the app instance, we will just beep
            for _ in range(3):
                print("\a") # System beep
                time.sleep(1)
            
            # If we want to integrate with the voice out, we need to handle that in main.py mainly
            # but here is a simple notification
            pyautogui.alert(text='Timer Completed!', title='Twinku AI', button='OK')

        t = threading.Thread(target=timer_thread)
        t.daemon = True
        t.start()
        return f"Timer set for {minutes} minutes."

    def manage_todo(self, action, item=None):
        filename = "todo_list.json"
        try:
            if os.path.exists(filename):
                with open(filename, "r") as f:
                    todos = json.load(f)
            else:
                todos = []
        except:
            todos = []

        if action == "add":
            if item:
                todos.append({"task": item, "status": "pending"})
                with open(filename, "w") as f:
                    json.dump(todos, f, indent=4)
                return f"Added '{item}' to your to-do list."
        
        elif action == "list":
            if not todos:
                return "Your to-do list is empty."
            
            report = "Here is your to-do list:\n"
            for i, t in enumerate(todos):
                status = "[x]" if t["status"] == "done" else "[ ]"
                report += f"{i+1}. {status} {t['task']}\n"
            return report
            
        elif action == "clear":
            if os.path.exists(filename):
                os.remove(filename)
            return "I have cleared your to-do list."
            
        return "I didn't understand the to-do command."
