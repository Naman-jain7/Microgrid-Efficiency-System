import os
from dotenv import load_dotenv
from datetime import datetime
from io import BytesIO
import requests
import pytz
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

load_dotenv()

def get_temp():
    city = "Patiala"
    BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
    api_key = os.getenv("OPENWEATHERMAP_API_KEY")
    if not api_key:
        return {"error": "API key missing."}
    params = {"q": city, "appid": api_key, "units": "metric"}
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        temperature = data.get("main", {}).get("temp")
        return temperature if temperature is not None else {"error": "No temp data"}
    except Exception as e:
        return {"error": str(e)}

def generate_status_report_bytes(user_name, user_email, notification_data):
    # Timezone conversion: UTC -> IST
    utc_time_str = notification_data.get("created_at")
    ist_tz = pytz.timezone('Asia/Kolkata')
    
    if utc_time_str:
        try:
            # Parse ISO 8601 string from Supabase (handle 'Z' or offset)
            if utc_time_str.endswith('Z'):
                utc_dt = datetime.fromisoformat(utc_time_str.replace('Z', '+00:00'))
            else:
                utc_dt = datetime.fromisoformat(utc_time_str)
            ist_dt = utc_dt.astimezone(ist_tz)
            ist_time_str = ist_dt.strftime("%Y-%m-%d %I:%M:%S %p")
            report_date = ist_dt.strftime("%B %d, %Y")
        except Exception:
            ist_time_str = utc_time_str
            report_date = datetime.now(ist_tz).strftime("%B %d, %Y")
    else:
        now_ist = datetime.now(ist_tz)
        ist_time_str = now_ist.strftime("%Y-%m-%d %I:%M:%S %p")
        report_date = now_ist.strftime("%B %d, %Y")

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch)
    Story = []
    styles = getSampleStyleSheet()

    # Define Styles
    title_style = ParagraphStyle(
        name="TitleStyle", fontSize=18, alignment=1, spaceAfter=20, fontName="Helvetica-Bold"
    )
    heading_style = ParagraphStyle(
        name="HeadingStyle", fontSize=14, textColor=colors.darkgreen, spaceBefore=15, spaceAfter=10, fontName="Helvetica-Bold"
    )
    body_style = ParagraphStyle(name="BodyStyle", fontSize=10, fontName="Helvetica")

    # Build PDF Content
    Story.append(Paragraph("Solar Panel Status Report", title_style))
    Story.append(Paragraph(f"Date Generated: {report_date} (IST)", body_style))
    Story.append(Spacer(1, 0.2*inch))

    # Recipient Info
    recipient_data = [
        ["Recipient Name:", user_name],
        ["Recipient Email:", user_email],
        ["Report ID:", str(notification_data.get("id", "N/A"))],
    ]
    
    table_style = TableStyle([
        ('BACKGROUND', (0,0), (0,-1), colors.lightgrey),
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ('PADDING', (0,0), (-1,-1), 6),
    ])

    t1 = Table(recipient_data, colWidths=[1.5*inch, 4.5*inch])
    t1.setStyle(table_style)
    Story.append(t1)

    Story.append(Spacer(1, 0.3*inch))
    Story.append(Paragraph("Alert/Notification Details", heading_style))

    # Alert Details
    details = [
        ["Alert Title:", notification_data.get("title", "N/A")],
        ["Detected Status:", notification_data.get("status", "N/A")],
        ["Time of Event:", ist_time_str],
    ]
    t2 = Table(details, colWidths=[1.5*inch, 4.5*inch])
    t2.setStyle(table_style)
    Story.append(t2)

    Story.append(Spacer(1, 0.3*inch))
    Story.append(Paragraph("Detailed Observation:", heading_style))
    Story.append(Paragraph(notification_data.get("text", "No detailed text available."), body_style))

    doc.build(Story)
    buffer.seek(0)
    return buffer.read()
