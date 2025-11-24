import smtplib
import random
import time
import os
from dotenv import load_dotenv
load_dotenv()

def send_email(email, prediction):
    smtp_server = "smtp.gmail.com"
    sender_email = "nj323875@gmail.com"
    smtp_port = 587
    content=f"Subject: Panel Status\n\nYour panel status is: {prediction}"
    app_password=os.getenv('APP_PASSWORD_FOR_MAIL')
    
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls()
    server.login(sender_email, app_password)
    server.sendmail(sender_email, email, content)
    server.quit()