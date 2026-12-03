# commands.py: the command line. The only module that prints.
# Run it:  uv run mailroom subscribers
#          uv run mailroom check issues/issue-01.md
#          uv run mailroom import data/new-signups.csv
import sys
from datetime import date

from mailroom.subscribers import read_subscribers, count_emails, count_in_group
from mailroom.subscribers import count_joined_since, next_send, parse_subscribers
from mailroom.subscribers import import_signups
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


def main() -> None:
    # "uv run mailroom" calls this function
    # the only place that reads today's date
    run_date_text = get_option(sys.argv, "--run-date")
    if run_date_text:
        run_date = date.fromisoformat(run_date_text)
    else:
        run_date = date.today()

    if len(sys.argv) < 2:
        print("Please type a command, for example: subscribers")
    elif sys.argv[1] == "subscribers":
        subscribers = parse_subscribers(read_subscribers("data/subscribers.csv"))
        since_days_text = get_option(sys.argv, "--since-days")
        if since_days_text:
            days = int(since_days_text)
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
            issue = parse_issue(file.read())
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
        for result in import_signups(read_subscribers(sys.argv[2])):
            if result.subscriber:
                print("accepted", result.first_name)
            else:
                print("rejected", result.first_name)
                print(result.reason)
    else:
        print("Unknown command")
