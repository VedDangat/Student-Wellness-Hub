import tkinter as tk
from tkinter import messagebox
import threading
import subprocess
import json

from ExpressionInit import start_camera, stop_camera
from sos_simple import send_sos
from counseling_schedule import open_schedule_form
from relaxation import open_relaxation_window
from wellness_hub import open_wellness_hub

# ================== MAIN UI ================== #
root = tk.Tk()
root.title("Wellness Hub")
root.geometry("820x540")
root.config(bg="#ecf0f1")

# --------- Styling ---------
MAIN_BG = "#ecf0f1"
CARD_BG = "#ffffff"
TITLE_COLOR = "#2c3e50"
STATUS_COLOR = "#7f8c8d"
BUTTON_FONT = ("Arial", 12, "bold")

# Hover effect for buttons
def on_enter(e):
    e.widget['background'] = "#34495e"
    e.widget['fg'] = "white"

def on_leave(e, color, fg="white"):
    e.widget['background'] = color
    e.widget['fg'] = fg

# -------- Title Banner --------
title_frame = tk.Frame(root, bg="#2c3e50", height=70)
title_frame.pack(fill="x")

title_label = tk.Label(
    title_frame,
    text="✨ Wellness Hub ✨",
    font=("Arial", 26, "bold"),
    bg="#2c3e50", fg="white"
)
title_label.pack(pady=15)

# -------- Reward Points Display --------
points_frame = tk.Frame(root, bg=MAIN_BG)
points_frame.pack(pady=5)

points_label = tk.Label(points_frame, text=f"🏅 Points Earned: 0",
                        font=("Arial", 14, "bold"), bg=MAIN_BG, fg="#27ae60")
points_label.pack()

def refresh_points():
    """Fetch points from points.json file and refresh UI"""
    try:
        with open("points.json", "r") as f:
            data = json.load(f)
            points = data.get("points", 0)
        points_label.config(text=f"🏅 Points Earned: {points}")
    except:
        points_label.config(text="🏅 Points Earned: 0")
    
    root.after(3000, refresh_points)  # auto-refresh every 3 sec

refresh_points()

# -------- Main Frame --------
frame = tk.Frame(root, bg=MAIN_BG)
frame.pack(pady=10)

# -------- Status Label --------
status_label = tk.Label(root, text="Status: Ready", font=("Arial", 12),
                        bg=MAIN_BG, fg=STATUS_COLOR)
status_label.pack(pady=5)

# -------- Camera Buttons --------
def start_camera_thread():
    status_label.config(text="Status: Camera started. Detecting emotions...")
    threading.Thread(target=start_camera, daemon=True).start()

def stop_camera_ui():
    stop_camera()
    status_label.config(text="Status: Camera stopped.")

btn_camera = tk.Button(frame, text="📷 Start Camera", font=BUTTON_FONT,
                       bg="#3498db", fg="white", width=22, command=start_camera_thread, relief="flat")
btn_camera.grid(row=0, column=0, padx=20, pady=10)
btn_camera.bind("<Enter>", on_enter)
btn_camera.bind("<Leave>", lambda e: on_leave(e, "#3498db"))

btn_exit_camera = tk.Button(frame, text="❌ Exit Camera", font=BUTTON_FONT,
                            bg="#e74c3c", fg="white", width=22, command=stop_camera_ui, relief="flat")
btn_exit_camera.grid(row=0, column=1, padx=20, pady=10)
btn_exit_camera.bind("<Enter>", on_enter)
btn_exit_camera.bind("<Leave>", lambda e: on_leave(e, "#e74c3c"))

# -------- SOS Buttons --------
def manual_sos():
    status_label.config(text="Status: Sending SOS request...")
    result = send_sos(emotion="Manual Request", manual=True)
    if result == "sent":
        messagebox.showinfo("SOS Sent", "🚨 Manual SOS request sent successfully!")
        status_label.config(text="Status: SOS email sent.")
    elif result == "cooldown":
        messagebox.showwarning("SOS Cooldown", "⏳ SOS request suppressed (cooldown active).")
        status_label.config(text="Status: SOS suppressed (cooldown active).")
    else:
        messagebox.showerror("SOS Failed", "❌ Failed to send SOS email.")
        status_label.config(text="Status: SOS failed.")

btn_sos = tk.Button(frame, text="🆘 SOS Help", font=BUTTON_FONT,
                    bg="#f39c12", fg="white", width=22, command=manual_sos, relief="flat")
btn_sos.grid(row=1, column=0, padx=20, pady=10)
btn_sos.bind("<Enter>", on_enter)
btn_sos.bind("<Leave>", lambda e: on_leave(e, "#f39c12"))

btn_exit_sos = tk.Button(frame, text="❌ Exit SOS", font=BUTTON_FONT,
                         bg="#e74c3c", fg="white", width=22,
                         command=lambda: messagebox.showinfo("Exit SOS", "SOS popup closed successfully."), relief="flat")
btn_exit_sos.grid(row=1, column=1, padx=20, pady=10)
btn_exit_sos.bind("<Enter>", on_enter)
btn_exit_sos.bind("<Leave>", lambda e: on_leave(e, "#e74c3c"))

# -------- Relaxation Buttons --------
def launch_relaxation():
    open_relaxation_window()

def close_relaxation():
    messagebox.showinfo("Exit Relaxation", "Relaxation module closed.")

btn_relaxation = tk.Button(frame, text="🌿 Relaxation Module", font=BUTTON_FONT,
                           bg="#2ecc71", fg="white", width=22,
                           command=launch_relaxation, relief="flat")
btn_relaxation.grid(row=2, column=0, padx=20, pady=10)
btn_relaxation.bind("<Enter>", on_enter)
btn_relaxation.bind("<Leave>", lambda e: on_leave(e, "#2ecc71"))

btn_exit_relaxation = tk.Button(frame, text="❌ Exit Relaxation", font=BUTTON_FONT,
                                bg="#e74c3c", fg="white", width=22,
                                command=close_relaxation, relief="flat")
btn_exit_relaxation.grid(row=2, column=1, padx=20, pady=10)
btn_exit_relaxation.bind("<Enter>", on_enter)
btn_exit_relaxation.bind("<Leave>", lambda e: on_leave(e, "#e74c3c"))

# -------- Schedule Buttons --------
btn_schedule = tk.Button(frame, text="📅 Schedule Session", font=BUTTON_FONT,
                         bg="#9b59b6", fg="white", width=22,
                         command=open_schedule_form, relief="flat")
btn_schedule.grid(row=3, column=0, padx=20, pady=10)
btn_schedule.bind("<Enter>", on_enter)
btn_schedule.bind("<Leave>", lambda e: on_leave(e, "#9b59b6"))

btn_exit_schedule = tk.Button(frame, text="❌ Exit Schedule", font=BUTTON_FONT,
                              bg="#e74c3c", fg="white", width=22,
                              command=lambda: messagebox.showinfo("Exit Schedule", "Schedule popup closed successfully."), relief="flat")
btn_exit_schedule.grid(row=3, column=1, padx=20, pady=10)
btn_exit_schedule.bind("<Enter>", on_enter)
btn_exit_schedule.bind("<Leave>", lambda e: on_leave(e, "#e74c3c"))

# -------- Wellness Buttons --------
btn_wellness = tk.Button(frame, text="💖 Wellness Hub", font=BUTTON_FONT,
                         bg="#1abc9c", fg="white", width=22,
                         command=open_wellness_hub, relief="flat")
btn_wellness.grid(row=4, column=0, padx=20, pady=10)
btn_wellness.bind("<Enter>", on_enter)
btn_wellness.bind("<Leave>", lambda e: on_leave(e, "#1abc9c"))

btn_exit_wellness = tk.Button(frame, text="❌ Exit Wellness Hub", font=BUTTON_FONT,
                              bg="#e74c3c", fg="white", width=22,
                              command=lambda: messagebox.showinfo("Exit Wellness", "Wellness Hub window closed."), relief="flat")
btn_exit_wellness.grid(row=4, column=1, padx=20, pady=10)
btn_exit_wellness.bind("<Enter>", on_enter)
btn_exit_wellness.bind("<Leave>", lambda e: on_leave(e, "#e74c3c"))

# -------- Reward Buttons --------
def open_rewards():
    subprocess.Popen(["python", "wellness_rewards.py"])  # Launch the reward module

btn_reward = tk.Button(frame, text="🎯 Task & Reward", font=BUTTON_FONT,
                       bg="#16a085", fg="white", width=22,
                       command=open_rewards, relief="flat")
btn_reward.grid(row=5, column=0, padx=20, pady=10)
btn_reward.bind("<Enter>", on_enter)
btn_reward.bind("<Leave>", lambda e: on_leave(e, "#16a085"))

btn_exit_reward = tk.Button(frame, text="❌ Exit Rewards", font=BUTTON_FONT,
                            bg="#e74c3c", fg="white", width=22,
                            command=lambda: messagebox.showinfo("Exit Rewards", "Task & Reward window closed."), relief="flat")
btn_exit_reward.grid(row=5, column=1, padx=20, pady=10)
btn_exit_reward.bind("<Enter>", on_enter)
btn_exit_reward.bind("<Leave>", lambda e: on_leave(e, "#e74c3c"))

root.mainloop()
