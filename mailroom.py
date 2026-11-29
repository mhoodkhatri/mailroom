# mailroom.py: functions for reading subscribers, and a small command.
# Run it:  uv run python mailroom.py subscribers
#          uv run python mailroom.py check issues/issue-01.md
import sys
from datetime import date, timedelta


def read_subscribers(path: str) -> str:
    with open(path, encoding="utf-8") as file:
        text = file.read()
    return text


def count_emails(text: str) -> int:
    count = 0
    for line in text.splitlines():
        if line.strip():
            count = count + 1
    return count - 1


def count_in_group(text: str, group: str) -> int:
    count = 0
    for line in text.splitlines():
        if line.strip():
            parts = line.split(",")
            if parts[3] == group:
                count = count + 1
    return count


def count_joined_since(text: str, run_date: date, days: int) -> int:
    start = run_date - timedelta(days=days)
    count = 0
    for line in text.splitlines():
        if line.strip():
            parts = line.split(",")
            if parts[4] != "joined_on":
                joined = date.fromisoformat(parts[4])
                if start <= joined and joined <= run_date:
                    count = count + 1
    return count


def next_send(run_date: date) -> date:
    if run_date.month == 12:
        day = date(run_date.year + 1, 1, 1)
    else:
        day = date(run_date.year, run_date.month + 1, 1)
    while day.weekday() != 0:
        day = day + timedelta(days=1)
    return day


def get_option(args: list[str], name: str) -> str:
    # the word typed after name, for example "30" after "--since-days"
    i = 0
    while i < len(args) - 1:
        if args[i] == name:
            return args[i + 1]
        i = i + 1
    return ""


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


def count_text(text: str, piece: str) -> int:
    # how many times piece appears in text, checked at every position
    count = 0
    i = 0
    while i < len(text):
        if text[i:i + len(piece)] == piece:
            count = count + 1
        i = i + 1
    return count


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


if __name__ == "__main__":
    # the only place that reads today's date
    run_date_text = get_option(sys.argv, "--run-date")
    if run_date_text:
        run_date = date.fromisoformat(run_date_text)
    else:
        run_date = date.today()

    if len(sys.argv) < 2:
        print("Please type a command, for example: subscribers")
    elif sys.argv[1] == "subscribers":
        text = read_subscribers("data/subscribers.csv")
        since_days_text = get_option(sys.argv, "--since-days")
        if since_days_text:
            days = int(since_days_text)
            print("Run date:")
            print(run_date)
            print("Days back:")
            print(days)
            print("Joined:")
            print(count_joined_since(text, run_date, days))
        else:
            print("Total emails:")
            print(count_emails(text))
            for group in ["daily-drinkers", "tea-curious", "gift-buyers"]:
                print(group)
                print(count_in_group(text, group))
    elif sys.argv[1] == "next-send":
        print("Run date:")
        print(run_date)
        print("Next send:")
        print(next_send(run_date))
    elif sys.argv[1] == "check":
        if len(sys.argv) < 3:
            print("Please type an issue file, for example: issues/issue-01.md")
            sys.exit(1)
        with open(sys.argv[2], encoding="utf-8") as file:
            issue_text = file.read()
        problems = check_issue(issue_text)
        if problems:
            for problem in problems:
                print(problem)
            sys.exit(1)
        print("OK")
        sys.exit(0)
    else:
        print("Unknown command")
