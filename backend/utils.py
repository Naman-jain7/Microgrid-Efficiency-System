import requests
import os # Necessary for os.getenv

def get_temp():
    """
    Fetches the current temperature for Patiala using environment variable for API key.

    Returns:
        The temperature as a float, or a dictionary containing an error message.
    """
    city = "Patiala"
    
    # *** CORRECT BASE URL for current weather data ***
    BASE_URL = "http://api.openweathermap.org/data/2.5/weather" 
    
    api_key = os.getenv("OPENWEATHERMAP_API_KEY")
    
    if not api_key:
        return {'error': 'API key missing. Set OPENWEATHERMAP_API_KEY environment variable.'}
    params = {'q': city,'appid': api_key,'units': 'metric'}
    
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
        
        data = response.json()        
        temperature = data.get("main", {}).get("temp")
        
        if temperature is not None:
            return temperature
        else:
            return {"error": f"Could not extract temperature data from API response for {city}."}

    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            return {"error": f"City '{city}' not found in the weather database."}
        elif response.status_code == 401:
            return {"error": "Invalid API Key. Check your OpenWeatherMap key."}
        else:
            return {"error": f"HTTP error during request: {e}"}
            
    except requests.exceptions.RequestException as e:
        return {"error": f"Connection error: {e}"}
    except Exception as e:
        return {"error": f"An unexpected error occurred: {e}"}
    
    
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from datetime import datetime
from django.conf import settings
import os

def generate_status_report(output_filename, user_name, user_email, notification_data):
    file_path = os.path.join(settings.MEDIA_ROOT, output_filename)
    # --- 1. SETUP DOCUMENT AND STYLES ---
    doc = SimpleDocTemplate(
        file_path,
        pagesize=letter,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch
    )

    Story = []
    styles = getSampleStyleSheet()

    # Custom styles (renamed to avoid KeyError)
    styles.add(ParagraphStyle(
        name='TitleStyle',
        parent=styles['Normal'],
        fontSize=18,
        spaceAfter=20,
        alignment=1,
        fontName='Helvetica-Bold',
        textColor=colors.black
    ))

    styles.add(ParagraphStyle(
        name='Heading2Custom',
        parent=styles['Heading2'],
        fontSize=14,
        spaceBefore=15,
        spaceAfter=8,
        fontName='Helvetica-Bold',
        textColor=colors.darkgreen
    ))

    styles.add(ParagraphStyle(
        name='BodyTextCustom',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=10,
        fontName='Helvetica'
    ))

    # --- 2. HEADER/TITLE ---
    report_date = datetime.now().strftime("%B %d, %Y")
    Story.append(Paragraph("Solar Panel Status Report", styles['TitleStyle']))
    Story.append(Paragraph(f"Date Generated: {report_date}", styles['BodyTextCustom']))
    Story.append(Spacer(1, 0.2 * inch))

    # --- 3. RECIPIENT INFORMATION TABLE ---
    recipient_data = [
        ['Recipient Name:', user_name],
        ['Recipient Email:', user_email],
        ['Report ID:', notification_data.get('id', 'N/A')]
    ]

    table_style = TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.lightgrey),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)
    ])

    t = Table(recipient_data, colWidths=[1.5 * inch, 4.5 * inch])
    t.setStyle(table_style)
    Story.append(t)
    Story.append(Spacer(1, 0.3 * inch))

    # --- 4. ALERT DETAILS ---
    Story.append(Paragraph("Alert/Notification Details", styles['Heading2Custom']))

    details = [
        ['Alert Title:', notification_data.get('title')],
        ['Detected Status:', notification_data.get('status')],
        ['Time of Event:', notification_data.get('timestamp')],
    ]


    td = Table(details, colWidths=[1.5 * inch, 4.5 * inch])
    td.setStyle(table_style)
    Story.append(td)

    Story.append(Spacer(1, 0.3 * inch))
    Story.append(Paragraph(notification_data.get('text',''), styles['BodyTextCustom']))

    doc.build(Story)

    return file_path


# Example usage
# if __name__ == '__main__':

#     mock_notification_critical = {
#         "id": 123,
#         "title": "Critical System Alert",
#         "text": "Inverter 01 reported an over-voltage event (350V).",
#         "status": "over_voltage",
#         "timestamp": "2025-11-27T13:50:00Z",
#     }

#     filepath = generate_status_report(
#         output_filename="critical_alert_report_fixed.pdf",
#         user_name="Rajesh Sharma",
#         user_email="rajesh.sharma@example.com",
#         notification_data=mock_notification_critical
#     )

#     print("Generated:", filepath)
