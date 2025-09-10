# Data Model for Slack to Google Spreadsheet Automation

## Entities

### Slack Comment
- **Description**: Represents a thread comment made on a Slack bot's message.
- **Attributes**:
    - `content`: string (댓글 내용) - The full text content of the Slack comment.
    - `author`: string (작성자) - The display name of the Slack user who posted the comment.
    - `timestamp`: datetime (작성 시간) - The timestamp when the comment was posted.

### Spreadsheet Row
- **Description**: Represents a single row in the '개발팀' Google Spreadsheet, populated with data extracted from a Slack comment.
- **Attributes**:
    - `slack_user_name`: string (A열) - Slack user's name in Korean. Prioritize display name; fallback to "이름:" + 3 chars from message.
    - `onleaf_simple_ratio`: string (I열) - Ratio extracted from sentences containing '온리프' or '심플', in `00.00%` format. Default to `00.00%` if not found.
    - `leshine_ratio`: string (L열) - Ratio extracted from sentences containing '르샤인', in `00.00%` format. Default to `00.00%` if not found.
    - `oblible_ratio`: string (N열) - Ratio extracted from sentences containing '오블리브', in `00.00%` format. Default to `00.00%` if not found.
    - `slack_message_content`: string (O열) - The original full Slack message content.

## Relationships
- A `Slack Comment` is processed to generate a `Spreadsheet Row`.
