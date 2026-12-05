# test_mailroom.py: tests for the functions in the mailroom package (src/mailroom)
# Run them with: uv run pytest
from datetime import date

import pytest

from mailroom.subscribers import read_subscribers, count_emails, count_in_group
from mailroom.subscribers import count_joined_since, next_send, read_signups
from mailroom.commands import get_option
from mailroom.checks import check_subject, check_issue
from mailroom.issue import count_text, parse_issue

# the run date used to read every CSV text in these tests
reading_date = date(2026, 12, 5)

text = read_subscribers("data/subscribers.csv")
subscribers = read_signups(text, reading_date).subscribers

header = "first_name,last_name,email,group,joined_on,consent\n"


def test_read_subscribers_returns_text() -> None:
    assert isinstance(text, str)


def test_count_emails_counts_24_subscribers() -> None:
    assert count_emails(subscribers) == 24


def test_count_in_group_daily_drinkers_is_8() -> None:
    assert count_in_group(subscribers, "daily-drinkers") == 8


def test_count_in_group_tea_curious_is_8() -> None:
    assert count_in_group(subscribers, "tea-curious") == 8


def test_count_in_group_gift_buyers_is_8() -> None:
    assert count_in_group(subscribers, "gift-buyers") == 8


# two real rows, used by the two tests below
row_ayesha = "Ayesha,Khan,a@example.com,tea-curious,2026-09-14,form"
row_tom = "Tom,Becker,t@example.com,gift-buyers,2026-09-22,form"


def test_count_emails_without_newline_at_end() -> None:
    two = read_signups(header + row_ayesha + "\n" + row_tom, reading_date).subscribers
    assert count_emails(two) == 2


def test_count_emails_with_newline_at_end() -> None:
    two = read_signups(header + row_ayesha + "\n" + row_tom + "\n", reading_date).subscribers
    assert count_emails(two) == 2


def test_count_joined_since_last_30_days_is_7() -> None:
    assert count_joined_since(subscribers, date(2026, 11, 20), 30) == 7


def test_count_joined_since_run_date_as_text() -> None:
    run_date = date.fromisoformat("2026-11-20")
    assert count_joined_since(subscribers, run_date, 30) == 7


def test_joined_exactly_30_days_ago_counts() -> None:
    one_on_edge = header + "Amara,Diallo,a@example.com,tea-curious,2026-10-21,form"
    assert count_joined_since(read_signups(one_on_edge, reading_date).subscribers, date(2026, 11, 20), 30) == 1


def test_joined_31_days_ago_does_not_count() -> None:
    one_too_old = header + "Hiroshi,Tanaka,h@example.com,daily-drinkers,2026-10-20,form"
    assert count_joined_since(read_signups(one_too_old, reading_date).subscribers, date(2026, 11, 20), 30) == 0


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


def test_check_subject_good_subject_has_no_problems() -> None:
    issue = "Subject: The Steep Club opens Monday\nPreview: Tea."
    assert check_subject(parse_issue(issue)) == []


def test_check_subject_50_characters_has_no_problems() -> None:
    issue = "Subject: Your Steep Club box ships on Monday with new teas.\nPreview: Tea."
    assert check_subject(parse_issue(issue)) == []


def test_check_subject_51_characters_is_too_long() -> None:
    issue = "Subject: Your Steep Club box ships on Monday with fresh teas\nPreview: Tea."
    assert check_subject(parse_issue(issue)) == ["Subject is too long"]


def test_check_subject_empty_subject_is_empty() -> None:
    issue = "Subject: \nPreview: Tea."
    assert check_subject(parse_issue(issue)) == ["Subject is empty"]


def test_check_subject_only_spaces_is_empty() -> None:
    issue = "Subject:      \nPreview: Tea."
    assert check_subject(parse_issue(issue)) == ["Subject is empty"]


def test_check_subject_no_subject_line_is_missing() -> None:
    issue = "Preview: Tea.\n\nHi {{first_name}},"
    assert check_subject(parse_issue(issue)) == ["Subject is missing"]


# pieces of a small issue, joined with + in the tests below
top = "Subject: The Steep Club opens Monday\nPreview: Tea.\n\n"
greeting = "Hi {{first_name}},\n\n"
link = "[Join The Steep Club](https://kettlebird.example/steep-club)\n\n"
sign_off = "Steep well,\nThe Kettlebird Tea team\n\n"
footer = "You're getting this because you joined.\nUnsubscribe: {{unsubscribe_url}}\n"


def test_check_issue_issue_01_has_no_problems() -> None:
    with open("issues/issue-01.md", encoding="utf-8") as file:
        issue = file.read()
    assert check_issue(parse_issue(issue)) == []


def test_check_issue_preview_91_characters_is_too_long() -> None:
    long_top = (
        "Subject: The Steep Club opens Monday\n"
        + "Preview: Your monthly tea box, chosen by our blenders. "
        + "Founding members get the first box free today\n\n"
    )
    issue = long_top + greeting + link + sign_off + footer
    assert check_issue(parse_issue(issue)) == ["Preview is too long"]


def test_check_issue_no_first_name_is_missing_greeting() -> None:
    issue = top + "Hi there,\n\n" + link + sign_off + footer
    assert check_issue(parse_issue(issue)) == ["Greeting is missing"]


def test_check_issue_two_links_is_one_problem() -> None:
    second_link = "[Read more](http://kettlebird.example/blog)\n\n"
    issue = top + greeting + link + second_link + sign_off + footer
    assert check_issue(parse_issue(issue)) == ["Must have exactly one link"]


def test_check_issue_no_link_is_one_problem() -> None:
    issue = top + greeting + sign_off + footer
    assert check_issue(parse_issue(issue)) == ["Must have exactly one link"]


def test_check_issue_no_footer_and_no_greeting_is_two_problems() -> None:
    issue = top + "Hi there,\n\n" + link + sign_off
    assert check_issue(parse_issue(issue)) == ["Greeting is missing", "Footer is missing"]


def test_issue_01_has_one_link_to_steep_club() -> None:
    with open("issues/issue-01.md", encoding="utf-8") as file:
        issue = parse_issue(file.read())
    assert issue.links == ["https://kettlebird.example/steep-club"]


def test_personalize_puts_first_name_where_placeholder_was() -> None:
    with open("issues/issue-01.md", encoding="utf-8") as file:
        issue = parse_issue(file.read())
    personal = issue.personalize("Ayesha")
    assert count_text(personal, "Hi Ayesha,") == 1
    assert count_text(personal, "{{first_name}}") == 0


def test_personalize_leaves_unsubscribe_url_as_it_is() -> None:
    with open("issues/issue-01.md", encoding="utf-8") as file:
        issue = parse_issue(file.read())
    personal = issue.personalize("Ayesha")
    assert count_text(personal, "Unsubscribe: {{unsubscribe_url}}") == 1


# data/new-signups.csv: 8 rows, 2 good subscribers and 6 problems
# (the header is row 1, so Maria is row 2 and Ines is row 9)
signups = read_signups(read_subscribers("data/new-signups.csv"), reading_date)


def test_new_signups_has_2_good_subscribers_maria_and_ines() -> None:
    names = [subscriber.first_name for subscriber in signups.subscribers]
    assert names == ["Maria", "Ines"]


def test_new_signups_has_6_problems() -> None:
    assert len(signups.problems) == 6


def test_new_signups_problems_name_their_rows() -> None:
    rows = [problem.row for problem in signups.problems]
    assert rows == [3, 4, 5, 6, 7, 8]


def test_new_signups_problems_name_their_fields() -> None:
    fields = [problem.field for problem in signups.problems]
    assert fields == ["email", "consent", "group", "joined_on", "email", "joined_on"]


def test_email_outside_example_com_is_a_problem() -> None:
    one = header + "Sara,Ali,sara.ali@gmail.com,gift-buyers,2026-11-06,form"
    assert len(read_signups(one, reading_date).problems) == 1


def test_joined_on_the_run_date_is_not_a_problem() -> None:
    one = header + "Ines,Costa,i@example.com,daily-drinkers,2026-12-05,form"
    assert len(read_signups(one, reading_date).problems) == 0


def test_joined_the_day_after_the_run_date_is_a_problem() -> None:
    one = header + "Tom,Lee,t@example.com,daily-drinkers,2026-12-06,form"
    assert len(read_signups(one, reading_date).problems) == 1


def test_row_with_too_few_values_is_a_problem() -> None:
    one = header + "Ayesha,Khan,a@example.com"
    assert len(read_signups(one, reading_date).problems) == 1


def test_wrong_columns_raise_value_error() -> None:
    with pytest.raises(ValueError):
        read_signups("name,email\nAyesha,a@example.com\n", reading_date)


def test_empty_text_raises_value_error() -> None:
    with pytest.raises(ValueError):
        read_signups("", reading_date)
