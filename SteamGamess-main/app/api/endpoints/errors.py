from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from app.templates.temp import templates

router = APIRouter()

@router.get('/login/error', response_class=HTMLResponse())
def get_login_error(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request=request,
        name='login_error.html')

@router.get('/login/email/error', response_class=HTMLResponse())
def get_login_email_error(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request=request,
        name='login_email_error.html')
    
@router.get('/register/error', response_class=HTMLResponse)
def get_register_error(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request=request,
        name='auth_error.html')