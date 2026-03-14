# Medical Form Automation System

A Python-based document automation workflow that retrieves structured response data from Google Sheets, fills a PDF template, and distributes generated documents via email.

The system was designed to automate administrative workflows that normally require manual form processing.

---

## System Workflow

1. User submits a form through an online questionnaire.
2. Responses are automatically stored in Google Sheets.
3. A Python backend service retrieves the response data using the Google Sheets API.
4. The system maps form responses into placeholders within a PDF template.
5. A completed PDF document is generated automatically.
6. The generated document is sent via email to the intended recipient.
7. The processed record is marked to prevent duplicate processing.

---

## Features

- Google Sheets API integration for retrieving form responses
- Automated PDF generation using template placeholders
- Email delivery with generated PDF attachments
- Automatic record tracking to avoid duplicate processing
- Modular Python architecture separating services and processing logic

---

## Tech Stack

- Python
- Google Sheets API (gspread)
- PyMuPDF
- SMTP email service

---

## Project Structure
```
medical-form-automation
│
├── app/
│ ├── config.py
│ ├── sheets_client.py
│ ├── pdf_service.py
│ ├── email_service.py
│ ├── processor.py
│ └── main.py
│
├── templates/
│ └── medical_assessment_template.pdf
│
├── requirements.txt
├── .env.example
└── README.md
```
---

## Setup

Install dependencies:
```
pip install -r requirements.txt
```

Configure environment variables using `.env`:
```
SMTP_USER=your_email@example.com
SMTP_PASSWORD=your_app_password
```

Run the automation:
```
python app/main.py
```
---

## Notes

This repository is a sanitized demonstration version of the original automation workflow.

All company-specific identifiers, internal templates, and sensitive credentials have been removed or replaced with generic placeholders.