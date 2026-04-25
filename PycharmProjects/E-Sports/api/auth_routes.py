from fastapi import APIRouter
from services.auth_services import AuthService
from models.user_model import UserModel
from models.login_model import LoginModel
from models.otp_model import OtpModel
from services.otp_service import OtpService

router = APIRouter(prefix="/v1/auth", tags=["Wales E-Sports Security"])

otp_engine = OtpService()
auth_engine = AuthService(otp_engine)


@router.post("/enroll")
def register(user: UserModel):
    return auth_engine.register_user(user)


@router.post("/authenticate")
def login_request(data: LoginModel):
    return auth_engine.login_user(data)


@router.post("/verify-mfa")
def verify_mfa(data: OtpModel):
    return auth_engine.verify_login(data)


@router.get("/leaderboard")
def get_all_users():
    return auth_engine.get_all_users()