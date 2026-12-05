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


# the first line every subscribers CSV file must have
COLUMNS = "first_name,last_name,email,group,joined_on,consent"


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


def check_meaning(subscriber: Subscriber, row: int, run_date: date) -> list[Problem]:
    # checks the schema cannot make: they need the run date or our own rules
    problems: list[Problem] = []
    if subscriber.email.split("@")[1] != "example.com":
        problems = problems + [Problem(row, "email", "must be an @example.com address")]
    if subscriber.joined_on > run_date:
        problems = problems + [Problem(row, "joined_on", "is after the run date " + str(run_date))]
    return problems


def read_signups(text: str, run_date: date) -> SignupReport:
    # the only place that cuts the CSV text into rows and columns;
    # every row goes through the Subscriber model before any code uses it.
    # A bad row becomes a Problem; only wrong columns stop everything (ValueError).
    lines = text.splitlines()
    if len(lines) == 0 or lines[0].strip() != COLUMNS:
        raise ValueError("The first line of the file must be the columns " + COLUMNS + ".")
    subscribers: list[Subscriber] = []
    problems: list[Problem] = []
    row = 0
    for line in lines:
        row = row + 1
        if row > 1 and line.strip():
            parts = line.split(",")
            if len(parts) != 6:
                message = "has " + str(len(parts)) + " values, needs 6"
                problems = problems + [Problem(row, "columns", message)]
            else:
                values = {
                    "first_name": parts[0],
                    "last_name": parts[1],
                    "email": parts[2],
                    "group": parts[3],
                    "joined_on": parts[4],
                    "consent": parts[5],
                }
                try:
                    subscriber = Subscriber.model_validate(values)
                    found = check_meaning(subscriber, row, run_date)
                    if found:
                        problems = problems + found
                    else:
                        subscribers = subscribers + [subscriber]
                except ValidationError as error:
                    # error.errors() is a list with one dict per bad field
                    for detail in error.errors():
                        field = str(detail["loc"][0])
                        problems = problems + [Problem(row, field, detail["msg"])]
    return SignupReport(subscribers, problems)


def read_subscribers(path: str) -> str:
    # raises FileNotFoundError when there is no file at path
    with open(path, encoding="utf-8") as file:
        text = file.read()
    return text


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
