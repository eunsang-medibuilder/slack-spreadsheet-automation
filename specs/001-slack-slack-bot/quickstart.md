# Quickstart Guide for Slack to Google Spreadsheet Automation

This guide provides steps to quickly set up and verify the functionality of the Slack to Google Spreadsheet automation.

## Prerequisites

-   A Slack workspace with a bot integrated.
-   A Google account with access to Google Sheets.
-   Google Sheets API enabled for your project.
-   Necessary authentication credentials (e.g., service account key) for Google Sheets API.
-   Slack API token for your bot.

## Setup

1.  **Clone the repository**:
    ```bash
    git clone [repository_url]
    cd slack-spreadsheet-automation
    ```
2.  **Configure Environment Variables**:
    Set up the following environment variables with your Slack and Google Sheets API credentials and target sheet information:
    -   `SLACK_BOT_TOKEN`: Your Slack bot token.
    -   `GOOGLE_SHEETS_CREDENTIALS_PATH`: Path to your Google Sheets service account key file (e.g., `path/to/your/credentials.json`).
    -   `GOOGLE_SPREADSHEET_ID`: The ID of your target Google Spreadsheet.
    -   `TARGET_SHEET_NAME`: The name of the target sheet within the spreadsheet (e.g., `개발팀`).

    Example (for Linux/macOS):
    ```bash
    export SLACK_BOT_TOKEN="xoxb-YOUR-SLACK-BOT-TOKEN"
    export GOOGLE_SHEETS_CREDENTIALS_PATH="/path/to/your/google-credentials.json"
    export GOOGLE_SPREADSHEET_ID="YOUR_SPREADSHEET_ID"
    export TARGET_SHEET_NAME="개발팀"
    ```
    (For Windows, use `set` instead of `export` or manage via system environment variables.)

3.  **Install Dependencies**:
    (This step will depend on the chosen language and dependencies, to be determined in Phase 0 research.)
    ```bash
    # Example for Python
    pip install -r requirements.txt
    ```

## Verification (Acceptance Scenarios)

### Scenario 1: Successful Comment Processing

**Given**:
-   The automation script is running.
-   A Slack bot message exists in a specific Slack channel.
-   The Google Spreadsheet with the '개발팀' sheet is accessible and has empty rows.

**When**:
-   A user posts a thread comment to the Slack bot message.
    -   Example comment: "이름:홍길동 온리프 10.50% 심플 20.00% 르샤인 5.00% 오블리브 15.00% 테스트 메시지"

**Then**:
-   The script processes the comment.
-   A new row is added to the '개발팀' sheet in the Google Spreadsheet with the extracted information:
    -   Column A: "홍길동"
    -   Column I: "10.50%" (or "20.00%" if '심플' is prioritized, needs clarification in spec)
    -   Column L: "5.00%"
    -   Column N: "15.00%"
    -   Column O: "이름:홍길동 온리프 10.50% 심플 20.00% 르샤인 5.00% 오블리브 15.00% 테스트 메시지"

### Scenario 2: Google Spreadsheet Access Failure

**Given**:
-   The automation script is running.
-   The Google Spreadsheet is inaccessible (e.g., incorrect ID, network issue, permissions error).

**When**:
-   A user posts a thread comment to the Slack bot message.

**Then**:
-   The script attempts to process the comment and access the Google Spreadsheet.
-   An error is logged.
-   An alert message is sent to the `#team-개발팀` Slack channel, indicating the failure to access the Google Spreadsheet.

## Running the Automation

To run the automation script, ensure all environment variables are set as described in the Setup section.
Then, execute the `main.py` script:

```bash
python3 src/main.py
```

Note: The script expects `SLACK_CHANNEL_ID` and `SLACK_THREAD_TS` to be set as environment variables for it to process specific Slack threads. For testing purposes, you can set these in your `.env` file or directly in your shell.
