import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = BASE_DIR / "templates"
OUTPUT_DIR = BASE_DIR / "output" / "generated_pdf"

SERVICE_ACCOUNT_FILE = BASE_DIR / "service_account.json"
PDF_TEMPLATE = TEMPLATE_DIR / "medical_assessment_template.pdf"

GOOGLE_SHEET_NAME = os.getenv("GOOGLE_SHEET_NAME", "medical_form_responses")

SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
FROM_EMAIL = os.getenv("FROM_EMAIL", SMTP_USER)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)