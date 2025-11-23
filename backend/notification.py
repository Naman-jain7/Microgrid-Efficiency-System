import smtplib
import random
import time
import os
from dotenv import load_dotenv
load_dotenv()

def send_email(email, otp):
    smtp_server = "smtp.gmail.com"
    sender_email = "nj323875@gmail.com"
    smtp_port = 587
    content=f"Subject: Login OTP\n\nYour OTP to login is {otp}"
    app_password=os.getenv('APP_PASSWORD_FOR_MAIL')
    
    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, app_password)
        server.sendmail(sender_email, email, content)
        return str(otp)
    except Exception as e:
        return None
    finally:
        server.quit()