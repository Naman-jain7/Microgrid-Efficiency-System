from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.auth import get_current_user
from backend.utils import get_temp

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, user=Depends(get_current_user)):
    temperature = get_temp()
    temp = round(temperature, 1) if isinstance(temperature, (int, float)) else None

    return templates.TemplateResponse(
        request=request, name="dashboard.html",
        context={
            "request": request,
            "user": user,
            "user_name": f"{user.email}'s",
            "temp": temp,
        },
    )
