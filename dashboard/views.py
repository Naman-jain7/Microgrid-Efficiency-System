from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.utils import timezone
from users.models import User
from backend.notification import send_msg
from backend.database import add_notification
from backend.utils import get_temp, generate_status_report
from django.conf import settings

import os
from PIL import Image
import numpy as np
from io import BytesIO
import cv2
import csv
from ml.cnn.predict import predict_img

LABEL_MAP = {0:'Bird drop', 1:'Clean',2:'Dusty',3:'Electrical Damage',4:'Physical Damage',5:'Snow-Covered'}
MESSAGES_MAP={
    0: '⚠️ **Solar Panel Anomaly: Bird Drop Detected.** Efficiency may be temporarily reduced. Natural cleaning is expected, but manual cleaning can resolve it immediately.',
    1: '✅ **Solar Panel Status: Clean.** Your panel surface is operating under optimal conditions.',
    2: '🟠 **Solar Panel Anomaly: Dusty Surface.** Significant dust buildup is impacting energy generation. Scheduling a cleaning cycle is recommended to restore full efficiency.',
    3: '⚡ **CRITICAL Anomaly: Electrical Damage.** A potentially serious electrical fault has been identified. **Immediate inspection by a qualified technician is mandatory** to prevent further damage or safety risks.',
    4: '🔨 **CRITICAL Anomaly: Physical Damage Detected.** There is evidence of structural or physical damage (e.g., crack, shattered glass). This requires **urgent physical repair or replacement** to ensure safety and function.',
    5: '❄️ **Solar Panel Anomaly: Snow-Covered.** Energy generation is severely halted due to heavy snow cover. When weather permits, manual removal or allowing natural melt is required.',
}

IMG_SIZE = (224,224)

def get_chart_data(request):
    csv_file_path = os.path.join(settings.BASE_DIR, 'ml', 'time_series', 'dataset.csv')
    
    START_ROW = 33 
    END_ROW = 43
    labels = []
    load_data = []
    solar_data = []
    
    try:
        with open(csv_file_path, 'r', newline='') as file:
            reader = csv.reader(file)
            
            for i, row in enumerate(reader):
                if START_ROW <= i <= END_ROW:
                    # Assuming your CSV columns are: Label (Time), Load, Solar
                    # Adjust these indices (0, 1, 2) based on your actual CSV structure
                    if len(row) >= 3:
                        labels.append(row[0].strip().split(' ')[1]) # e.g., '08:00'
                        # Convert data points to appropriate numeric types
                        load_data.append(float(row[1].strip())) # e.g., 1200
                        solar_data.append(float(row[2].strip())) # e.g., 1600

        # Construct the response object
        data = {
            'labels': labels,
            'load': load_data,
            'solar': solar_data
        }
        return JsonResponse(data)
        
    except FileNotFoundError:
        return JsonResponse({'error': 'CSV file not found.'}, status=404)
    except Exception as e:
        return JsonResponse({'error': f'An error occurred: {e}'}, status=500)


def verify_login(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return None, redirect('login')
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return None, redirect('login')
    return user, None

def dashboard(request):
    user, redirect_response = verify_login(request)
    if redirect_response:
        return redirect_response
    
    temp = round(get_temp(),1) # type: ignore
    return render(request,'dashboard.html',{'user':user, 'user_name':user.full_name+"'s", 'temp':temp}) # type:ignore

def surveillance(request):
    user, redirect_response = verify_login(request)
    if redirect_response:
        return redirect_response
    
    result = None
    
    if request.method=="POST" and "image" in request.FILES:
        try:
            from keras.models import load_model # type: ignore
            from tensorflow.keras import backend as K # type: ignore
            MODEL_PATH = r'ml/cnn/convnext_best.keras'
            print(f"Attempting to load model from: {MODEL_PATH}")
            GLOBAL_MODEL = load_model(MODEL_PATH) if os.path.exists(MODEL_PATH) else None
            if GLOBAL_MODEL:
                print("model loaded")
            else:
                print(f"model not found as {MODEL_PATH}")
        except ImportError:
            print("tensorflow not installed")
            GLOBAL_MODEL=None
        except Exception as e:
            print("error loading the model")
            GLOBAL_MODEL=None

        img_file = request.FILES["image"]
        
        img = Image.open(img_file).convert("RGB")
        img = img.resize(IMG_SIZE)
        
        img_array = np.array(img, dtype=np.float32)
        img_array = np.expand_dims(img_array, axis=0)
        
        pred = predict_img(img_array)
        predicted_class = np.argmax(pred, axis=1)[0]
        
        result = LABEL_MAP[predicted_class]
        # print(f"Subject: Panel Status\n\nYour panel status is: {result}")
        notif = add_notification(user,
            title='System Alert',
            text=MESSAGES_MAP[predicted_class].replace("**",""),
            status=result,
            timestamp=timezone.localtime(timezone.now()).strftime('%Y-%m-%d %H:%M:%S')
        )
        pdf_filename = f"report_{notif['id']}_{user.id}.pdf" # type:ignore
        generate_status_report(
            pdf_filename,
            user_name=user.username, # type:ignore
            user_email=user.email,     # type:ignore
            notification_data=notif
        )
        send_msg(os.getenv("PHONE_NUM"), "Your pdf is attached here", pdf_filename)
    return render(request,'surveillance.html',{'user':user, 'result':result})

def notifications(request):
    user, redirect_response = verify_login(request)
    if redirect_response:
        return redirect_response
    
    recent_5 = user.notifications[:5] # type:ignore
    context = {'user':user, 'notifications': recent_5}
    return render(request,'notifications.html', context)

def predictions(request):
    user, redirect_response = verify_login(request)
    if redirect_response:
        return redirect_response
    
    return render(request,'prediction.html',{'user':user})