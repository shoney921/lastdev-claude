import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from ..core.config import settings


def send_verification_email(email: str, code: str):
    if not settings.SMTP_USER or not settings.SMTP_PASSWORD:
        print(f"[DEV MODE] Verification code for {email}: {code}")
        return

    msg = MIMEMultipart()
    msg["From"] = settings.SMTP_USER
    msg["To"] = email
    msg["Subject"] = "[LastDev] 이메일 인증 코드"

    body = f"""
    안녕하세요!

    LastDev 이메일 인증 코드입니다:

    {code}

    이 코드는 10분간 유효합니다.

    감사합니다.
    LastDev 팀
    """

    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.send_message(msg)
    except Exception as e:
        print(f"Failed to send email: {e}")
