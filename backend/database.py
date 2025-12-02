from django.contrib.auth.hashers import make_password
from django.db import DatabaseError
from users.models import User

def get_user(email:str):
    """return the user based on given email"""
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
    return user.id # type: ignore

def add_notification(user, **data):
    recent_notifications = user.notifications or []
    next_id = len(recent_notifications) + 1
    new_notification = {
        "id":next_id,
        "title":data['title'],
        "text":data['text'],
        "status":data['status'],
        "timestamp":data['timestamp'],
    }
    
    recent_notifications.insert(0, new_notification)
    user.notifications = recent_notifications[:5]
    user.save()
    return new_notification
    
def update_password(user_id, password):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        raise DatabaseError("User not found in database")
    user.password=make_password(password)
    user.save()
    return