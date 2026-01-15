import smtplib, ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import requests
import time
from datetime import datetime

# Gmail config
SENDER_EMAIL = "veddangat123@gmail.com"
APP_PASSWORD = "neal ybdr zhdt ivmo"   # Use Gmail App Password
RECEIVER_EMAILS = ["vijayadangat2582@gmail.com"]  # ✅ can add multiple contacts

# Cooldown (to prevent spam)
last_sos_time = 0
sos_cooldown = 300  # 5 minutes


def get_ip_location():
    """Get location using IP address."""
    try:
        response = requests.get("https://ipinfo.io/json", timeout=5)
        data = response.json()
        city = data.get("city", "Unknown")
        region = data.get("region", "Unknown")
        country = data.get("country", "Unknown")
        loc = data.get("loc", "0,0").split(",")
        lat, lon = loc[0], loc[1]
        maps_link = f"https://www.google.com/maps?q={lat},{lon}"
        return city, region, country, lat, lon, maps_link
    except Exception as e:
        print(f"⚠️ Location fetch failed: {e}")
        return "Unknown", "Unknown", "Unknown", "0", "0", "https://www.google.com/maps"


def log_sos(emotion, trigger_type, city, region, country, lat, lon, maps_link):
    """Log SOS details into a file for record keeping."""
    with open("sos_log.txt", "a") as f:
        f.write(f"""
[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}]
Trigger Type: {trigger_type}
Mood: {emotion}
Location: {city}, {region}, {country}
Coordinates: {lat}, {lon}
Google Maps: {maps_link}
----------------------------
""")


def send_sos(emotion="Distress", manual=True):
    """Send SOS email with cooldown & logging."""
    global last_sos_time

    # Cooldown check
    now = time.time()
    if now - last_sos_time < sos_cooldown:
        print("⏳ SOS suppressed (cooldown active).")
        return

    city, region, country, lat, lon, maps_link = get_ip_location()
    trigger_type = "Manual" if manual else "Automatic"

    subject = "🚨 URGENT: SOS Wellbeing Request"
    body = f"""
SOS Alert!

Trigger Type: {trigger_type}
Mood: {emotion}

Approximate Location:
City: {city}, Region: {region}, Country: {country}
Latitude: {lat}, Longitude: {lon}
Google Maps: {maps_link}

⚠️ Please reach out immediately.
"""

    try:
        # Prepare email
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = ", ".join(RECEIVER_EMAILS)
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        # Send via Gmail
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.sendmail(SENDER_EMAIL, RECEIVER_EMAILS, msg.as_string())

        print(f"✅ SOS email sent! (Mood: {emotion}, Trigger: {trigger_type})")

        # ✅ Update cooldown
        last_sos_time = now

        # ✅ Log event
        log_sos(emotion, trigger_type, city, region, country, lat, lon, maps_link)

    except Exception as e:
        print(f"❌ Failed to send SOS email: {e}")


# Example Usage
if __name__ == "__main__":
    send_sos(emotion="Sad", manual=False)
