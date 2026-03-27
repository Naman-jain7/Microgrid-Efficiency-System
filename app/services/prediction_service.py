import os
import numpy as np
from PIL import Image

from app.services.db_service import add_notification, add_report
from app.services.storage_service import upload_report_bytes
from backend.utils import generate_status_report_bytes
from backend.notification import send_msg
from ml.cnn.predict import predict_img, get_gradcam_image
import shutil
import base64
import cv2

LABEL_MAP = {
    0: "Bird drop",
    1: "Clean",
    2: "Dusty",
    3: "Electrical Damage",
    4: "Physical Damage",
    5: "Snow-Covered",
}

MESSAGES_MAP = {
    0: "🐦 Bird droppings detected. May cause hotspots and reduce efficiency—clean the panel soon.",
    1: "✅ Panel looks great! No issues detected—keep up the good maintenance.",
    2: "🌫️ Dust buildup detected. This can lower power output—schedule a quick cleaning.",
    3: "⚠️ CRITICAL: Electrical damage detected! Risk of failure or fire—contact a professional immediately.",
    4: "⚠️ CRITICAL: Physical damage (cracks/dents) found. Efficiency may drop—repair or replace urgently.",
    5: "❄️ Snow coverage detected. Blocking sunlight—wait for melting or safely clear it.",
}

IMG_SIZE = (224, 224)


async def run_prediction_pipeline(image_file, user, token=None):
    # Save image to temp file for Grad-CAM processing
    temp_path = "temp_input.jpg"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(image_file.file, buffer)

    # Reset file pointer for subsequent use
    image_file.file.seek(0)

    img = Image.open(image_file.file).convert("RGB")
    img = img.resize(IMG_SIZE)

    img_array = np.array(img, dtype=np.float32)
    img_array = np.expand_dims(img_array, axis=0)

    pred = predict_img(img_array)
    predicted_class = int(np.argmax(pred, axis=1)[0])

    result = LABEL_MAP[predicted_class]
    message = MESSAGES_MAP[predicted_class]

    # Grad-CAM heatmap
    heatmap_bytes = get_gradcam_image(temp_path)
    # Convert heatmap bytes to base64
    heatmap_base64 = base64.b64encode(heatmap_bytes).decode("utf-8")

    # Cleanup
    if os.path.exists(temp_path):
        os.remove(temp_path)

    # create notification
    notif = add_notification(user.id, "System Alert", message, result, token=token)
    notif_data = dict(notif.data[0])
    notif_id = notif_data["id"]

    pdf_filename = f"{user.id}/{notif_id}.pdf"

    # Reset file pointer for the PDF generate logic (not really needed if we just use notif_data)
    # image_file.file.seek(0)

    # generate PDF
    pdf_bytes = generate_status_report_bytes(
        user_name=user.email, user_email=user.email, notification_data=notif_data
    )

    # upload
    file_url = upload_report_bytes(pdf_bytes, pdf_filename, token=token)

    # store report
    add_report(user.id, pdf_filename, file_url, token=token)

    # send message
    send_msg(
        num=os.getenv("PHONE_NUM"),
        msg=f"Solar Panel Alert: {result}. Download your report here:",
        file_url=file_url,
    )

    return result, heatmap_base64
