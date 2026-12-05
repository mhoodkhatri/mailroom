# issue.py: an issue of the newsletter, cut into its parts.
from dataclasses import dataclass


@dataclass
class Issue:
    subject: str | None  # None when there is no "Subject:" line
    preview: str | None  # None when there is no "Preview:" line
    body: str            # everything after the first two lines
    links: list[str]     # every https://... or http://... address in the body

    def personalize(self, first_name: str) -> str:
        # the body for one reader; {{unsubscribe_url}} is left for the sender
        return self.body.replace("{{first_name}}", first_name)


def parse_issue(text: str) -> Issue:
    # the only place that cuts the issue text into its parts
    lines = text.splitlines()

    subject = None
    if len(lines) > 0 and lines[0][0:8] == "Subject:":
        subject = lines[0][8:len(lines[0])].strip()

    preview = None
    if len(lines) > 1 and lines[1][0:8] == "Preview:":
        preview = lines[1][8:len(lines[1])].strip()

    body = ""
    i = 2
    while i < len(lines):
        body = body + lines[i] + "\n"
        i = i + 1

    return Issue(subject=subject, preview=preview, body=body, links=find_links(body))


def find_links(body: str) -> list[str]:
    # a link looks like [Button text](https://...); keep the part inside ( )
    links: list[str] = []
    i = 0
    while i < len(body):
        if body[i:i + 6] == "](http":
            start = i + 2
            end = start
            while end < len(body) and body[end] != ")":
                end = end + 1
            links = links + [body[start:end]]
        i = i + 1
    return links


def count_text(text: str, piece: str) -> int:
    # how many times piece appears in text, checked at every position
    count = 0
    i = 0
    while i < len(text):
        if text[i:i + len(piece)] == piece:
            count = count + 1
        i = i + 1
    return count
