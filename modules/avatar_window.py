import webview
import threading
import os
import time
import socket
from http.server import HTTPServer, SimpleHTTPRequestHandler
import pyautogui

# Global var to store the actual port
SERVER_PORT = 8000

def get_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        return s.getsockname()[1]

# Background Server
def start_server(port):
    try:
        # Change directory to project root so assets are served correctly
        # Assuming this script is in modules/, we need to go up one level
        os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        
        server = HTTPServer(('127.0.0.1', port), SimpleHTTPRequestHandler)
        # print(f"Avatar Server started on port {port}")
        server.serve_forever()
    except Exception as e:
        print(f"Failed to start avatar server: {e}")

class TwinkuAvatar:
    def __init__(self):
        self.window = None
        global SERVER_PORT
        SERVER_PORT = get_free_port()
        
        t = threading.Thread(target=start_server, args=(SERVER_PORT,))
        t.daemon = True
        t.start()

    def start_window(self):
        url = f"http://127.0.0.1:{SERVER_PORT}/assets/avatar_v4.html"
        
        # Get Screen Size for initial positioning (Right side)
        screen_width, screen_height = pyautogui.size()
        
        initial_x = int(screen_width * 0.75) # 75% across screen
        initial_y = int(screen_height * 0.2) # 20% down
        
        self.window = webview.create_window(
            "Twinku", url=url,
            width=400, height=700,
            frameless=True, transparent=True, on_top=True,
            x=initial_x, y=initial_y
        )
        webview.start()

    def perform_gesture(self, name):
        if self.window: 
            try:
                self.window.evaluate_js(f"triggerAnim('{name}')")
            except:
                pass

    def set_talking(self, state):
        if self.window:
            try:
                self.window.evaluate_js(f"lipSync({'true' if state else 'false'})")
                self.perform_gesture("talk" if state else "idle")
            except:
                pass

    # --- WALKING LOGIC ---
    def walk_across_screen(self):
        if not self.window: return
        
        # Get Screen Size
        screen_width, screen_height = pyautogui.size()
        
        # 1. Trigger walking pose
        self.perform_gesture("idle") 
        # Note: If you have a 'walk' animation, use it here: self.perform_gesture("walk")
        
        # 2. Slide Window from Right to Left
        start_x = int(screen_width * 0.8)
        end_x = int(screen_width * 0.1)
        y_pos = int(screen_height * 0.2)
        
        step = 10
        if start_x > end_x:
            # Moving Left
            for x in range(start_x, end_x, -step):
                self.window.move(x, y_pos)
                time.sleep(0.01)
        else:
            # Moving Right (if needed)
            for x in range(start_x, end_x, step):
                self.window.move(x, y_pos)
                time.sleep(0.01)
            
        # 3. Arrived
        self.perform_gesture("point") # Point at user when arrived

avatar_app = TwinkuAvatar()

def launch_avatar():
    avatar_app.start_window()
