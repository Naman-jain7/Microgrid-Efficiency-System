from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.auth import get_current_user
from app.services.db_service import get_notifications

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/notifications", response_class=HTMLResponse)
def notifications(request: Request, user=Depends(get_current_user)):
    # Extract token from cookies if get_current_user doesn't provide it
    token = request.cookies.get("access_token")

    # Update your service call to use the token for RLS
    res = get_notifications(user.id, limit=10, token=token)

    notifications_list = res.data if res.data else []

    return templates.TemplateResponse(
        request=request,
        name="notifications.html",
        context={"request": request, "user": user, "notifications": notifications_list},
    )
