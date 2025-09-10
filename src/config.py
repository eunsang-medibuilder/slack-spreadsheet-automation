import os
from dotenv import load_dotenv

# Load environment variables when this module is imported
load_dotenv()

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
GOOGLE_SHEETS_CREDENTIALS_PATH = os.getenv("GOOGLE_SHEETS_CREDENTIALS_PATH")
GOOGLE_SPREADSHEET_ID = os.getenv("GOOGLE_SPREADSHEET_ID")
TARGET_SHEET_NAME = os.getenv("TARGET_SHEET_NAME")


def validate_environment_variables():
    """
    Validates that all required environment variables are set.
    Raises ValueError if any are missing.
    """
    if not all(
        [
            SLACK_BOT_TOKEN,
            GOOGLE_SHEETS_CREDENTIALS_PATH,
            GOOGLE_SPREADSHEET_ID,
            TARGET_SHEET_NAME,
        ]
    ):
        raise ValueError(
            "One or more environment variables are not set. "
            "Please check your .env file or environment settings."
        )
