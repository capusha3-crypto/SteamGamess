from fastapi import APIRouter, Request, Form, Depends
from app.templates.temp import templates
from fastapi.responses import RedirectResponse, HTMLResponse

# Argon2 modules
from argon2.exceptions import VerifyMismatchError
from argon2 import PasswordHasher

password_hasher = PasswordHasher()

# DB components
from app.database.session import get_db
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database.models import User

router = APIRouter()

@router.get('/login/user', response_class=HTMLResponse)
def get_login_user(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request=request,
                                      name='login.html')

@router.post('/login/user')
def post_login_user(username: str = Form(...),
                    password: str = Form(...),
                    email: str = Form(...),
                    db: Session = Depends(get_db)):
    
    username = db.scalar(select(User).where(User.username == username))
    
    if username is None:
        return RedirectResponse(
            url='/login/error',
            status_code=301)
    
    email = db.scalar(select(User).where(User.email==email))
    
    if email is None:
        return RedirectResponse(
            url='/login/email/error',
            status_code=301)
    
    try:
        password_hasher.verify(username.hashed_password, password)
    except VerifyMismatchError:
        return RedirectResponse(
            url='/login/error',
            status_code=301)
    
    
    
    return RedirectResponse(
        url='/main',
        status_code=301)

    
