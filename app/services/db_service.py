from app.core.supabase_db import supabase

def set_auth(token: str):
    """Sets the auth session for the supabase client using the provided user token."""
    supabase.auth.set_session(token, "")

def get_profile(user_id):
    return (
        supabase.table('profiles')
        .select('*')
        .eq('id', user_id)
        .execute()
    )

def add_notification(user_id, title, text, status, token=None):
    if token:
        set_auth(token)
    return (
        supabase.table("notifications")
        .insert({"user_id": user_id, "title": title, "text": text, "status": status})
        .execute()
    )


def get_notifications(user_id: str, limit: int = 10, token=None):
    if token:
        set_auth(token)
    return (
        supabase.table("notifications")
        .select("*")
        .eq("user_id", user_id)
        .order("created_at", desc=True)  # Get newest first
        .limit(limit)  # Only get 10
        .execute()
    )


def add_report(user_id, file_name, file_url, token=None):
    if token:
        set_auth(token)
    return (
        supabase.table("reports")
        .insert({"user_id": user_id, "file_name": file_name, "file_url": file_url})
        .execute()
    )
