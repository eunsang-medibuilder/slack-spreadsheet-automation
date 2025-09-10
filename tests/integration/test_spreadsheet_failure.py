import unittest
import os
from unittest.mock import patch, MagicMock

class TestGoogleSpreadsheetAccessFailure(unittest.TestCase):

    @patch.dict(os.environ, {
        "SLACK_BOT_TOKEN": "xoxb-test-token",
        "GOOGLE_SHEETS_CREDENTIALS_PATH": "/tmp/test_credentials.json", # This path doesn't need to exist for the mock
        "GOOGLE_SPREADSHEET_ID": "test_spreadsheet_id",
        "TARGET_SHEET_NAME": "개발팀",
        "SLACK_CHANNEL_ID": "test_channel_id",
        "SLACK_THREAD_TS": "test_thread_ts"
    })
    @patch('gspread.authorize') # Mock gspread.authorize directly
    @patch('src.services.slack_service.WebClient') # Patch WebClient where it's used
    @patch('logging.error') # To check if error is logged
    @patch('oauth2client.service_account.ServiceAccountCredentials.from_json_keyfile_name')
    def test_spreadsheet_access_failure(self, mock_from_json_keyfile_name, mock_error_logger, mock_slack_client, mock_gspread_authorize):
        # Mock gspread to raise an exception when trying to open the spreadsheet
        mock_from_json_keyfile_name.return_value = MagicMock() # Return a mock credential object
        mock_gspread_authorize.side_effect = Exception("Google Sheets API access denied") # Mock gspread.authorize

        # Mock Slack client for sending alert
        mock_slack_client_instance = MagicMock()
        mock_slack_client.return_value = mock_slack_client_instance
        
        # Configure the mock Slack client instance
                # Mock Slack client for sending alert
        mock_slack_client_instance = MagicMock()
        mock_slack_client.return_value = mock_slack_client_instance
        
        # Configure the mock Slack client instance
                # Mock Slack client for sending alert
        mock_slack_client_instance = MagicMock()
        mock_slack_client.return_value = mock_slack_client_instance
        
        # Configure the mock Slack client instance
                # Mock Slack client for sending alert
        mock_slack_client_instance = MagicMock()
        mock_slack_client.return_value = mock_slack_client_instance
        
        # Configure the mock Slack client instance
                # Mock Slack client for sending alert
        mock_slack_client_instance = MagicMock()
        mock_slack_client.return_value = mock_slack_client_instance
        
        # Configure the mock Slack client instance
                # Mock Slack client for sending alert
        mock_slack_client_instance = MagicMock()
        mock_slack_client.return_value = mock_slack_client_instance
        
        # Configure the mock Slack client instance
                # Mock Slack client for sending alert
        mock_slack_client_instance = MagicMock()
        mock_slack_client.return_value = mock_slack_client_instance
        
        # Configure the mock Slack client instance
                # Mock Slack client for sending alert
        mock_slack_client_instance = MagicMock()
        mock_slack_client.return_value = mock_slack_client_instance
        
        # Configure the mock Slack client instance
        mock_slack_client_instance.conversations_replies.return_value = MagicMock(
            data={
                "messages": [
                    {"text": "bot message", "ts": "12345.00000", "subtype": "bot_message"}, # Added subtype
                    {"text": "이름:홍길동 온리프 10.50% 심플 20.00% 르샤인 5.00% 오블리브 15.00% 테스트 메시지", "user": "U12345", "ts": "12345.67890"}
                ]
            }
        )
        mock_slack_client_instance.users_info.return_value = MagicMock(
            data={
                "ok": True,
                "user": {"profile": {"display_name": "홍길동"}}
            }
        )
        # Ensure chat_postMessage is also mocked
        mock_slack_client_instance.chat_postMessage.return_value = MagicMock(ok=True)
        mock_slack_client_instance.users_info.return_value = MagicMock(
            data={
                "ok": True,
                "user": {"profile": {"display_name": "홍길동"}}
            }
        )
        # Ensure chat_postMessage is also mocked
        mock_slack_client_instance.chat_postMessage.return_value = MagicMock(ok=True)
        mock_slack_client_instance.users_info.return_value = MagicMock(
            data={
                "ok": True,
                "user": {"profile": {"display_name": "홍길동"}}
            }
        )
        # Ensure chat_postMessage is also mocked
        mock_slack_client_instance.chat_postMessage.return_value = MagicMock(ok=True)
        mock_slack_client_instance.users_info.return_value = MagicMock(
            data={
                "ok": True,
                "user": {"profile": {"display_name": "홍길동"}}
            }
        )
        # Ensure chat_postMessage is also mocked
        mock_slack_client_instance.chat_postMessage.return_value = MagicMock(ok=True)
        mock_slack_client_instance.users_info.return_value = MagicMock(
            data={
                "ok": True,
                "user": {"profile": {"display_name": "홍길동"}}
            }
        )
        # Ensure chat_postMessage is also mocked
        mock_slack_client_instance.chat_postMessage.return_value = MagicMock(ok=True)
        mock_slack_client_instance.users_info.return_value = MagicMock(
            data={
                "ok": True,
                "user": {"profile": {"display_name": "홍길동"}}
            }
        )
        # Ensure chat_postMessage is also mocked
        mock_slack_client_instance.chat_postMessage.return_value = MagicMock(ok=True)
        mock_slack_client_instance.users_info.return_value = MagicMock(
            data={
                "ok": True,
                "user": {"profile": {"display_name": "홍길동"}}
            }
        )
        # Ensure chat_postMessage is also mocked
        mock_slack_client_instance.chat_postMessage.return_value = MagicMock(ok=True)
        mock_slack_client_instance.users_info.return_value = MagicMock(
            data={
                "ok": True,
                "user": {"profile": {"display_name": "홍길동"}}
            }
        )

        from src.main import process_slack_thread_comment
        process_slack_thread_comment(channel_id="test_channel", thread_ts="12345.67890")

        # Assertions
        mock_error_logger.assert_called_once()
        mock_slack_client_instance.chat_postMessage.assert_called_once()
        self.assertIn("Error in Slack-Spreadsheet Automation", mock_slack_client_instance.chat_postMessage.call_args[1]['text'])
        self.assertEqual(mock_slack_client_instance.chat_postMessage.call_args[1]['channel'], "#team-개발팀")

if __name__ == '__main__':
    unittest.main()