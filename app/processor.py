from datetime import datetime

from app.config import OUTPUT_DIR
from app.email_service import send_email_with_pdf
from app.pdf_service import generate_filled_pdf


COL_FULL_NAME = "Full Name"
COL_ID_NUMBER = "Identification Number"
COL_CONTACT_NO = "Contact Number"
COL_ADDRESS = "Address"
COL_EXAM_PLACE = "Examination Location"
COL_EXAM_DATE = "Examination Date"
COL_BIRTH_DATE = "Birth Date"
COL_SEX = "Sex"
COL_JOB_TITLE = "Current or Offered Job Title"
COL_EMAIL = "Email Address"
COL_PROCESSED = "Processed"
COL_TIMESTAMP = "Timestamp"

PLACEHOLDERS = {
    "full_name": "<<1>>",
    "id_number": "<<2>>",
    "contact_no": "<<3>>",
    "address": "<<4>>",
    "exam_place": "<<5>>",
    "exam_date": "<<6>>",
    "birth_date": "<<7>>",
    "male": "<<8>>",
    "female": "<<9>>",
    "job_title": "<<10>>",
}


def process_new_rows(sheet) -> None:
    print("=== Start: PDF generation ===\n")

    header = sheet.row_values(1)
    col_idx = {name: i + 1 for i, name in enumerate(header)}

    required_cols = [
        COL_FULL_NAME,
        COL_ID_NUMBER,
        COL_CONTACT_NO,
        COL_ADDRESS,
        COL_EXAM_PLACE,
        COL_EXAM_DATE,
        COL_BIRTH_DATE,
        COL_SEX,
        COL_JOB_TITLE,
        COL_EMAIL,
        COL_PROCESSED,
        COL_TIMESTAMP,
    ]

    for col in required_cols:
        if col not in col_idx:
            raise ValueError(f"Required column '{col}' not found in header: {header}")

    processed_col_idx = col_idx[COL_PROCESSED]
    records = sheet.get_all_records()

    for row_number, row in enumerate(records, start=2):
        processed_value = str(row.get(COL_PROCESSED, "")).strip().upper()
        if processed_value == "YES":
            continue

        full_name = str(row.get(COL_FULL_NAME, "")).strip()
        if not full_name:
            print(f"Row {row_number}: Full Name empty. Skipping.\n")
            continue

        id_number = str(row.get(COL_ID_NUMBER, "")).strip()
        contact_no = str(row.get(COL_CONTACT_NO, "")).strip()
        address = str(row.get(COL_ADDRESS, "")).strip()
        exam_place = str(row.get(COL_EXAM_PLACE, "")).strip()
        exam_date = str(row.get(COL_EXAM_DATE, "")).strip()
        birth_date = str(row.get(COL_BIRTH_DATE, "")).strip()
        sex = str(row.get(COL_SEX, "")).strip()
        job_title = str(row.get(COL_JOB_TITLE, "")).strip()
        email = str(row.get(COL_EMAIL, "")).strip()

        today_str = datetime.now().strftime("%Y%m%d")
        safe_name = "_".join(full_name.split())
        output_filename = f"{safe_name}_{today_str}.pdf"
        output_path = str(OUTPUT_DIR / output_filename)

        print(f"Row {row_number}: Generating PDF for {full_name}...")

        field_map = {
            PLACEHOLDERS["full_name"]: full_name,
            PLACEHOLDERS["id_number"]: id_number,
            PLACEHOLDERS["contact_no"]: contact_no,
            PLACEHOLDERS["address"]: address,
            PLACEHOLDERS["exam_place"]: exam_place,
            PLACEHOLDERS["exam_date"]: exam_date,
            PLACEHOLDERS["birth_date"]: birth_date,
            PLACEHOLDERS["job_title"]: job_title,
            "Sex": sex,
        }

        generate_filled_pdf(output_path, field_map, PLACEHOLDERS)

        print(f"Row {row_number}: PDF saved to {output_path}")

        if email:
            try:
                subject = f"Medical Assessment PDF | {full_name}"
                body = (
                    f"Dear {full_name},\n\n"
                    "Attached is your generated medical assessment PDF.\n\n"
                    "Regards,\n"
                    "Automated Form System"
                )
                send_email_with_pdf(email, subject, body, output_path)
                print(f"Row {row_number}: Email sent to {email}")
            except Exception as exc:
                print(f"Row {row_number}: Failed to send email to {email}: {exc}")
        else:
            print(f"Row {row_number}: No email provided, skipping email sending.")

        sheet.update_cell(row_number, processed_col_idx, "YES")
        print(f"Row {row_number}: Marked Processed = YES\n")

    print("=== Done: All pending rows processed ===\n")