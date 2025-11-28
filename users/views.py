from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.core.cache import cache
from backend.database import add_user, get_user
from django.contrib.auth.hashers import check_password
from django.contrib.auth import logout
from django.contrib import messages
from django.views.decorators.http import require_POST

def home(request):
    return render(request, 'home2.html')

def signup(request):
    if request.method=='POST':
        full_name = request.POST.get('fullname')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password!=confirm_password:
            return render(request, "signup.html", {'popup': "Passwords do not match."})
        data = {"full_name":full_name,"username":username, "email":email, "password":password}
        user_id = add_user(**data)
        if not user_id:
            return render(request, "signup.html",{"popup": "Account creation failed. Email may already exist."})

        messages.success(request, "account created successfully")
        return redirect('login')
    return render(request, 'signup.html')

def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = get_user(email)
        if not user:
            return render(request, 'login.html',{'popup':'Invalid email or password'})
        if not check_password(password, user.password):
            return render(request, "login.html", {"popup": "Invalid email or password"})
        
        # save login session info
        request.session['user_id'] = user.id # type: ignore
        return redirect('dashboard')
    return render(request, 'login.html')

def about(request):
    return render(request, 'about.html')

def forgot_password(request):
    return render(request, 'forgot_password.html')

@require_POST
def logout_user(request):
    logout(request)
    request.session.pop('user_id',None)
    request.session.modified=True
    return redirect('login')