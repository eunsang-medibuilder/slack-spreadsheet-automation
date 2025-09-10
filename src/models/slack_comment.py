from dataclasses import dataclass
from datetime import datetime


@dataclass
class SlackComment:
    content: str
    author: str
    timestamp: datetime
