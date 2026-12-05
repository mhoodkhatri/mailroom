# commands.py: the command line. The only module that prints.
# Run it:  uv run mailroom subscribers
#          uv run mailroom check issues/issue-01.md
#          uv run mailroom import data/new-signups.csv
import sys
from datetime import date

from mailroom.subscribers import read_subscribers, count_emails, count_in_group
from mailroom.subscribers import count_joined_since, next_send, read_signups
from mailroom.subscribers import SignupReport
from mailroom.checks import check_issue
from mailroom.issue import parse_issue


def get_option(args: list[str], name: str) -> str:
    # the word typed after name, for example "30" after "--since-days"
    i = 0
    while i < len(args) - 1:
        if args[i] == name:
            return args[i + 1]
        i = i + 1
    return ""


def load_signups(path: str, run_date: date) -> SignupReport:
    # reads a subscribers CSV file; a missing file or wrong columns stop the
    # program with one plain sentence and exit code 2 (no traceback)
    try:
        return read_signups(read_subscribers(path), run_date)
    except FileNotFoundError:
        print("There is no file called " + path + ".")
        sys.exit(2)
    except ValueError as error:
        print(error)
        sys.exit(2)


def print_problems(report: SignupReport) -> None:
    # prints every problem with its row and field; exits with 1 if there was any
    for problem in report.problems:
        print("row " + str(problem.row) + ", " + problem.field + ": " + problem.message)
    if report.problems:
        sys.exit(1)


def main() -> None:
    # "uv run mailroom" calls this function
    # the only place that reads today's date
    run_date_text = get_option(sys.argv, "--run-date")
    if run_date_text:
        try:
            run_date = date.fromisoformat(run_date_text)
        except ValueError:
            print("The run date must look like 2026-12-05, not " + run_date_text + ".")
            sys.exit(2)
    else:
        run_date = date.today()

    if len(sys.argv) < 2:
        print("Please type a command, for example: subscribers")
    elif sys.argv[1] == "subscribers":
        report = load_signups("data/subscribers.csv", run_date)
        subscribers = report.subscribers
        since_days_text = get_option(sys.argv, "--since-days")
        if since_days_text:
            try:
                days = int(since_days_text)
            except ValueError:
                print("--since-days needs a whole number, like 30, not " + since_days_text + ".")
                sys.exit(2)
            print("Run date:")
            print(run_date)
            print("Days back:")
            print(days)
            print("Joined:")
            print(count_joined_since(subscribers, run_date, days))
        else:
            print("Total emails:")
            print(count_emails(subscribers))
            for group in ["daily-drinkers", "tea-curious", "gift-buyers"]:
                print(group)
                print(count_in_group(subscribers, group))
        print_problems(report)
    elif sys.argv[1] == "next-send":
        print("Run date:")
        print(run_date)
        print("Next send:")
        print(next_send(run_date))
    elif sys.argv[1] == "check":
        if len(sys.argv) < 3:
            print("Please type an issue file, for example: issues/issue-01.md")
            sys.exit(1)
        try:
            with open(sys.argv[2], encoding="utf-8") as file:
                issue = parse_issue(file.read())
        except FileNotFoundError:
            print("There is no file called " + sys.argv[2] + ".")
            sys.exit(2)
        problems = check_issue(issue)
        if problems:
            for problem in problems:
                print(problem)
            sys.exit(1)
        print("OK")
        sys.exit(0)
    elif sys.argv[1] == "import":
        if len(sys.argv) < 3:
            print("Please type a CSV file, for example: data/new-signups.csv")
            sys.exit(1)
        report = load_signups(sys.argv[2], run_date)
        for subscriber in report.subscribers:
            print("accepted " + subscriber.first_name)
        print_problems(report)
    else:
        print("Unknown command")
