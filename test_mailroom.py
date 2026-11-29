# test_mailroom.py: tests for the functions in mailroom.py
# Run them with: uv run pytest
from datetime import date

from mailroom import read_subscribers, count_emails, count_in_group
from mailroom import count_joined_since, next_send, get_option

text = read_subscribers("data/subscribers.csv")

header = "first_name,last_name,email,group,joined_on,consent\n"


def test_read_subscribers_returns_text() -> None:
    assert isinstance(text, str)


def test_count_emails_counts_24_subscribers() -> None:
    assert count_emails(text) == 24


def test_count_in_group_daily_drinkers_is_8() -> None:
    assert count_in_group(text, "daily-drinkers") == 8


def test_count_in_group_tea_curious_is_8() -> None:
    assert count_in_group(text, "tea-curious") == 8


def test_count_in_group_gift_buyers_is_8() -> None:
    assert count_in_group(text, "gift-buyers") == 8


def test_count_emails_without_newline_at_end() -> None:
    assert count_emails("header\nAyesha\nTom") == 2


def test_count_emails_with_newline_at_end() -> None:
    assert count_emails("header\nAyesha\nTom\n") == 2


def test_count_joined_since_last_30_days_is_7() -> None:
    assert count_joined_since(text, date(2026, 11, 20), 30) == 7


def test_joined_exactly_30_days_ago_counts() -> None:
    one_on_edge = header + "Amara,Diallo,a@example.com,tea-curious,2026-10-21,form"
    assert count_joined_since(one_on_edge, date(2026, 11, 20), 30) == 1


def test_joined_31_days_ago_does_not_count() -> None:
    one_too_old = header + "Hiroshi,Tanaka,h@example.com,daily-drinkers,2026-10-20,form"
    assert count_joined_since(one_too_old, date(2026, 11, 20), 30) == 0


def test_next_send_from_november_20_is_december_7() -> None:
    assert next_send(date(2026, 11, 20)) == date(2026, 12, 7)


def test_next_send_from_december_7_is_january_4() -> None:
    assert next_send(date(2026, 12, 7)) == date(2027, 1, 4)


def test_get_option_finds_word_after_option() -> None:
    args = ["mailroom.py", "subscribers", "--since-days", "30"]
    assert get_option(args, "--since-days") == "30"


def test_get_option_missing_option_is_empty() -> None:
    args = ["mailroom.py", "subscribers", "--since-days", "30"]
    assert get_option(args, "--run-date") == ""


def test_get_option_option_at_end_is_empty() -> None:
    args = ["mailroom.py", "next-send", "--run-date"]
    assert get_option(args, "--run-date") == ""
