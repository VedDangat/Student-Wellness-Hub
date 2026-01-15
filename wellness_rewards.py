import tkinter as tk
from tkinter import messagebox
import json

# ----------------- JSON Points Management -----------------
reward_points = 0

def save_points():
    """Save current reward points to points.json"""
    global reward_points
    with open("points.json", "w") as f:
        json.dump({"points": reward_points}, f)

def add_points(points):
    """Add points and save"""
    global reward_points
    reward_points += points
    save_points()
    messagebox.showinfo("Reward Earned", f"🎉 You earned {points} points!\nTotal: {reward_points}")

# ----------------- Timer Logic -----------------
timer_running = False
timer_seconds_left = 0

def start_activity(duration_seconds, points_for_task):
    global timer_running, timer_seconds_left
    if timer_running:
        messagebox.showwarning("Activity Running", "⏳ An activity is already running!")
        return

    timer_running = True
    timer_seconds_left = duration_seconds
    update_timer(points_for_task)

def update_timer(points_for_task):
    global timer_seconds_left, timer_running
    if timer_running and timer_seconds_left > 0:
        mins, secs = divmod(timer_seconds_left, 60)
        timer_label.config(text=f"Time Left: {mins:02d}:{secs:02d}")
        timer_seconds_left -= 1
        timer_label.after(1000, lambda: update_timer(points_for_task))
    elif timer_running and timer_seconds_left == 0:
        add_points(points_for_task)
        messagebox.showinfo("Activity Complete", "✅ You completed the activity!")
        timer_label.config(text="Time Left: 00:00")
        timer_running = False

def stop_activity():
    global timer_running
    if timer_running:
        timer_running = False
        timer_label.config(text="Activity Stopped")
        messagebox.showinfo("Activity Stopped", "⏹ Activity stopped. No points awarded.")
    else:
        messagebox.showinfo("No Activity", "❌ No activity is running.")

def done_activity(points_for_task):
    global timer_running
    if timer_running:
        timer_running = False
        add_points(points_for_task)
        timer_label.config(text="Activity Completed Manually")
    else:
        messagebox.showinfo("No Activity", "❌ No activity is running.")

# ----------------- UI -----------------
root = tk.Tk()
root.title("🎯 Task & Rewards")
root.geometry("450x400")
root.config(bg="#f0f8ff")

# Title
title_label = tk.Label(root, text="🎯 Task & Rewards", font=("Arial", 20, "bold"), bg="#f0f8ff", fg="#2c3e50")
title_label.pack(pady=10)

# Timer display
timer_label = tk.Label(root, text="Time Left: 00:00", font=("Arial", 16), bg="#f0f8ff", fg="#e74c3c")
timer_label.pack(pady=10)

# Tasks (all default 2 minutes = 120 sec)
tasks = [
    {"name": "Deep Breathing", "duration": 120, "points": 10},
    {"name": "Meditation", "duration": 120, "points": 15},
    {"name": "Yoga", "duration": 120, "points": 20},
    {"name": "Jogging", "duration": 120, "points": 25},
    {"name": "Walking", "duration": 120, "points": 10},
]

# Buttons for tasks
for task in tasks:
    frame = tk.Frame(root, bg="#f0f8ff")
    frame.pack(pady=5, fill="x", padx=20)

    task_label = tk.Label(frame, text=task["name"], font=("Arial", 12), bg="#f0f8ff", anchor="w")
    task_label.pack(side="left")

    start_btn = tk.Button(frame, text="Start", bg="#3498db", fg="white", width=8,
                          command=lambda t=task: start_activity(t["duration"], t["points"]))
    start_btn.pack(side="left", padx=5)

    stop_btn = tk.Button(frame, text="Stop", bg="#e74c3c", fg="white", width=8,
                         command=stop_activity)
    stop_btn.pack(side="left", padx=5)

    done_btn = tk.Button(frame, text="Done", bg="#2ecc71", fg="white", width=8,
                         command=lambda t=task: done_activity(t["points"]))
    done_btn.pack(side="left", padx=5)

# Exit Button
exit_btn = tk.Button(root, text="Close Task & Rewards", font=("Arial", 12, "bold"),
                     bg="#e74c3c", fg="white", command=root.destroy)
exit_btn.pack(pady=20)

root.mainloop()
