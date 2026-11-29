# check.py: tests for the functions in mailroom.py
from datetime import date

from mailroom import read_subscribers, count_emails, count_in_group
from mailroom import count_joined_since, next_send, get_option

text = read_subscribers("data/subscribers.csv")

assert isinstance(text, str)

assert count_emails(text) == 24
assert count_in_group(text, "daily-drinkers") == 8
assert count_in_group(text, "tea-curious") == 8
assert count_in_group(text, "gift-buyers") == 8

# count_emails must give the same answer with or without a newline at the end
assert count_emails("header\nAyesha\nTom") == 2
assert count_emails("header\nAyesha\nTom\n") == 2

# joined in the last 30 days, counted from the run date 2026-11-20
assert count_joined_since(text, date(2026, 11, 20), 30) == 7

# the edge: 2026-10-21 is exactly 30 days back, so it counts; 2026-10-20 does not
header = "first_name,last_name,email,group,joined_on,consent\n"
one_on_edge = header + "Amara,Diallo,a@example.com,tea-curious,2026-10-21,form"
one_too_old = header + "Hiroshi,Tanaka,h@example.com,daily-drinkers,2026-10-20,form"
assert count_joined_since(one_on_edge, date(2026, 11, 20), 30) == 1
assert count_joined_since(one_too_old, date(2026, 11, 20), 30) == 0

# the next send is the first Monday of the next month
assert next_send(date(2026, 11, 20)) == date(2026, 12, 7)
assert next_send(date(2026, 12, 7)) == date(2027, 1, 4)

# get_option finds the word after an option, or "" when it is missing
args = ["mailroom.py", "subscribers", "--since-days", "30"]
assert get_option(args, "--since-days") == "30"
assert get_option(args, "--run-date") == ""
assert get_option(["mailroom.py", "next-send", "--run-date"], "--run-date") == ""

print("All checks passed")
