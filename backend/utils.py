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
    
    
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from datetime import datetime

# Define the status mapping for human-readable descriptions
STATUS_MAP = {
    '0': 'Bird drop', 
    '1': 'Clean',
    '2': 'Dusty',
    '3': 'Electrical Damage',
    '4': 'Physical Damage',
    '5': 'Snow-Covered',
    # Add common alert statuses that might not be numeric:
    'over_voltage': 'Critical Over-Voltage Event',
    'general_alert': 'General System Alert'
}

# def get_status_description(status_key):
#     """Retrieves a clean description from the status key."""
#     # Try to match the key directly, falling back to a default description
#     description = STATUS_MAP.get(status_key, STATUS_MAP.get(str(status_key), 'Unknown Status'))
    
#     # Handle the specific case where status might be the text itself (e.g., 'Bird drop')
#     if description == 'Unknown Status' and status_key in STATUS_MAP.values():
#          return status_key
         
#     return description

# def generate_status_report(output_filename, user_name, user_email, notification_data):
#     """
#     Generates a professional PDF report detailing a specific system notification or status.

#     Args:
#         output_filename (str): The name of the file to save (e.g., 'report_user.pdf').
#         user_name (str): The name of the recipient.
#         user_email (str): The email of the recipient.
#         notification_data (dict): The notification dictionary.
#     """
    
#     # --- 1. SETUP DOCUMENT AND STYLES ---
#     doc = SimpleDocTemplate(output_filename, pagesize=letter,
#                             topMargin=0.75 * inch, bottomMargin=0.75 * inch)
#     Story = []
#     styles = getSampleStyleSheet()

#     # Define custom styles
#     styles.add(ParagraphStyle(name='TitleStyle', parent=styles['Normal'],
#                              fontSize=18, spaceAfter=20, alignment=1,
#                              fontName='Helvetica-Bold', textColor=colors.black))
#     styles.add(ParagraphStyle(name='Heading2', parent=styles['Heading2'],
#                              fontSize=14, spaceBefore=15, spaceAfter=8,
#                              fontName='Helvetica-Bold', textColor=colors.darkgreen))
#     styles.add(ParagraphStyle(name='BodyText', parent=styles['Normal'],
#                              fontSize=10, spaceAfter=10, fontName='Helvetica'))
    
#     # --- 2. HEADER/TITLE ---
#     report_date = datetime.now().strftime("%B %d, %Y")
#     Story.append(Paragraph("Solar Panel Status Report", styles['TitleStyle']))
#     Story.append(Paragraph(f"Date Generated: {report_date}", styles['BodyText']))
#     Story.append(Spacer(1, 0.2 * inch))

#     # --- 3. RECIPIENT INFORMATION TABLE ---
#     recipient_data = [
#         ['Recipient Name:', user_name],
#         ['Recipient Email:', user_email],
#         ['Report ID:', notification_data.get('id', 'N/A')]
#     ]
    
#     table_style = TableStyle([
#         ('BACKGROUND', (0, 0), (-1, -1), colors.lightgrey),
#         ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
#         ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
#         ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
#         ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)
#     ])
    
#     t = Table(recipient_data, colWidths=[1.5 * inch, 4.5 * inch])
#     t.setStyle(table_style)
#     Story.append(t)
#     Story.append(Spacer(1, 0.3 * inch))

#     # --- 4. ALERT DETAILS ---
#     Story.append(Paragraph("Alert/Notification Details", styles['Heading2']))

#     # Process and clean notification data
#     alert_title = notification_data.get('title', 'No Title Provided')
#     alert_text = notification_data.get('text', 'No description provided.')
#     alert_status_key = notification_data.get('status', 'general_alert')
#     alert_status_desc = get_status_description(alert_status_key)
#     alert_timestamp_str = notification_data.get('timestamp', 'N/A')
    
#     # Format the timestamp for readability
#     if alert_timestamp_str != 'N/A' and 'T' in alert_timestamp_str:
#         try:
#             # Assuming ISO format like 2025-11-27T13:50:00Z
#             dt = datetime.fromisoformat(alert_timestamp_str.replace('Z', '+00:00'))
#             alert_timestamp_display = dt.strftime("%Y-%m-%d %H:%M:%S UTC")
#         except ValueError:
#             alert_timestamp_display = alert_timestamp_str
#     else:
#         alert_timestamp_display = alert_timestamp_str

#     details_data = [
#         ['Alert Title:', alert_title],
#         ['Detected Status:', alert_status_desc],
#         ['Original Status Key:', alert_status_key],
#         ['Time of Event:', alert_timestamp_display],
#     ]
    
#     t_details = Table(details_data, colWidths=[1.5 * inch, 4.5 * inch])
#     t_details.setStyle(table_style)
#     Story.append(t_details)

#     Story.append(Spacer(1, 0.2 * inch))
#     Story.append(Paragraph("Summary:", styles['BodyText']))
#     Story.append(Paragraph(alert_text, styles['BodyText']))
#     Story.append(Spacer(1, 0.4 * inch))

#     # --- 5. NEXT STEPS (Standard Recommendation) ---
#     Story.append(Paragraph("Recommended Action", styles['Heading2']))
    
#     recommendation = [
#         Paragraph("1. **Urgent Review:** Review the full system logs related to this timestamp.", styles['BodyText']),
#         Paragraph("2. **Physical Inspection:** If the status indicates physical damage or obstruction (e.g., Bird drop, Dusty), a site inspection is required.", styles['BodyText']),
#         Paragraph("3. **System Reset:** For voltage alerts, confirm the inverter state and attempt a soft reset if appropriate.", styles['BodyText']),
#     ]
    
#     for item in recommendation:
#         Story.append(item)
    
#     # --- 6. BUILD AND SAVE ---
#     doc.build(Story)
    
#     return os.path.abspath(output_filename)

# if __name__ == '__main__':
#     # --- EXAMPLE USAGE ---
    
#     # 1. Define Mock Notification Data (Critical Alert)
#     mock_notification_critical = {
#         "id": 123,
#         "title": "Critical System Alert",
#         "text": "Inverter 01 reported an over-voltage event (350V). Immediate attention required to prevent component failure. System shutdown initiated.",
#         "status": "over_voltage", 
#         "timestamp": "2025-11-27T13:50:00Z",
#     }
    
#     # 2. Define Mock Notification Data (Physical Damage)
#     mock_notification_damage = {
#         "id": 124,
#         "title": "Panel Status Change",
#         "text": "The CNN model detected evidence of physical damage on panel array B-05, likely a crack or severe impact.",
#         "status": "4", # Numeric key for Physical Damage
#         "timestamp": "2025-12-01T10:15:00Z",
#     }

#     # Generate the report
#     filepath_critical = generate_status_report(
#         output_filename="critical_alert_report.pdf",
#         user_name="Rajesh Sharma",
#         user_email="rajesh.sharma@example.com",
#         notification_data=mock_notification_critical
#     )
    
#     filepath_damage = generate_status_report(
#         output_filename="damage_status_report.pdf",
#         user_name="Priya Patel",
#         user_email="priya.patel@example.com",
#         notification_data=mock_notification_damage
#     )

#     print(f"Report for Critical Alert generated successfully at: {filepath_critical}")
#     print(f"Report for Damage Status generated successfully at: {filepath_damage}")