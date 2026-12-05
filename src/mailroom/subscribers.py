# subscribers.py: reading subscribers, counting them, and send dates.
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Literal

from pydantic import BaseModel, EmailStr, Field, ValidationError


class Subscriber(BaseModel):
    # one row of a subscribers CSV file, checked by Pydantic
    first_name: str
    last_name: str
    email: EmailStr
    group: Literal["daily-drinkers", "tea-curious", "gift-buyers"]
    joined_on: date
    consent: str = Field(min_length=1)


@dataclass
class ImportResult:
    # one row of a CSV file after the check: accepted or rejected
    first_name: str
    subscriber: Subscriber | None  # None when the row is rejected
    reason: str  # "" when the row is accepted


def import_signups(text: str) -> list[ImportResult]:
    # the only place that cuts the CSV text into rows and columns;
    # every row goes through the Subscriber model before any code uses it
    results: list[ImportResult] = []
    for line in text.splitlines():
        if line.strip():
            parts = line.split(",")
            if parts[0] != "first_name":  # skip the header row
                row = {
                    "first_name": parts[0],
                    "last_name": parts[1],
                    "email": parts[2],
                    "group": parts[3],
                    "joined_on": parts[4],
                    "consent": parts[5],
                }
                try:
                    subscriber = Subscriber.model_validate(row)
                    result = ImportResult(parts[0], subscriber, "")
                except ValidationError as error:
                    result = ImportResult(parts[0], None, str(error))
                results = results + [result]
    return results


@dataclass
class Problem:
    # one thing wrong in a CSV file: which row (the header is row 1), which field, and why
    row: int
    field: str
    message: str


@dataclass
class SignupReport:
    # the result of reading a CSV file: the good subscribers and every problem
    subscribers: list[Subscriber]
    problems: list[Problem]


def read_signups(text: str, run_date: date) -> SignupReport:
    # placeholder: the real version comes in the next commit
    return SignupReport([], [])


def read_subscribers(path: str) -> str:
    with open(path, encoding="utf-8") as file:
        text = file.read()
    return text


def parse_subscribers(text: str) -> list[Subscriber]:
    # only the rows that the Subscriber model accepted
    subscribers: list[Subscriber] = []
    for result in import_signups(text):
        if result.subscriber:
            subscribers = subscribers + [result.subscriber]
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
