import gspread
from oauth2client.service_account import ServiceAccountCredentials

from app.config import GOOGLE_SHEET_NAME, SERVICE_ACCOUNT_FILE


class GoogleSheetClient:
    def __init__(self) -> None:
        self.scope = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive",
        ]

    def get_worksheet(self):
        creds = ServiceAccountCredentials.from_json_keyfile_name(
            str(SERVICE_ACCOUNT_FILE),
            self.scope,
        )
        client = gspread.authorize(creds)
        return client.open(GOOGLE_SHEET_NAME).sheet1