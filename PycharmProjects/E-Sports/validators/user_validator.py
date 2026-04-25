from Infrastructure.database import get_user_by_email, fetch_all_users


class UserValidator:
    @staticmethod
    def validate_user(user):
        errors = []

        if not user.username or len(user.username) < 3:
            errors.append("Username must be at least 3 characters.")

        if not user.email or "@" not in user.email:
            errors.append("Invalid email address.")

        if UserValidator.check_password_strength(user.password) == "Invalid":
            errors.append(
                "Password too weak. Need 10+ chars with lowercase, number, and symbol."
            )

        return errors

    @staticmethod
    def check_password_strength(password: str) -> str:
        length = len(password)
        upper = sum(1 for c in password if c.isupper())
        lower = sum(1 for c in password if c.islower())
        numbers = sum(1 for c in password if c.isdigit())
        symbols = sum(1 for c in password if not c.isalnum())

        if length < 10 or lower < 1 or numbers < 1 or symbols < 1:
            return "Invalid"

        if length >= 13 and upper >= 1 and lower >= 1 and numbers >= 2 and symbols >= 2:
            return "Strong"

        return "Weak"

    @staticmethod
    def email_exists(email: str) -> bool:
        return get_user_by_email(email) is not None

    @staticmethod
    def username_exists(username: str) -> bool:
        for user in fetch_all_users():
            if user["username"].lower() == username.lower():
                return True
        return False