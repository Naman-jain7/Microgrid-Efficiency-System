from app.core.supabase_db import create_user_client, supabase

def signup_user(email: str, password: str, full_name: str, username: str):
    res = supabase.auth.sign_up({
        "email": email,
        "password": password,
        "options": {"data": {"full_name": full_name, "username": username}},
    })
    return res


def login_user(email: str, password: str):
    res = supabase.auth.sign_in_with_password({"email": email, "password": password})

    return res


def create_profile(user_id, full_name, username, access_token):
    user_supabase = create_user_client(access_token)

    return (
        user_supabase.table("profiles")
        .insert({"id": user_id, "full_name": full_name, "username": username})
        .execute()
    )
