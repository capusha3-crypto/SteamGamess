from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse, HTMLResponse
from app.templates.temp import templates

# DB components
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.database.models import User

#Argon2 for password hashing
from argon2 import PasswordHasher

password_hasher = PasswordHasher()

router = APIRouter()

@router.get('/register/user', response_class=HTMLResponse)
def get_register_user(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request=request,
                                      name="register.html")

@router.post('/register/user')
def post_register_user(username: str = Form(...),
                       password: str = Form(...),
                       email: str = Form(...),
                       db: Session = Depends(get_db)):

    
                       user = User(
                               username=username,
                               email=email,
                               password=password_hasher.hash(password)
                       )

                       db.add(user)

                       db.commit()

                       return RedirectResponse(url='/login/user',
                                               status_code=303)