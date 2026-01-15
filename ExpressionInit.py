import cv2
import numpy as np
import time
from tensorflow.keras.models import load_model
import tkinter as tk
from tkinter import messagebox
from collections import deque
from sos_simple import send_sos   # ✅ Import SOS function

# Load trained model
model = load_model('expressionmodel_5.h5')

# Emotion dictionary
emotion_dict = {
    0: "Angry", 1: "Disgusted", 2: "Fearful",
    3: "Happy", 4: "Neutral", 5: "Sad", 6: "Surprised"
}

# Motivational messages
mood_messages = {
    "Happy": "You look wonderful today! Keep smiling.",
    "Sad": "It’s okay to feel sad. Brighter days are coming.",
    "Angry": "Take a deep breath and stay calm.",
    "Neutral": "You’re doing just fine right now.",
    "Surprised": "Enjoy the unexpected moments!",
    "Fearful": "You are stronger than you think.",
    "Disgusted": "Not everything deserves your energy."
}

# Emotions that should trigger SOS
SOS_EMOTIONS = ["Sad", "Fearful", "Angry"]

cap = None
running = False
emotion_buffer = deque(maxlen=10)  # Rolling window of last predictions
last_confirmed_emotion = None
last_sos_time = 0
sos_cooldown = 300  # 5 minutes


def start_camera():
    """Start webcam expression detection with auto-SOS"""
    global cap, running, last_confirmed_emotion, last_sos_time

    if running:
        return  # Prevent multiple instances

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    running = True

    facecasc = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

    while running:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = facecasc.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y - 50), (x + w, y + h + 10), (255, 0, 0), 2)
            roi_gray = gray[y:y + h, x:x + w]

            # Preprocess image
            roi_gray = cv2.equalizeHist(roi_gray)  # ✅ normalize lighting
            cropped_img = np.expand_dims(
                np.expand_dims(cv2.resize(roi_gray, (48, 48)), -1), 0
            )

            # Model prediction
            prediction = model.predict(cropped_img, verbose=0)
            maxindex = int(np.argmax(prediction))
            confidence = float(np.max(prediction))
            emotion = emotion_dict[maxindex]

            # Only accept if confidence is high enough
            if confidence > 0.7:
                emotion_buffer.append(emotion)
                # Get the most common emotion in buffer
                stable_emotion = max(set(emotion_buffer), key=emotion_buffer.count)

                # Show label on frame
                cv2.putText(frame, f"{stable_emotion} ({confidence:.2f})",
                            (x + 20, y - 60), cv2.FONT_HERSHEY_SIMPLEX,
                            1, (255, 255, 255), 2, cv2.LINE_AA)

                # If stable emotion changes
                if stable_emotion != last_confirmed_emotion:
                    message = mood_messages.get(stable_emotion, "Stay strong!")
                    root = tk.Tk()
                    root.withdraw()
                    messagebox.showinfo("Mood Detected", f"{stable_emotion}: {message}")
                    root.destroy()

                    # Auto-SOS for Sad, Fearful, Angry
                    if stable_emotion in SOS_EMOTIONS:
                        now = time.time()
                        if now - last_sos_time > sos_cooldown:  # ✅ Rate limiting
                            send_sos(emotion=stable_emotion, manual=False)
                            last_sos_time = now

                    last_confirmed_emotion = stable_emotion

        # Show live feed
        cv2.imshow('Expression Detection',
                   cv2.resize(frame, (960, 720), interpolation=cv2.INTER_CUBIC))

        # Quit manually
        if cv2.waitKey(1) & 0xFF == ord('q'):
            stop_camera()

    stop_camera()


def stop_camera():
    """Stop webcam expression detection"""
    global cap, running
    running = False
    if cap is not None:
        cap.release()
        cap = None
    cv2.destroyAllWindows()


# Run directly
if __name__ == "__main__":
    start_camera()
