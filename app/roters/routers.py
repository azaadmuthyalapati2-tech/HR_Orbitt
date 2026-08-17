from fastapi import APIRouter
from app.services.login_services import LoginService

router = APIRouter()

login_service = LoginService()


@router.get("/")
def welocme():
    return login_service.welcome()




