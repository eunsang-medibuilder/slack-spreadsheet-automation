# Slack to Google Spreadsheet Automation

This project automates the process of extracting information from Slack thread comments on bot messages and populating a Google Spreadsheet with the extracted data.

## Features

-   Detects thread comments on specific Slack bot messages.
-   Extracts user names and specific ratio information from comment text.
-   Appends extracted data to a designated Google Spreadsheet.
-   Handles Google Spreadsheet access failures by sending alerts to a Slack channel.
-   Manages sensitive credentials and configuration via environment variables.

## Setup and Usage

For detailed setup instructions and usage examples, please refer to the [Quickstart Guide](specs/001-slack-slack-bot/quickstart.md).

## Development

This project follows a Spec-Driven Development (SDD) lifecycle. Key design and planning documents can be found in the `specs/001-slack-slack-bot/` directory:

-   `spec.md`: Feature Specification
-   `plan.md`: Implementation Plan
-   `research.md`: Research Plan and Findings
-   `data-model.md`: Data Model
-   `tasks.md`: Detailed Development Tasks

## Contributing

(Add contributing guidelines here if applicable)

## License

(Add license information here if applicable)
