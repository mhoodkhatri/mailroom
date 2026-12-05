# checks.py: the rules from docs/email-rules.md. Each check returns a list of problems.
from mailroom.issue import Issue, count_text


def check_subject(issue: Issue) -> list[str]:
    # the first line must be "Subject: ..." with 1 to 50 characters
    if issue.subject == None:
        return ["Subject is missing"]
    if not issue.subject:
        return ["Subject is empty"]
    if len(issue.subject) > 50:
        return ["Subject is too long"]
    return []


def check_preview(issue: Issue) -> list[str]:
    # the second line must be "Preview: ..." with 1 to 90 characters
    if issue.preview == None:
        return ["Preview is missing"]
    if not issue.preview:
        return ["Preview is empty"]
    if len(issue.preview) > 90:
        return ["Preview is too long"]
    return []


def check_greeting(issue: Issue) -> list[str]:
    if count_text(issue.body, "{{first_name}}") == 0:
        return ["Greeting is missing"]
    return []


def check_links(issue: Issue) -> list[str]:
    if len(issue.links) != 1:
        return ["Must have exactly one link"]
    return []


def check_footer(issue: Issue) -> list[str]:
    start = "You're getting this because"
    has_reason = False
    has_unsubscribe = False
    for line in issue.body.splitlines():
        if line[0:len(start)] == start:
            has_reason = True
        if count_text(line, "Unsubscribe: {{unsubscribe_url}}") > 0:
            has_unsubscribe = True
    if not has_reason or not has_unsubscribe:
        return ["Footer is missing"]
    return []


def check_issue(issue: Issue) -> list[str]:
    # every problem from every rule, in the order of docs/email-rules.md
    return (
        check_subject(issue)
        + check_preview(issue)
        + check_greeting(issue)
        + check_links(issue)
        + check_footer(issue)
    )
