from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.core.cache import cache
from backend.database import add_user, get_user, update_password
from backend.notification import send_code
from django.contrib.auth.hashers import check_password
from django.contrib.auth import logout
from django.contrib import messages
from django.views.decorators.http import require_POST
import time

def home(request):
    return render(request, 'home.html')

def signup(request):
    if request.method=='POST':
        full_name = request.POST.get('fullname')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password!=confirm_password:
            return render(request, "signup.html", {'messages': "Passwords do not match."})
        data = {"full_name":full_name,"username":username, "email":email, "password":password}
        user_id = add_user(**data)
        if not user_id:
            return render(request, "signup.html",{"messages": "Account creation failed. Email may already exist."})

        messages.success(request, "account created successfully")
        return redirect('login')
    return render(request, 'signup.html')

def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = get_user(email)
        if not user:
            return render(request, 'login.html',{'messages':'Invalid email or password'})
        if not check_password(password, user.password):
            return render(request, "login.html", {"messages": "Invalid email or password"})
        
        # save login session info
        request.session['user_id'] = user.id # type: ignore
        return redirect('dashboard')
    return render(request, 'login.html')


def forgot_password(request):
    if request.method=='POST':
        action = request.POST.get("action")
        email = request.POST.get("email")
        
        if action=="send_code":
            user = get_user(email)
            if not user:
                messages.error(request, 'Invalid email')
                return render(request, 'forgot_password.html')
            
            sent_code = send_code(email)
            cache.set(f'verif_code_{email}', sent_code, timeout=300)
            messages.success(request, "Verification code sent!")
            return render(request, 'forgot_password.html')
        
        elif action=="confirm":
            entered_code=request.POST.get("code")
            saved_code=cache.get(f"verif_code_{email}")
            
            if saved_code is None:
                messages.error(request, "Code expired!")
                return render(request, "forgot_password.html")
            
            if entered_code!=str(saved_code):
                messages.error(request, "Invalid code!")
                return render(request, "forgot_password.html")
            
            user = get_user(email)
            request.session['user_id'] = user.id # type: ignore
            cache.delete(f'verif_code_{email}')
            return redirect('reset_password')
        
    return render(request, 'forgot_password.html')

def reset_password(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('forgot_password')
    
    if request.method=='POST':
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password!=confirm_password:
            messages.error(request, "Passwords don't match!")
            return render(request, 'reset_password.html')
            
        else:  
            update_password(user_id, password)
            messages.success(request, "Password reset successfully!")
                
    return render(request, 'reset_password.html')

@require_POST
def logout_user(request):
    logout(request)
    request.session.pop('user_id',None)
    request.session.modified=True
    return redirect('login')