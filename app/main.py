from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
from pathlib import Path
from app.api.routes import auth, dashboard, surveillance, notifications, analytics, predictions

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="home.html", context={"request": request, "user":None, "temp":None})


app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(surveillance.router)
app.include_router(notifications.router)
app.include_router(analytics.router)
app.include_router(predictions.router)
