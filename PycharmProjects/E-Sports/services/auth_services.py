from Helpers.hashing import MySecurityVault
from validators.user_validator import UserValidator
from Infrastructure.database import register_new_user, fetch_all_users, get_user_by_email
from Infrastructure.logger import log


class AuthService:
    def __init__(self, otp_service):
        self.otp_service = otp_service

    def register_user(self, user):
        errors = UserValidator.validate_user(user)
        if errors:
            return {"success": False, "errors": errors, "status": 400}

        if UserValidator.email_exists(user.email):
            log(f"Registration failed: {user.email} already exists", "AuthService", "WARN")
            return {"success": False, "errors": ["Email already exists"], "status": 400}

        salt = MySecurityVault.get_random_bytes()
        user.password = MySecurityVault.create_hash(user.password, salt)

        register_new_user(user)
        log(f"User {user.username} registered successfully", "AuthService", "SUCCESS")
        return {"success": True, "message": "User registered successfully"}

    def login_user(self, login_model):
        user = get_user_by_email(login_model.email)
        if not user:
            return {"success": False, "errors": ["User not found"], "status": 404}

        otp = self.otp_service.send_login_otp(login_model.email, user["username"])
        if not otp:
            return {"success": False, "errors": ["MFA Service Error"], "status": 500}

        return {"success": True, "message": f"Security code sent to {login_model.email}"}

    def verify_login(self, otp_model):
        if self.otp_service.verify_otp(otp_model.email, otp_model.otp):
            log(f"MFA Verified for {otp_model.email}", "AuthService", "SUCCESS")
            return {"success": True, "message": "Login successful"}
        return {"success": False, "errors": ["Invalid code"], "status": 401}

    def get_all_users(self):
        users = fetch_all_users()
        return {"success": True, "data": users} if users else {"success": False, "status": 404}