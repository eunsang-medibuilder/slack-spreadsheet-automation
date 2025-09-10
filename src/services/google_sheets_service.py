import gspread
from oauth2client.service_account import ServiceAccountCredentials
from src.config import (
    GOOGLE_SHEETS_CREDENTIALS_PATH,
    GOOGLE_SPREADSHEET_ID,
    TARGET_SHEET_NAME,
)
from src.models.spreadsheet_row import SpreadsheetRow


class GoogleSheetsService:
    def __init__(self):
        # Define the scope
        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/drive",
        ]
        # Add your service account file
        creds = ServiceAccountCredentials.from_json_keyfile_name(
            GOOGLE_SHEETS_CREDENTIALS_PATH, scope
        )
        self.client = gspread.authorize(creds)

    def get_target_sheet(self):
        """
        FR-003: 시스템은 지정된 Google 스프레드시트의 '개발팀' 시트에 접근해야 한다.
        """
        try:
            spreadsheet = self.client.open_by_id(GOOGLE_SPREADSHEET_ID)
            worksheet = spreadsheet.worksheet(TARGET_SHEET_NAME)
            return worksheet
        except Exception as e:
            raise Exception(f"Failed to access Google Spreadsheet or worksheet: {e}")

    def append_row(self, row_data: SpreadsheetRow):
        """
        FR-004: 시스템은 대상 시트에서 가장 위의 빈 행을 찾아 추출된 정보를 입력해야 한다.
        """
        try:
            worksheet = self.get_target_sheet()
            # gspread's append_row automatically finds the first empty row
            worksheet.append_row(row_data.to_list())
        except Exception as e:
            raise Exception(f"Failed to append row to Google Spreadsheet: {e}")
