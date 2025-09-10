from dataclasses import dataclass


@dataclass
class SpreadsheetRow:
    slack_user_name: str
    onleaf_simple_ratio: str
    leshine_ratio: str
    oblible_ratio: str
    slack_message_content: str

    def to_list(self):
        # This method converts the dataclass to a list suitable for gspread's append_row
        # Assuming the order of columns in the spreadsheet is A, I, L, N, O
        # and other columns are empty or not relevant for this automation.
        # This needs to be carefully mapped to the actual spreadsheet column order.
        # For now, we'll create a list with placeholders for other columns.
        row_data = [
            ""
        ] * 15  # Assuming 15 columns in total for A-O (A=0, I=8, L=11, N=13, O=14)
        row_data[0] = self.slack_user_name  # A
        row_data[8] = self.onleaf_simple_ratio  # I
        row_data[11] = self.leshine_ratio  # L
        row_data[13] = self.oblible_ratio  # N
        row_data[14] = self.slack_message_content  # O
        return row_data
