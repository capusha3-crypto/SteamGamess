from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from app.templates.temp import templates

router = APIRouter()

@router.get('/main', response_class=HTMLResponse())
def get_main(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request=request,
        name='main.html')