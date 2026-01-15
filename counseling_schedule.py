import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import smtplib, ssl
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders


# ========== Email Config ==========
SENDER_EMAIL = "veddangat123@gmail.com"
APP_PASSWORD = "neal ybdr zhdt ivmo"  # Gmail App password
COUNSELOR_EMAIL = "vijayadangat2582@gmail.com"


# ========== PDF Generator ==========
def generate_pdf(data, filename="appointment.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 16)
    c.drawString(200, 800, "Counseling Appointment Form")

    c.setFont("Helvetica", 12)
    y = 760
    for key, value in data.items():
        c.drawString(50, y, f"{key}: {value}")
        y -= 30

    c.save()


# ========== Email Sender ==========
def send_email_with_pdf(filename, student_name):
    try:
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = COUNSELOR_EMAIL
        msg["Subject"] = f"New Counseling Appointment - {student_name}"

        body = "Dear Counselor,\n\nA new counseling session has been scheduled. Please find the details in the attached PDF.\n\nRegards,\nWellness Hub"
        msg.attach(MIMEText(body, "plain"))

        # Attach PDF
        with open(filename, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header("Content-Disposition", f"attachment; filename= {filename}")
            msg.attach(part)

        context = ssl.create_default_context()
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.sendmail(SENDER_EMAIL, COUNSELOR_EMAIL, msg.as_string())

        return True
    except Exception as e:
        print("❌ Email Error:", e)
        return False


# ========== Schedule Form ==========
def open_schedule_form():
    form = tk.Toplevel()
    form.title("Schedule Counseling Session")
    form.geometry("500x500")
    form.config(bg="#d6eaf8")

    title = tk.Label(form, text="📅 Book a Counseling Session",
                     font=("Arial", 18, "bold"), bg="#d6eaf8", fg="#2c3e50")
    title.pack(pady=15)

    frame = tk.Frame(form, bg="#d6eaf8")
    frame.pack(pady=10, padx=20, fill="x")

    labels = ["Full Name:", "Student ID:", "Phone Number:", "Email:"]
    entries = {}

    for i, label_text in enumerate(labels):
        lbl = tk.Label(frame, text=label_text, font=("Arial", 12, "bold"),
                       bg="#d6eaf8", anchor="w")
        lbl.grid(row=i, column=0, sticky="w", pady=8)

        ent = ttk.Entry(frame, width=40, font=("Arial", 11))
        ent.grid(row=i, column=1, pady=8, padx=5)
        entries[label_text] = ent

    lbl_date = tk.Label(frame, text="Preferred Date:", font=("Arial", 12, "bold"),
                        bg="#d6eaf8", anchor="w")
    lbl_date.grid(row=len(labels), column=0, sticky="w", pady=8)
    date_entry = DateEntry(frame, width=20, background="darkblue", foreground="white",
                           borderwidth=2, date_pattern="yyyy-mm-dd",
                           mindate=datetime.date.today())
    date_entry.grid(row=len(labels), column=1, pady=8, sticky="w")

    lbl_reason = tk.Label(frame, text="Reason for Appointment:",
                          font=("Arial", 12, "bold"), bg="#d6eaf8", anchor="w")
    lbl_reason.grid(row=len(labels)+1, column=0, sticky="nw", pady=8)

    txt_reason = tk.Text(frame, width=35, height=5, font=("Arial", 11))
    txt_reason.grid(row=len(labels)+1, column=1, pady=8, padx=5)

    def submit_form():
        name = entries["Full Name:"].get().strip()
        student_id = entries["Student ID:"].get().strip()
        phone = entries["Phone Number:"].get().strip()
        email = entries["Email:"].get().strip()
        date = date_entry.get()
        reason = txt_reason.get("1.0", tk.END).strip()

        if not name or not student_id or not phone or not email or not reason:
            messagebox.showwarning("Validation Error", "⚠️ Please fill in all fields.")
            return

        # Data dictionary
        data = {
            "Name": name,
            "Student ID": student_id,
            "Phone": phone,
            "Email": email,
            "Date": date,
            "Reason": reason
        }

        # Generate PDF
        pdf_filename = f"{student_id}_appointment.pdf"
        generate_pdf(data, pdf_filename)

        # Send Email
        if send_email_with_pdf(pdf_filename, name):
            messagebox.showinfo("Success", f"✅ Appointment booked!\nDetails sent to counselor.")
            form.destroy()
        else:
            messagebox.showerror("Error", "❌ Failed to send appointment email.")

    submit_btn = tk.Button(form, text="Submit Appointment", font=("Arial", 12, "bold"),
                           bg="#27ae60", fg="white", width=25, command=submit_form)
    submit_btn.pack(pady=15)

    form.mainloop()


# ---------- Example usage ----------
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    open_schedule_form()
