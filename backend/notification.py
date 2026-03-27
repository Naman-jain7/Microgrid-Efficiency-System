import smtplib
import random
import time
import os
from dotenv import load_dotenv
from twilio.rest import Client
from django.conf import settings

load_dotenv()

def send_email(email, content):
    smtp_server = "smtp.gmail.com"
    sender_email = os.getenv("MY_EMAIL")
    smtp_port = 587
    app_password=os.getenv('APP_PASSWORD_FOR_MAIL')
    if not app_password:
        print("no app password")
        raise ValueError("APP_PASSWORD_FOR_MAIL not found in environment")
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls()
    server.login(sender_email, app_password) # type:ignore
    server.sendmail(sender_email, email, content) # type:ignore
    server.quit()


def send_msg(num: str, msg: str, file_url: str = None):
    """send whatsapp/sms msg through twilio"""
    ACCOUNT_SID = os.getenv("ACCOUNT_SID")
    AUTH_TOKEN = os.getenv("AUTH_TOKEN")
    FROM_NUMBER = os.getenv("FROM_NUMBER")  # e.g., 'whatsapp:+14155238886'

    client = Client(ACCOUNT_SID, AUTH_TOKEN)

    # Twilio requires media_url to be a list if provided
    media_url = [file_url] if file_url else None

    message = client.messages.create(
        body=msg, from_=FROM_NUMBER, to=num, media_url=media_url
    )
    print(f"Message sent! SID: {message.sid}")


def send_code(email):
    """sends the code to user through email and returns the value of code"""
    code = random.randint(1000,9999)
    content = f"Your verification code to reset password is {code}"
    send_email(email, content)
    print("email sent!")
    return code
