from django.shortcuts import render, redirect
from users.models import User
import os
from PIL import Image
import numpy as np

try:
    from tensorflow.keras.models import load_model
    from tensorflow.keras import backend as K
    
    # load model
    MODEL_PATH = 'ml/cnn/convnext'
except:
    pass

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
    return render(request,'dashboard.html',{'user':user, 'user_name':user.full_name+"'s"})

def surveillance(request):
    user, redirect_response = verify_login(request)
    if redirect_response:
        return redirect_response
    return render(request,'surveillance.html',{'user':user})

def notifications(request):
    user, redirect_response = verify_login(request)
    if redirect_response:
        return redirect_response
    return render(request,'notification.html',{'user':user})


def predictions(request):
    user, redirect_response = verify_login(request)
    if redirect_response:
        return redirect_response
    return render(request,'prediction.html',{'user':user})
