from app.core.supabase_db import create_user_client

def get_profile(user_id, token: str):
    user_supabase = create_user_client(token)
    return (
        user_supabase.table('profiles')
        .select('*')
        .eq('id', user_id)
        .execute()
    )

def add_notification(user_id, title, text, status, token: str):
    user_supabase = create_user_client(token)
    return (
        user_supabase.table("notifications")
        .insert({"user_id": user_id, "title": title, "text": text, "status": status})
        .execute()
    )


def get_notifications(user_id: str, token: str, limit: int = 10):
    user_supabase = create_user_client(token)
    return (
        user_supabase.table("notifications")
        .select("*")
        .eq("user_id", user_id)
        .order("created_at", desc=True)  # Get newest first
        .limit(limit)  # Only get 10
        .execute()
    )


def add_report(user_id, file_name, file_url, token: str):
    user_supabase = create_user_client(token)
    return (
        user_supabase.table("reports")
        .insert({"user_id": user_id, "file_name": file_name, "file_url": file_url})
        .execute()
    )
