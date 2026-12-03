# subscribers.py: reading subscribers, counting them, and send dates.
from dataclasses import dataclass
from datetime import date, timedelta


@dataclass
class Subscriber:
    # one row of data/subscribers.csv
    first_name: str
    last_name: str
    email: str
    group: str
    joined_on: date
    consent: str


@dataclass
class ImportResult:
    # one row of a CSV file after the check: accepted or rejected
    first_name: str
    subscriber: Subscriber | None  # None when the row is rejected
    reason: str  # "" when the row is accepted


def import_signups(text: str) -> list[ImportResult]:
    # placeholder: the real code comes in the next commit
    return []


def read_subscribers(path: str) -> str:
    with open(path, encoding="utf-8") as file:
        text = file.read()
    return text


def parse_subscribers(text: str) -> list[Subscriber]:
    # the only place that cuts the CSV text into rows and columns
    subscribers: list[Subscriber] = []
    for line in text.splitlines():
        if line.strip():
            parts = line.split(",")
            if parts[0] != "first_name":  # skip the header row
                subscriber = Subscriber(
                    first_name=parts[0],
                    last_name=parts[1],
                    email=parts[2],
                    group=parts[3],
                    joined_on=date.fromisoformat(parts[4]),
                    consent=parts[5],
                )
                subscribers = subscribers + [subscriber]
    return subscribers


def count_emails(subscribers: list[Subscriber]) -> int:
    return len(subscribers)


def count_in_group(subscribers: list[Subscriber], group: str) -> int:
    count = 0
    for subscriber in subscribers:
        if subscriber.group == group:
            count = count + 1
    return count


def count_joined_since(subscribers: list[Subscriber], run_date: date, days: int) -> int:
    start = run_date - timedelta(days=days)
    count = 0
    for subscriber in subscribers:
        if start <= subscriber.joined_on and subscriber.joined_on <= run_date:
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
