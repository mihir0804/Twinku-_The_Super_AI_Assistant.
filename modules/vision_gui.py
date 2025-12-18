import customtkinter as ctk
import tkinter as tk
from PIL import Image, ImageTk
import random
import time
import threading
import os

class TwinkuGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Basic Window Setup
        self.title("Twinku AI - Premium Dashboard")
        
        # Dynamic Sizing
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        
        # Use 60% of screen width, 70% of height
        w = int(screen_width * 0.6)
        h = int(screen_height * 0.7)
        x = int(screen_width * 0.02) # Left aligned
        y = int(screen_height * 0.1)
        
        self.geometry(f"{w}x{h}+{x}+{y}")
        
        # --- THEME ---
        ctk.set_appearance_mode("Dark")
        self.configure(fg_color="#050505") # Deep Black

        # --- ASSETS LOADING (Safe Mode) ---
        self.assets = {}
        self.load_assets()

        # --- LAYOUT ---
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # 1. SIDEBAR (Left)
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#111111")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        
        # Face Area
        self.face_label = ctk.CTkLabel(self.sidebar, text="", image=self.assets.get("idle"))
        self.face_label.pack(pady=30)
        
        self.status_label = ctk.CTkLabel(self.sidebar, text="ONLINE", font=("Roboto", 16, "bold"), text_color="#00FF00")
        self.status_label.pack(pady=5)

        # Dashboard Info
        self.info_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.info_frame.pack(pady=20, fill="x", padx=10)
        
        self.cpu_label = ctk.CTkLabel(self.info_frame, text="CPU: 12%", anchor="w")
        self.cpu_label.pack(fill="x")
        self.mem_label = ctk.CTkLabel(self.info_frame, text="RAM: 4.2GB", anchor="w")
        self.mem_label.pack(fill="x")
        
        # 2. MAIN CHAT AREA (Right)
        self.main_area = ctk.CTkFrame(self, fg_color="transparent")
        self.main_area.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
        # Header
        self.header = ctk.CTkLabel(self.main_area, text="TWINKU AI // V5.0 PREMIUM", font=("Orbitron", 20, "bold"), text_color="#FF6600", anchor="w")
        self.header.pack(fill="x", pady=(0, 20))
        
        # Chat Console
        self.console = ctk.CTkTextbox(self.main_area, font=("Consolas", 14), fg_color="#0F0F0F", text_color="#EEEEEE", wrap="word")
        self.console.pack(fill="both", expand=True)
        self.console.insert("0.0", "System initialized...\nWaiting for voice input...\n")
        self.console.configure(state="disabled")

        # 3. BOTTOM BAR
        self.entry_var = tk.StringVar()
        self.entry = ctk.CTkEntry(self.main_area, textvariable=self.entry_var, placeholder_text="Type command override...", height=40, border_color="#333333")
        self.entry.pack(fill="x", pady=(10, 0))
        # self.entry.bind("<Return>", self.on_enter) # Bind enter key

        # --- ANIMATION LOOPS ---
        self.face_state = "idle"
        self.update_face_loop()
        self.update_stats_loop()

    def load_assets(self):
        # Helper to load image or create placeholder
        def load_img(path, size):
            if os.path.exists(path):
                return ctk.CTkImage(Image.open(path), size=size)
            else:
                # Create colored placeholder
                img = Image.new('RGB', size, color=(20, 20, 20))
                return ctk.CTkImage(img, size=size)

        self.assets["idle"] = load_img("assets/face_idle.jpg", (180, 180))
        self.assets["talk"] = load_img("assets/face_talk.jpg", (180, 180))
        self.assets["think"] = load_img("assets/face_shock.jpg", (180, 180))
        self.assets["happy"] = load_img("assets/face_happy.jpg", (180, 180))

    def update_content(self, text):
        # This method is called from a background thread, 
        # so we should schedule it on the main thread if possible, 
        # but tkinter is lenient with text widget updates sometimes.
        # Safer way:
        def _update():
            self.console.configure(state="normal")
            self.console.insert("end", f"\n> {text}\n")
            self.console.see("end")
            self.console.configure(state="disabled")
        
        self.after(10, _update)

    def set_state(self, state, message=None):
        self.face_state = state
        if message:
            self.update_content(f"[{state.upper()}]: {message}")
        
        # Update Status Label color
        color = "#00FF00"
        if state == "thinking": color = "#FFA500"
        if state == "talking": color = "#00FFFF"
        if state == "error": color = "#FF0000"
        
        self.status_label.configure(text=state.upper(), text_color=color)

    def update_face_loop(self):
        # Simple animation logic
        img = self.assets.get("idle")
        
        if self.face_state == "thinking":
            img = self.assets.get("think")
        elif self.face_state == "talking":
            # Toggle for talking effect
            if int(time.time() * 10) % 2 == 0:
                img = self.assets.get("talk")
            else:
                img = self.assets.get("idle")
        elif self.face_state == "happy":
            img = self.assets.get("happy")
            
        self.face_label.configure(image=img)
        self.after(100, self.update_face_loop)

    def update_stats_loop(self):
        # Simulate stats or read real ones
        cpu = random.randint(5, 30)
        mem = random.randint(40, 60)
        
        # If talking/thinking, spike CPU
        if self.face_state in ["thinking", "talking"]:
            cpu += random.randint(20, 40)
            
        self.cpu_label.configure(text=f"CPU: {cpu}%")
        self.mem_label.configure(text=f"RAM: {mem}%")
        
        self.after(1000, self.update_stats_loop)
