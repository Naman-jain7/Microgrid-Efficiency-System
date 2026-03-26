from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.auth import get_current_user

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/predictions", response_class=HTMLResponse)
def predictions(request: Request, user=Depends(get_current_user)):
    return templates.TemplateResponse(
        request=request, name="prediction.html", context={"request": request, "user": user}
    )
