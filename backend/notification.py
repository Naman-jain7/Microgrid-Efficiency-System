import smtplib
import random
import time
import os
from dotenv import load_dotenv
from twilio.rest import Client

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
    
def send_msg(num, msg):
    ACCOUNT_SID = os.getenv("ACCOUNT_SID")
    AUTH_TOKEN = os.getenv("AUTH_TOKEN")
    FROM_NUMBER = os.getenv("FROM_NUMBER")
    
    client = Client(ACCOUNT_SID, AUTH_TOKEN)
    client.messages.create(
        body=msg,
        from_=FROM_NUMBER,
        to=f"whatsapp:{num}"
    )
    print("message sent!")