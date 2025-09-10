import unittest
from src.services.slack_service import SlackService

class TestDataExtraction(unittest.TestCase):

    def setUp(self):
        self.slack_service = SlackService()

    def test_extract_ratio_found(self):
        # Test cases for FR-002.2, FR-002.3, FR-002.4
        self.assertEqual(self.slack_service._extract_ratio("온리프 12.34%", ["온리프"]), "12.34%")
        self.assertEqual(self.slack_service._extract_ratio("심플 5%", ["심플"]), "5%")
        self.assertEqual(self.slack_service._extract_ratio("르샤인 99.99%", ["르샤인"]), "99.99%")
        self.assertEqual(self.slack_service._extract_ratio("오블리브 0.5%", ["오블리브"]), "0.5%")
        self.assertEqual(self.slack_service._extract_ratio("온리프 100%", ["온리프"]), "100%")
        self.assertEqual(self.slack_service._extract_ratio("온리프 10.5%", ["온리프"]), "10.5%")

    def test_extract_ratio_not_found(self):
        # Test case for when ratio is not found, should return "00.00%"
        self.assertEqual(self.slack_service._extract_ratio("온리프", ["온리프"]), "00.00%")
        self.assertEqual(self.slack_service._extract_ratio("심플", ["심플"]), "00.00%")
        self.assertEqual(self.slack_service._extract_ratio("No ratio here", ["온리프"]), "00.00%")

    def test_extract_spreadsheet_data(self):
        # Test cases for FR-002 and FR-002.1
        comment_content = "이름:김철수 온리프 10.50% 심플 20.00% 르샤인 5.00% 오블리브 15.00% 테스트 메시지"
        author_name = "김철수"
        extracted_data = self.slack_service.extract_spreadsheet_data(comment_content, author_name)

        self.assertEqual(extracted_data["slack_user_name"], "김철수")
        self.assertEqual(extracted_data["onleaf_simple_ratio"], "10.50%")
        self.assertEqual(extracted_data["leshine_ratio"], "5.00%")
        self.assertEqual(extracted_data["oblible_ratio"], "15.00%")
        self.assertEqual(extracted_data["slack_message_content"], comment_content)

    def test_extract_spreadsheet_data_fallback_name(self):
        # Test FR-002.1 fallback
        comment_content = "온리프 10.50% 심플 20.00% 르샤인 5.00% 오블리브 15.00% 테스트 메시지"
        author_name = "FallbackName"
        extracted_data = self.slack_service.extract_spreadsheet_data(comment_content, author_name)
        self.assertEqual(extracted_data["slack_user_name"], "FallbackName") # Should use author_name if "이름:" not found

        comment_content_with_name = "이름:박영희 온리프 10%"
        author_name_from_slack = "SlackUser"
        extracted_data_with_name = self.slack_service.extract_spreadsheet_data(comment_content_with_name, author_name_from_slack)
        self.assertEqual(extracted_data_with_name["slack_user_name"], "박영희") # Should use name from message

    def test_extract_spreadsheet_data_no_ratio(self):
        comment_content = "이름:이영희 테스트 메시지"
        author_name = "이영희"
        extracted_data = self.slack_service.extract_spreadsheet_data(comment_content, author_name)

        self.assertEqual(extracted_data["onleaf_simple_ratio"], "00.00%")
        self.assertEqual(extracted_data["leshine_ratio"], "00.00%")
        self.assertEqual(extracted_data["oblible_ratio"], "00.00%")

if __name__ == '__main__':
    unittest.main()