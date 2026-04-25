from Infrastructure.logger import log


class OtpService:
    def __init__(self):
        self.active_codes = {}

    def generate_otp(self, username: str) -> str:
        ascii_sum = sum(ord(char) for char in username)
        return str(ascii_sum * 7)[-5:].zfill(5)

    def send_login_otp(self, email: str, username: str) -> str:
        otp = self.generate_otp(username)
        self.active_codes[email.lower().strip()] = otp
        log(f"OTP generated for {email}: {otp}", "OtpService", "INFO")
        print(f"\n[MFA] Your security code is: {otp}\n")
        return otp

    def verify_otp(self, email: str, otp: str) -> bool:
        key = email.lower().strip()
        stored = self.active_codes.get(key)
        if stored and stored == otp:
            del self.active_codes[key]
            log(f"OTP verified for {email}", "OtpService", "SUCCESS")
            return True
        log(f"OTP verification failed for {email}", "OtpService", "WARNING")
        return False