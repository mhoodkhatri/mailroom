# checks.py: the rules from docs/email-rules.md. Each check returns a list of problems.
from mailroom.issue import count_text


def check_subject(issue_text: str) -> list[str]:
    # the first line must be "Subject: ..." with 1 to 50 characters
    lines = issue_text.splitlines()
    if len(lines) == 0 or lines[0][0:8] != "Subject:":
        return ["Subject is missing"]
    first_line = lines[0]
    subject = first_line[8:len(first_line)].strip()
    if not subject:
        return ["Subject is empty"]
    if len(subject) > 50:
        return ["Subject is too long"]
    return []


def check_preview(issue_text: str) -> list[str]:
    # the second line must be "Preview: ..." with 1 to 90 characters
    lines = issue_text.splitlines()
    if len(lines) < 2 or lines[1][0:8] != "Preview:":
        return ["Preview is missing"]
    second_line = lines[1]
    preview = second_line[8:len(second_line)].strip()
    if not preview:
        return ["Preview is empty"]
    if len(preview) > 90:
        return ["Preview is too long"]
    return []


def check_greeting(issue_text: str) -> list[str]:
    if count_text(issue_text, "{{first_name}}") == 0:
        return ["Greeting is missing"]
    return []


def check_links(issue_text: str) -> list[str]:
    # a link looks like [Button text](https://...) or (http://...)
    if count_text(issue_text, "](http") != 1:
        return ["Must have exactly one link"]
    return []


def check_footer(issue_text: str) -> list[str]:
    start = "You're getting this because"
    has_reason = False
    has_unsubscribe = False
    for line in issue_text.splitlines():
        if line[0:len(start)] == start:
            has_reason = True
        if count_text(line, "Unsubscribe: {{unsubscribe_url}}") > 0:
            has_unsubscribe = True
    if not has_reason or not has_unsubscribe:
        return ["Footer is missing"]
    return []


def check_issue(issue_text: str) -> list[str]:
    # every problem from every rule, in the order of docs/email-rules.md
    return (
        check_subject(issue_text)
        + check_preview(issue_text)
        + check_greeting(issue_text)
        + check_links(issue_text)
        + check_footer(issue_text)
    )
