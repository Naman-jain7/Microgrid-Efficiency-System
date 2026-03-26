from app.core.supabase_db import supabase
from supabase import create_client
import os

SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_ANON_KEY')

def signup_user(email: str, password: str):
    res = supabase.auth.sign_up({"email": email, "password": password})
    return res


def login_user(email: str, password: str):
    res = supabase.auth.sign_in_with_password({"email": email, "password": password})

    return res


def create_profile(user_id, full_name, username, access_token):
    client = create_client(SUPABASE_URL, SUPABASE_KEY)
    client.postgrest.auth(access_token)

    return client.table('profiles').insert({
        'id':user_id,
        'full_name':full_name,
        'username':username
    }).execute()