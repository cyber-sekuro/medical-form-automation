import os
import smtplib
from email.message import EmailMessage

from app.config import FROM_EMAIL, SMTP_PASSWORD, SMTP_PORT, SMTP_SERVER, SMTP_USER


def send_email_with_pdf(to_email: str, subject: str, body: str, pdf_path: str) -> None:
    if not to_email:
        return

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = FROM_EMAIL
    msg["To"] = to_email
    msg.set_content(body)

    with open(pdf_path, "rb") as file:
        pdf_data = file.read()

    filename = os.path.basename(pdf_path)
    msg.add_attachment(
        pdf_data,
        maintype="application",
        subtype="pdf",
        filename=filename,
    )

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)