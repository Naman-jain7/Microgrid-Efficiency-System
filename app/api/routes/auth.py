from fastapi import APIRouter, Form, HTTPException
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.services.auth_service import signup_user, login_user, create_profile

router = APIRouter()


@router.get("/signup", response_class=HTMLResponse)
def signup_page(request: Request):
    return templates.TemplateResponse(request=request, name="signup.html", context={"request": request})


@router.post("/signup")
def signup(
    fullname: str = Form(...),
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    confirm_password: str = Form(...),
):
    if password != confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")

    res = signup_user(email, password, fullname.strip(), username.strip())

    if not res.user:
        raise HTTPException(status_code=400, detail="Signup failed")

    return JSONResponse({
        "message": "Signup successful. Please login."
    })

templates = Jinja2Templates(directory="app/templates")


@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(request=request, name="login.html", context={"request": request})


@router.post("/login")
def login(email: str = Form(...), password: str = Form(...)):
    res = login_user(email, password)

    if not res.user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = res.session.access_token
    user_id = res.user.id

    # create profile if not exists
    from app.services.db_service import get_profile

    profile = get_profile(user_id, access_token)

    if not profile.data:
        user_metadata = res.user.user_metadata or {}
        create_profile(
            user_id,
            user_metadata.get("full_name") or "User",
            user_metadata.get("username") or "user_" + user_id[:5],
            access_token,
        )

    response = RedirectResponse(url="/dashboard", status_code=303)

    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
    )

    return response


@router.post("/logout")
def logout():
    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookie("access_token")
    return response
