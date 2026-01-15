import tkinter as tk
from tkinter import ttk
import webbrowser

def open_wellness_hub():
    """Open Wellness Hub window with tips, exercises, and links."""

    hub = tk.Toplevel()
    hub.title("Wellness Hub")
    hub.geometry("600x600")
    hub.config(bg="#eaf6f6")

    # Title
    title = tk.Label(hub, text="🌱 Wellness Hub", font=("Arial", 20, "bold"),
                     bg="#eaf6f6", fg="#2c3e50")
    title.pack(pady=15)

    # Frame with Scrollbar
    container = tk.Frame(hub, bg="#eaf6f6")
    canvas = tk.Canvas(container, bg="#eaf6f6", highlightthickness=0)
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="#eaf6f6")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    container.pack(fill="both", expand=True, padx=10, pady=10)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # ================== RELAXATION EXERCISES ==================
    lbl_exercises = tk.Label(scrollable_frame, text="🧘 Relaxation Exercises",
                             font=("Arial", 16, "bold"), bg="#eaf6f6", fg="#34495e")
    lbl_exercises.pack(anchor="w", pady=8)

    exercises = [
        "1. Deep Breathing – Inhale 4s, hold 4s, exhale 6s (repeat 5 times).",
        "2. Progressive Muscle Relaxation – Tense and relax each muscle group.",
        "3. 5-Minute Meditation – Focus on breath or repeat a calming word.",
        "4. Grounding Exercise – Name 5 things you see, 4 you feel, 3 you hear, 2 you smell, 1 you taste."
    ]
    for ex in exercises:
        tk.Label(scrollable_frame, text=ex, font=("Arial", 11), bg="#eaf6f6",
                 anchor="w", wraplength=550).pack(anchor="w", padx=15)

    # ================== STRESS RELIEF TIPS ==================
    lbl_tips = tk.Label(scrollable_frame, text="📌 Stress Relief Tips",
                        font=("Arial", 16, "bold"), bg="#eaf6f6", fg="#34495e")
    lbl_tips.pack(anchor="w", pady=8)

    tips = [
        "✔️ Take short breaks during study/work.",
        "✔️ Stay hydrated and eat balanced meals.",
        "✔️ Exercise at least 15 minutes daily.",
        "✔️ Talk to a friend, family, or counselor.",
        "✔️ Limit screen time before bed."
    ]
    for tip in tips:
        tk.Label(scrollable_frame, text=tip, font=("Arial", 11), bg="#eaf6f6",
                 anchor="w", wraplength=550).pack(anchor="w", padx=15)

    # ================== MOTIVATIONAL VIDEOS ==================
    lbl_videos = tk.Label(scrollable_frame, text="🎥 Motivational Videos",
                          font=("Arial", 16, "bold"), bg="#eaf6f6", fg="#34495e")
    lbl_videos.pack(anchor="w", pady=8)

    motivational_links = {
        "Best Motivational Speech": "https://www.youtube.com/watch?v=mgmVOuLgFB0",
        "Never Give Up": "https://www.youtube.com/watch?v=wnHW6o8WMas",
        "Believe in Yourself": "https://www.youtube.com/watch?v=UNQhuFL6CWg",
        "You VS You": "https://youtu.be/QkCa--fyGjA?si=g3n2Ruo85fOKGuhr",
        "Discipline Equals Freedom": "https://www.youtube.com/watch?v=U3C-BPKpF8Q",
        "Push Yourself Beyond Limits": "https://www.youtube.com/watch?v=mgvXjZk6V7Q",
    }

    def open_link(url):
        webbrowser.open(url)

    for text, url in motivational_links.items():
        link = tk.Label(scrollable_frame, text=text, font=("Arial", 11, "underline"),
                        fg="blue", bg="#eaf6f6", cursor="hand2")
        link.pack(anchor="w", padx=15)
        link.bind("<Button-1>", lambda e, url=url: open_link(url))

    # ================== EXERCISE & YOGA ==================
    lbl_exercise_yoga = tk.Label(scrollable_frame, text="🧘 Exercise & Yoga",
                                 font=("Arial", 16, "bold"), bg="#eaf6f6", fg="#34495e")
    lbl_exercise_yoga.pack(anchor="w", pady=8)

    exercise_links = {
        "10 min Morning Yoga": "https://www.youtube.com/watch?v=v7AYKMP6rOE",
        "Stretching for Stress Relief": "https://www.youtube.com/watch?v=5opq9pE7Fjc",
        "Beginner’s Yoga": "https://www.youtube.com/watch?v=oBu-pQG6sTY",
        "Full Body Stretch (15 min)": "https://www.youtube.com/watch?v=Q6ucKWIifs4",
        "Yoga for Anxiety & Stress": "https://www.youtube.com/watch?v=ihwcw_ofuME",
    }

    for text, url in exercise_links.items():
        link = tk.Label(scrollable_frame, text=text, font=("Arial", 11, "underline"),
                        fg="blue", bg="#eaf6f6", cursor="hand2")
        link.pack(anchor="w", padx=15)
        link.bind("<Button-1>", lambda e, url=url: open_link(url))

    # ================== PEACEFUL AUDIOS ==================
    lbl_audios = tk.Label(scrollable_frame, text="🎶 Peaceful Audios",
                          font=("Arial", 16, "bold"), bg="#eaf6f6", fg="#34495e")
    lbl_audios.pack(anchor="w", pady=8)

    audio_links = {
        "Peaceful Sleep Music": "https://www.youtube.com/watch?v=2OEL4P1Rz04",
        "Relaxing Nature Sounds": "https://www.youtube.com/watch?v=1ZYbU82GVz4",
        "Calming Piano Music": "https://www.youtube.com/watch?v=1YVb1m_3pUU",
        "Ocean Waves Relaxation": "https://www.youtube.com/watch?v=HMnrl0tmd3k",
        "Deep Sleep Healing Music": "https://www.youtube.com/watch?v=1KaOrSuWZeM",
    }

    for text, url in audio_links.items():
        link = tk.Label(scrollable_frame, text=text, font=("Arial", 11, "underline"),
                        fg="blue", bg="#eaf6f6", cursor="hand2")
        link.pack(anchor="w", padx=15)
        link.bind("<Button-1>", lambda e, url=url: open_link(url))

    # Exit Button
    exit_btn = tk.Button(scrollable_frame, text="Close Wellness Hub",
                         font=("Arial", 12, "bold"), bg="#e74c3c", fg="white",
                         command=hub.destroy)
    exit_btn.pack(pady=20)


# ====== TEST RUN (only for standalone testing) ======
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # Hide main window
    open_wellness_hub()
    root.mainloop()
