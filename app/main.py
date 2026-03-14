from app.processor import process_new_rows
from app.sheets_client import GoogleSheetClient


def main() -> None:
    sheet_client = GoogleSheetClient()
    worksheet = sheet_client.get_worksheet()
    process_new_rows(worksheet)


if __name__ == "__main__":
    main()