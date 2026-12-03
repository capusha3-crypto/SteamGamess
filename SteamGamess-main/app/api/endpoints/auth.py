from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse, HTMLResponse
from app.templates.temp import templates
from sqlalchemy.exc import IntegrityError

# DB components
from sqlalchemy import select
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
                                      name="auth.html")

@router.post('/register/user')
def post_register_user(username: str = Form(...),
                       password: str = Form(...),
                       email: str = Form(...),
                       db: Session = Depends(get_db)):
    
                       existing_user = db.scalar(select(User).where((User.username == username) | (User.email == email)))
                       
                       if existing_user:
                           if existing_user.username == username:
                               return RedirectResponse(url='/register/error',
                                   status_code=303)
                           return RedirectResponse(url='/register/error',
                                status_code=303)
                       
                       user = User(
                               username=username,
                               email=email,
                               hashed_password=password_hasher.hash(password)
                       )

                       db.add(user)

                       db.commit()

                       return RedirectResponse(url='/login/user',
                                               status_code=303)