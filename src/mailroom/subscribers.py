# subscribers.py: reading subscribers, counting them, and send dates.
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
