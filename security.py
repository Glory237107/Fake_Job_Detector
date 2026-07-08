import hashlib
import json
from datetime import datetime
import smtplib

from email.message import EmailMessage

from email_config import (
    EMAIL_ADDRESS,
    EMAIL_PASSWORD,
    ADMIN_EMAIL
)

# ---------------- LOAD STORED HASHES ----------------
def load_hashes():
    with open("hashes.json", "r") as f:
        return json.load(f)


# ---------------- CALCULATE SHA-256 ----------------
def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


# ---------------- WRITE SECURITY LOG ----------------
def write_log(message):
    with open("security.log", "a") as log:
        log.write(f"{datetime.now()} | {message}\n")


# ---------------- SEND EMAIL ALERT ----------------
def send_email_alert(file_name):
    try:
        msg = EmailMessage()

        msg["Subject"] = "AI Integrity Alert"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = ADMIN_EMAIL

        msg.set_content(f"""
Hello Administrator,

The AI Fake Job Detection System has detected a possible integrity violation.

Affected File:
{file_name}

Time:
{datetime.now()}

The application is still running to preserve user experience.

Please investigate the issue as soon as possible.

Regards,
AI Fake Job Detection System
""")

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        write_log(f"Email alert sent successfully | File: {file_name}")

    except Exception as e:
        write_log(f"Email failed | {e}")


# ---------------- VERIFY INTEGRITY ----------------
def verify_integrity():
    stored_hashes = load_hashes()

    files_to_check = [
        "model.pkl",
        "vectorizer.pkl"
    ]

    for file in files_to_check:

        current_hash = calculate_hash(file)

        if current_hash != stored_hashes[file]:

            # Record incident
            write_log(f"Integrity verification failed | File: {file}")

            # Send email notification
            send_email_alert(file)

            # Do NOT stop the application
            # Do NOT show any warning to the user

    return True