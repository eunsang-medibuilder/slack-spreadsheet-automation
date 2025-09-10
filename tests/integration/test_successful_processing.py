import unittest
import os
from unittest.mock import patch, MagicMock


class TestSuccessfulCommentProcessing(unittest.TestCase):

    @patch.dict(os.environ, {
        "SLACK_BOT_TOKEN": "xoxb-test-token",
        "GOOGLE_SHEETS_CREDENTIALS_PATH": "/tmp/test_credentials.json",
        "GOOGLE_SPREADSHEET_ID": "test_spreadsheet_id",
        "TARGET_SHEET_NAME": "개발팀",
        "SLACK_CHANNEL_ID": "test_channel_id",
        "SLACK_THREAD_TS": "test_thread_ts"
    })
    @patch('src.services.slack_service.SlackService')
    @patch('src.services.google_sheets_service.GoogleSheetsService')
    def test_successful_comment_processing(self, mock_sheets_service, mock_slack_service):
        # Mock Slack service
        mock_slack_instance = MagicMock()
        mock_slack_service.return_value = mock_slack_instance
        
        # Create mock comment
        from src.models.slack_comment import SlackComment
        mock_comment = SlackComment(
            author="홍길동",
            content="이름:홍길동 온리프 10.50% 심플 20.00% 르샤인 5.00% 오블리브 15.00% 테스트 메시지",
            timestamp="12345.67890"
        )
        mock_slack_instance.get_thread_comments.return_value = [mock_comment]

        # Mock Google Sheets service
        mock_sheets_instance = MagicMock()
        mock_sheets_service.return_value = mock_sheets_instance
        mock_sheets_instance.append_row.return_value = True

        from src.main import process_slack_thread_comment
        process_slack_thread_comment(channel_id="test_channel", thread_ts="12345.67890")

        # Verify that append_row was called with correct data
        mock_sheets_instance.append_row.assert_called_once()
        call_args = mock_sheets_instance.append_row.call_args[0][0]
        
        # Check the spreadsheet row data
        self.assertEqual(call_args.name, "홍길동")
        self.assertEqual(call_args.onlif_ratio, "10.50%")
        self.assertEqual(call_args.leshine_ratio, "5.00%")
        self.assertEqual(call_args.obliv_ratio, "15.00%")
        self.assertEqual(call_args.original_message, mock_comment.content)


if __name__ == '__main__':
    unittest.main()
