import pystray
from PIL import Image, ImageDraw
import threading
import time
import os
import sys
from datetime import datetime, timedelta
import tkinter as tk

# --- Configuration ---
BG_COLOR = "#1e1e1e"
FG_COLOR = "#ffffff"
ACCENT_COLOR = "#3d3d3d"
BTN_COLOR = "#4a90e2"

# --- Global Variables ---
stop_flag = False
target_time_str = ""

class DarkTimeInput:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Schedule")
        self.root.geometry("300x180")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)
        self.result = None

        # Center on screen
        self.root.eval('tk::PlaceWindow . center')

        # Label
        tk.Label(self.root, text="Enter Shutdown Time", font=("Segoe UI", 12, "bold"), 
                 bg=BG_COLOR, fg=FG_COLOR).pack(pady=15)
        
        # Sub-label
        tk.Label(self.root, text="(24h Format - HH:MM)", font=("Segoe UI", 9), 
                 bg=BG_COLOR, fg="#aaaaaa").pack()

        # Input
        self.entry = tk.Entry(self.root, font=("Segoe UI", 14), justify='center',
                              bg=ACCENT_COLOR, fg=FG_COLOR, insertbackground=FG_COLOR, border=0)
        self.entry.pack(pady=10, ipady=5)
        self.entry.focus_set()

        # Button
        self.btn = tk.Button(self.root, text="Set Schedule", command=self.on_submit,
                             bg=BTN_COLOR, fg=FG_COLOR, activebackground="#357abd", 
                             activeforeground=FG_COLOR, relief="flat", font=("Segoe UI", 10, "bold"))
        self.btn.pack(pady=10, ipadx=20)

        # Bind Enter key
        self.root.bind('<Return>', lambda e: self.on_submit())

        self.root.mainloop()

    def on_submit(self):
        val = self.entry.get()
        try:
            datetime.strptime(val, "%H:%M") # Validate format
            self.result = val
            self.root.destroy()
        except ValueError:
            self.entry.config(highlightbackground="red", highlightthickness=1)

def shutdown_logic(icon):
    global stop_flag, target_time_str
    warned = False
    
    while not stop_flag:
        now_dt = datetime.now()
        now_str = now_dt.strftime("%H:%M")
        
        target_dt = datetime.strptime(target_time_str, "%H:%M").replace(
            year=now_dt.year, month=now_dt.month, day=now_dt.day
        )
        warning_time = (target_dt - timedelta(minutes=5)).strftime("%H:%M")

        if now_str == warning_time and not warned:
            icon.notify("System will shut down in 5 minutes!", title="Shutdown Warning")
            warned = True 

        if now_str == target_time_str:
            icon.notify("Shutting down now...", title="System Alert")
            time.sleep(3)
            if sys.platform == "win32":
                os.system("shutdown /s /t 1")
            else:
                os.system("sudo shutdown -h now")
            break
            
        time.sleep(10)

def cancel_task(icon, item):
    global stop_flag
    stop_flag = True
    icon.stop()
    sys.exit()

def create_image():
    # Power Button Icon (Red)
    image = Image.new('RGB', (64, 64), "black")
    dc = ImageDraw.Draw(image)
    dc.ellipse((5, 5, 59, 59), outline="red", width=5)
    dc.rectangle((30, 5, 34, 32), fill="red")
    return image

def run_tray(scheduled_time):
    global target_time_str
    target_time_str = scheduled_time
    
    menu = (
        pystray.MenuItem(f'Target: {scheduled_time}', lambda: None, enabled=False),
        pystray.MenuItem('Cancel Shutdown', cancel_task),
    )
    
    icon = pystray.Icon("shutdown_manager", create_image(), "Shutdown Scheduler", menu)
    
    monitor_thread = threading.Thread(target=shutdown_logic, args=(icon,), daemon=True)
    monitor_thread.start()
    
    icon.run()

if __name__ == "__main__":
    app = DarkTimeInput()
    if app.result:
        run_tray(app.result)