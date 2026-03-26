from fastapi import Request, HTTPException
from app.core.supabase_db import supabase


def get_current_user(request: Request):
    token = request.cookies.get("access_token")

    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    try: 
        res = supabase.auth.get_user(token)
    except Exception:
        raise HTTPException(status_code=401, detail='Invalid token')

    if not res or not res.user:
        raise HTTPException(status_code=401, detail="Invalid token")

    return res.user
