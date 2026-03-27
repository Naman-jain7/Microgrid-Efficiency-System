from fastapi import APIRouter, Request, UploadFile, File, Depends, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.auth import get_current_user
from app.services.prediction_service import run_prediction_pipeline

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/surveillance", response_class=HTMLResponse)
def surveillance_page(request: Request, user=Depends(get_current_user)):
    return templates.TemplateResponse(
        request=request, name="surveillance.html",
        context={"request": request, "user": user, "result": None},
    )


@router.post("/surveillance", response_class=HTMLResponse)
async def surveillance(
    request: Request,
    image: UploadFile = File(...),
    user=Depends(get_current_user),
):
    if not image.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Invalid file type")

    try:
        token = request.cookies.get("access_token")
        result, heatmap = await run_prediction_pipeline(image, user, token)

        return templates.TemplateResponse(
            request=request, name="surveillance.html",
            context={"request": request, "user": user, "result": result, "heatmap": heatmap},
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
