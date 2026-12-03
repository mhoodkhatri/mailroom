# issue.py: looking at the text of an issue.
from dataclasses import dataclass


@dataclass
class Issue:
    subject: str | None  # None when there is no "Subject:" line
    preview: str | None  # None when there is no "Preview:" line
    body: str            # everything after the first two lines
    links: list[str]     # every https://... or http://... address in the body

    def personalize(self, first_name: str) -> str:
        # placeholder: the real version comes in the next commit
        return ""


def parse_issue(text: str) -> Issue:
    # placeholder: the real version comes in the next commit
    return Issue(subject=None, preview=None, body="", links=[])


def count_text(text: str, piece: str) -> int:
    # how many times piece appears in text, checked at every position
    count = 0
    i = 0
    while i < len(text):
        if text[i:i + len(piece)] == piece:
            count = count + 1
        i = i + 1
    return count
