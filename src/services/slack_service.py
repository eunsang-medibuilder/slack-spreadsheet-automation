import re
from slack_sdk import WebClient
from datetime import datetime
from src.models.slack_comment import SlackComment
from src.config import SLACK_BOT_TOKEN


class SlackService:
    def __init__(self):
        self.client = WebClient(token=SLACK_BOT_TOKEN)

    def get_thread_comments(
        self, channel_id: str, thread_ts: str
    ) -> list[SlackComment]:
        """
        Fetches thread comments for a given message.
        FR-001: 시스템은 특정 Slack 채널의 봇 메시지에 달린 스레드 댓글을 감지해야 한다.
        """
        try:
            result = self.client.conversations_replies(
                channel=channel_id,
                ts=thread_ts,
                inclusive=False,  # Exclude the parent message
            )
            comments = []
            for message in result.data.get("messages", []):
                # Assuming all messages in a thread are comments after the parent message
                # Further filtering might be needed if bot also posts in thread
                if (
                    message.get("subtype") != "bot_message"
                ):  # Exclude bot's own messages
                    comments.append(
                        SlackComment(
                            content=message.get("text", ""),
                            author=self._get_user_name(message.get("user")),
                            timestamp=datetime.fromtimestamp(float(message.get("ts"))),
                        )
                    )
            return comments
        except Exception as e:
            print(f"Error fetching Slack thread comments: {e}")
            return []

    def _get_user_name(self, user_id: str) -> str:
        """
        FR-002.1: A열에 Slack 사용자의 한글 이름을 입력한다. Slack 표시 이름(display name)을 우선적으로 사용하되,
                  추출이 어려울 경우 메시지 본문에서 "이름:" 형식 뒤의 3글자를 이름으로 사용한다.
        """
        try:
            user_info = self.client.users_info(user=user_id)
            if user_info.data.get("ok") and user_info.data["user"].get("profile"):
                return user_info.data["user"]["profile"].get("display_name", user_id)
        except Exception as e:
            print(f"Error fetching user info for {user_id}: {e}")
        return user_id  # Fallback to user_id if display name not found or error

    def extract_spreadsheet_data(self, comment_content: str, author_name: str) -> dict:
        """
        FR-002: 시스템은 댓글 내용과 작성자 정보를 분석하여 다음 규칙에 따라 '개발팀' 시트의 해당 열에 데이터를 입력해야 한다.
        FR-002.1 (fallback): 메시지 본문에서 "이름:" 형식 뒤의 3글자를 이름으로 사용한다.
        FR-002.2, FR-002.3, FR-002.4: 비율 정보 추출
        FR-002.5: O열에 원본 Slack 메시지 내용을 입력한다.
        """
        data = {
            "slack_user_name": author_name,  # Default to author_name from Slack profile
            "onleaf_simple_ratio": "00.00%",
            "leshine_ratio": "00.00%",
            "oblible_ratio": "00.00%",
            "slack_message_content": comment_content,
        }

        # Fallback for user name if "이름:" is found in message
        name_match = re.search(r"이름:(\S{3})", comment_content)
        if name_match:
            data["slack_user_name"] = name_match.group(1)

        # Extract ratios
        data["onleaf_simple_ratio"] = self._extract_ratio(
            comment_content, ["온리프", "심플"]
        )
        data["leshine_ratio"] = self._extract_ratio(comment_content, ["르샤인"])
        data["oblible_ratio"] = self._extract_ratio(comment_content, ["오블리브"])

        return data

    def _extract_ratio(self, text: str, keywords: list[str]) -> str:
        """
        Extracts ratio from text based on keywords.
        FR-002.2, FR-002.3, FR-002.4: 비율(%) 정보를 추출하여 00.00% 형식으로 입력한다.
                                      해당 정보를 찾을 수 없을 경우 00.00%로 기록한다.
        """
        for keyword in keywords:
            # Find keyword and look for percentage in vicinity
            pattern = rf"{keyword}\s*(\d{{1,3}}(?:\.\d{{1,2}})?%)"
            match = re.search(pattern, text)
            if match:
                return match.group(1)

            # As per FR-002.2, FR-002.3, FR-002.4, if not found, default to 00.00%
        return "00.00%"
