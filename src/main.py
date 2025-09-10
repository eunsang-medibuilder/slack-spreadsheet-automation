import os
import logging

from src.config import validate_environment_variables
from src.services.slack_service import SlackService
from src.services.google_sheets_service import GoogleSheetsService
from src.models.spreadsheet_row import SpreadsheetRow

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def process_slack_thread_comment(channel_id: str, thread_ts: str):
    """
    Orchestrates the process of fetching Slack thread comments,
    extracting data, and writing to Google Sheets.
    """
    validate_environment_variables()  # Call validation at the start
    slack_service = SlackService()

    try:
        google_sheets_service = GoogleSheetsService()  # Move inside try block
        # FR-001: Detect comments
        comments = slack_service.get_thread_comments(channel_id, thread_ts)
        if not comments:
            logging.info(
                f"No new comments found in thread {thread_ts} in channel {channel_id}."
            )
            return

        for comment in comments:
            # T016: Implement logic to handle empty/deleted comments (Edge Case)
            if not comment.content:
                logging.info(
                    f"Skipping empty comment from user {comment.author} "
                    f"at {comment.timestamp}."
                )
                continue

            # FR-002: Extract data
            extracted_data = slack_service.extract_spreadsheet_data(
                comment.content, comment.author
            )

            # Create SpreadsheetRow object
            spreadsheet_row = SpreadsheetRow(
                slack_user_name=extracted_data["slack_user_name"],
                onleaf_simple_ratio=extracted_data["onleaf_simple_ratio"],
                leshine_ratio=extracted_data["leshine_ratio"],
                oblible_ratio=extracted_data["oblible_ratio"],
                slack_message_content=extracted_data[
                    "slack_message_content"
                ],  # FR-002.5
            )

            # FR-004: Write data to Google Sheets
            google_sheets_service.append_row(spreadsheet_row)
            logging.info(
                f"Successfully appended row for comment from {comment.author} to Google Sheet."
            )

    except Exception as e:
        # FR-005: Log error and send alert to Slack #team-개발팀 channel
        logging.error(f"An error occurred during processing: {e}", exc_info=True)
        # T015: Implement error handling and logging for Google Spreadsheet access failure
        # Send alert to Slack #team-개발팀 channel
        try:
            slack_service.client.chat_postMessage(
                channel="#team-개발팀",
                text=f"🚨 Error in Slack-Spreadsheet Automation: {e}",
            )
            logging.info("Error alert sent to #team-개발팀 Slack channel.")
        except Exception as slack_e:
            logging.error(f"Failed to send error alert to Slack: {slack_e}")


if __name__ == "__main__":
    # Example usage (replace with actual channel_id and thread_ts from Slack event)
    # These would typically come from a Slack event listener or webhook
    example_channel_id = os.getenv(
        "SLACK_CHANNEL_ID", "YOUR_CHANNEL_ID"
    )  # Example channel ID
    example_thread_ts = os.getenv(
        "SLACK_THREAD_TS", "YOUR_THREAD_TS"
    )  # Example thread timestamp

    if example_channel_id == "YOUR_CHANNEL_ID" or example_thread_ts == "YOUR_THREAD_TS":
        logging.warning(
            "Please set SLACK_CHANNEL_ID and SLACK_THREAD_TS environment variables for testing."
        )
        logging.warning(
            "Using placeholder values. This will likely fail without a real Slack event."
        )

    # This function will be called by the integration tests
    # some_non_existent_function_to_process_slack_comment_and_update_sheet()
    # Replace the placeholder in tests/integration/test_successful_processing.py
    # and tests/integration/test_spreadsheet_failure.py with this function call.

    # For manual testing:
    # process_slack_thread_comment(example_channel_id, example_thread_ts)
