from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.auth import get_current_user
from app.services.db_service import get_notifications

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/notifications", response_class=HTMLResponse)
def notifications(request: Request, user=Depends(get_current_user)):
    res = get_notifications(user.id)

    notifications = res.data or []

    return templates.TemplateResponse(
        request=request, name="notifications.html",
        context={"request": request, "user": user, "notifications": notifications},
    )
