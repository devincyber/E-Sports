from Infrastructure.logger import log
from models.email_model import TournamentEmail


def send_email(to_address: str, subject: str, body: str):
    email = TournamentEmail(subject, body, to_address)
    log(f"Email sent to {email.to}: {email.subject}", "EmailService", "INFO")
    print(f"\n[EMAIL] To: {email.to}")
    print(f"[EMAIL] Subject: {email.subject}")
    print(f"[EMAIL] Body: {email.body}\n")
