from fastapi import APIRouter, Request, Form, Depends
from app.templates.temp import templates
from fastapi.responses import RedirectResponse, HTMLResponse

router = APIRouter()

@router.get('/login/user', response_class=HTMLResponse)
def get_login_user(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request=request,
                                      name='login.html')
