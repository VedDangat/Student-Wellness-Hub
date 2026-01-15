# relaxation.py
import tkinter as tk
import time
import threading
import random

# -------- Relaxation / Mindfulness --------
calming_quotes = [
    "🌿 Breathe in peace, breathe out stress.",
    "✨ You are exactly where you need to be.",
    "🧘 Peace begins with a deep breath.",
    "🌸 Let go of what you can’t control.",
    "💫 Inhale calm, exhale tension.",
    "☀️ Every breath is a chance to begin again."
]


def open_relaxation_window():
    relax_window = tk.Toplevel()
    relax_window.title("Mindfulness & Relaxation")
    relax_window.geometry("420x380")
    relax_window.config(bg="black")

    # Main breathing instruction
    instruction_label = tk.Label(
        relax_window,
        text="Get ready to relax...",
        font=("Arial", 18, "bold"),
        bg="black", fg="lightgreen"
    )
    instruction_label.pack(pady=30)

    # Quote label
    quote_label = tk.Label(
        relax_window,
        text="",
        font=("Arial", 12, "italic"),
        bg="black", fg="yellow", wraplength=380, justify="center"
    )
    quote_label.pack(pady=20)

    # Circle animation
    canvas = tk.Canvas(relax_window, width=200, height=200, bg="black", highlightthickness=0)
    canvas.pack(pady=10)
    circle = canvas.create_oval(50, 50, 150, 150, outline="lightgreen", width=3)

    running = True

    def breathing_cycle():
        nonlocal running
        steps = [
            ("Inhale deeply...", 4, 1.05),   # text, seconds, growth factor
            ("Hold your breath...", 3, 1.0),
            ("Exhale slowly...", 6, 0.95),
        ]

        while running:
            for step, duration, factor in steps:
                if not running:
                    break
                instruction_label.config(text=step)

                for _ in range(duration):
                    if not running:
                        break
                    # Animate circle
                    canvas.scale(circle, 100, 100, factor, factor)
                    canvas.update()

                    time.sleep(1)

            # Show random calming quote
            if running:
                quote_label.config(text=random.choice(calming_quotes))
                relax_window.update()
                time.sleep(2)

    def stop_relaxation():
        nonlocal running
        running = False
        relax_window.destroy()

    stop_button = tk.Button(
        relax_window, text="End Session",
        font=("Arial", 12, "bold"), bg="grey", fg="white",
        command=stop_relaxation
    )
    stop_button.pack(pady=15)

    # Run breathing cycle in a background thread
    threading.Thread(target=breathing_cycle, daemon=True).start()


# ------------------- Run directly ------------------- #
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # Hide root (use only Toplevel window)
    open_relaxation_window()
    root.mainloop()
