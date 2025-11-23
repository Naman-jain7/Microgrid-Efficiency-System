from django.contrib.auth.hashers import make_password

from users.models import User

def get_user(email:str):
    try:
        return User.objects.get(email=email)
    except User.DoesNotExist:
        return None

def add_user(**data):
    if User.objects.filter(email=data['email']).exists():
        return None
    if User.objects.filter(username=data['username']).exists():
        return None
    
    data['password'] = make_password(data['password'])
    user = User.objects.create(**data)
    return user.id