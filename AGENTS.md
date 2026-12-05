# AGENTS.md — Mailroom

My language is: **Python**

## What this project is

**Mailroom** is a learning project. I am learning programming fundamentals by
building it, following *The AI Agent Factory*, Part III, Chapter 13:
"Programming Fundamentals in the AI Era"
(https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/overview/).

The idea: a program that sorts incoming mail (letters, parcels, invoices) into
the right trays by rules, the way a mail clerk does.
<!-- TODO: write the exact features here as we decide them. -->

The code matters less than what I learn. I must be able to **read and explain
every line** in this repo.

## Where I am in the course

I have finished lessons **13.1 to 14.6**. Use only these concepts:

| Lesson | Concepts I know |
|---|---|
| 13.1 You read, the agent writes | values, strings, lists, variables, indexing from 0, `print()` |
| 13.2 The workbench | `uv run python file.py`, type labels (`cents: int`), Pyright in strict mode, tracebacks, basic git |
| 13.3 Values, types, variables | `str`, `int`, `float`, `bool`, `None`; `int("...")` conversion; `TypeError`, `ValueError`; money in whole cents, never `float` |
| 13.4 Decisions and repetition | `if` / `elif` / `else`, `==`, `<`, `<=`, `>`, `>=`, `for` loops, filtering with `if` inside a loop, list comprehensions |
| 13.5 Two conditions, empty values, while | `and`, `or`, `not`; truthy and falsy values (`""`, `None`, `0`); the `x = x or default` fallback and its 0 trap; `while` loops that update their condition |
| 13.6 Functions | `def`, parameters, arguments, return values, type hints on every signature, pure functions, `assert` as a simple test |
| 13.7 Lists and dictionaries | `list[...]`, `dict[str, ...]`, `len()`, key lookup, `KeyError`, `IndexError`, `.get(key, default)`, records as dicts, `sorted()` with `key=` and `reverse=True`, `lambda` used only as a sort key |
| 13.8 Text from a file | `with open(path, encoding="utf-8") as file:`, `for line in file:`, `file.read()`; `Path("...").read_text(encoding="utf-8")` from `pathlib`; `\n` is one newline character; `.strip()` (removes whitespace from both ends only, including the invisible `\r`; `"   ".strip()` is `""`, which is falsy); `.split(",")` (empty piece `''` at a cut at the start or end); `.splitlines()` (no empty piece at the end, handles `\r\n`); string slicing `text[0:10]` |
| 13.9 Dates | `from datetime import date, timedelta`; `date.fromisoformat("2026-11-20")` turns text into a date; `date(2026, 12, 1)` builds one; dates compare with `<`, `>=`; `run_date - timedelta(days=30)`; `.year`, `.month`, `.day`; `.weekday()` (Monday is `0`); `date.today()`; `type(value)`; `date` is a calendar day, `datetime` also has a time of day |
| 13.10 Reading an error | read a traceback from the bottom up; what causes `KeyError` (missing dict key), `ValueError` (`int("1,250.00")`), `IndexError` (index past the end) |
| 13.11 Tests first: the TDG loop | pytest: `uv run pytest` finds files named `test_*.py` and runs every function whose name starts with `test_`, with no call needed; one test per behavior, named for that behavior; each test runs on its own; `.` = pass, `F` = fail; a failing `assert` shows the real value; `with pytest.raises(ValueError):` checks that an error is raised; write the tests first, then the code; never change a test to make it pass (`git diff`) |
| 13.12 Judgment | check the edge case exactly at a limit (`>=` vs `>`); `int("")` raises `ValueError`; read the rule line before the code |
| 13.13 How today's tools realize it | agent tool permissions, sandboxing, plan mode, review commands; `uv add` and `uvx` |
| 14.1 Modules and packages | a module is one `.py` file, a package is a folder of modules; any top-level name in a file can be imported: `from tools import double` (file name without `.py`; import runs the whole file); the guard `if __name__ == "__main__":` (code under it runs only when you run that file yourself); standard-library modules such as `datetime` come with Python; `pyproject.toml`, `uv.lock`, `uv sync` |
| 14.2 Types you write down | `@dataclass` as a record type; `@dataclass(frozen=True)` makes it unchangeable; `str \| None`; literal types (`Literal[...]`); `cast(...)` to tell the type checker what a value is |
| 14.3 Classes and objects | a class with fields and methods; `self` is the object; a `_` prefix marks a field as private; composition (a field whose type is another class); inheritance `class InvoiceBook(VendorDirectory)` (shown as the thing to avoid) |
| 14.4 Data models and schemas | Pydantic: a model class whose fields are the rules; `model_validate(...)` checks one record; a bad record raises `ValidationError`; the model is the type of a checked record |
| 14.5 What a schema holds | Pydantic converts by default (`"482500"` becomes `482500`, and text with spaces around it is accepted), but refuses non-numbers and blanks; a schema checks shape, not meaning: checks across records (does this vendor exist?) are code written after the schema |
| 14.6 Errors as design | `raise` an error; `try` / `except ValidationError` (or `ValueError`); a bare `except:` that catches everything is a mistake; `pass` does nothing; failure means an exit code other than 0, usually 1 |
| Extra (taught early, 14.1) | dotted import from a package: `from mailroom.subscribers import count_emails` (folder `mailroom`, file `subscribers.py`, function `count_emails`); `__init__.py` marks a folder as a package; the code lives in `src/mailroom/`; `[project.scripts]` in `pyproject.toml` makes `uv run mailroom` call `main()` in `commands.py` |
| Extra (taught early, from 14.2) | `from dataclasses import dataclass`; `@dataclass class Subscriber:` with field lines like `first_name: str`; `Subscriber("Ayesha", "tea-curious")` makes one object, values go to fields by order (both `str`, so a swap gives no error), or by name: `Subscriber(first_name="Ayesha", ...)`; `ayesha.first_name` reads a field; a method is a `def` inside the class, `self` is the object it is called on, `note.shout()`; a method that returns new text leaves `self.text` unchanged |
| Extra (taught early) | `str \| None` means text or `None`; `print("")` prints an empty line, `print(None)` prints `None`; `None` = missing, `""` = empty; `text.replace(old, new)` returns new text with every `old` swapped for `new`, and leaves `text` unchanged |
| Extra (taught early) | `isinstance(value, type)` returns `True` / `False` |
| Extra (taught early) | `import sys`; `sys.argv` is a list of strings: `[0]` is the file name, `[1]` is the first word typed after it; check `len(sys.argv)` before reading `sys.argv[1]` (else `IndexError`) |
| Extra (taught early) | `sys.exit(0)` stops the program and reports success; `sys.exit(1)` (any number not 0) reports failure; see it with `$LASTEXITCODE` in PowerShell or `$?` in Git Bash |
| Extra (taught early) | Pydantic, an outside package (`uv add "pydantic[email]"`): `class Subscriber(BaseModel):` with field lines; `Subscriber.model_validate(row)` is Pydantic's method, called on the class with a dict, returns a new object and turns text like `"2026-11-02"` into a real `date`; a bad value raises `ValidationError` naming the field and the bad value |
| Extra (taught early) | `try:` / `except ValidationError as error:`: when a line inside `try` raises that error, the rest of `try` is skipped and `except` runs; the program goes on instead of crashing; `print(error)` shows the message without a traceback |
| Extra (taught early) | `from typing import Literal`; `group: Literal["daily-drinkers", "tea-curious", "gift-buyers"]` accepts only those exact texts (`"Gift Buyers"` and `"gift-buyers "` are rejected); `email: EmailStr` must look like an email address (needs an `@`; `""` is rejected); `consent: str = Field(min_length=1)` must be at least 1 character (`""` is rejected, `" "` is accepted) |
| Extra (taught early) | `except FileNotFoundError:` catches the error `open()` raises when there is no file at that path; when nothing in `try` raises, `except` is skipped; one `try` can have several `except` parts, one per error; exit code 2 means "could not even start" (no file, wrong columns), 1 means "read it, found problems"; `print(text)` adds its own `\n`, so text that already ends in `\n` prints an empty line after it |
| Extra (taught early) | `error.errors()` is a method on a Pydantic `ValidationError`: it returns a list with one dict per bad field (two bad fields give `len(...) == 2`); `detail["loc"][0]` is the field name (`loc` looks like `('email',)`, read it with `[0]` like a list); `detail["msg"]` is the reason |

**Not covered yet:** the rest of Chapter 14 (14.7 onward: talking to
services); async; imports beyond the standard ones a lesson shows.

When I finish more lessons I will update this table. Do not assume anything
past it.

## Rule 1: teach before you use anything new

If a task needs a concept that is **not** in the table above:

1. **Stop** before writing the code.
2. Tell me the concept's name and why we need it.
3. **Teach it first** with a short example, using PRIMM (below).
4. Only use it once I say I understand it. Then add it to the table.

Never slip in a new idea "just this once". If there is a simpler way that uses
only what I know, use that way and tell me.

## Rule 2: we work with PRIMM

Every new piece of code goes through these five steps:

1. **Predict** — show me the code and ask what it will do. **Don't run it yet.
   Don't explain it yet.** Wait for my written prediction.
2. **Run** — run it (`uv run python <file>`) and show me the real output.
3. **Investigate** — compare my prediction with the output. Ask me questions
   about *why*. Explain a line only when I ask, or after I have tried.
4. **Modify** — give me one small change to make (or to describe to you). I
   predict again, then we run again.
5. **Make** — I describe a new feature in plain words. You build it, then I
   check it by reading and running it.

Keep each step small. One idea at a time. Predict before run, every time.

## Rule 3: how to work in this repo

- **Ask before you act.** Say what you will change and wait for my yes. Do not
  change files I did not ask about.
- Keep code short and plain. Use clear names. No clever tricks.
- **One module per job.** Each file in `src/mailroom/` does one job:
  `subscribers.py` (subscribers and dates), `issue.py` (the issue text),
  `checks.py` (the checks), `commands.py` (the command line).
- **Pass `Subscriber` and `Issue` objects around, never raw rows or raw text.**
  The CSV text is cut up only in `read_signups`, and the issue text only
  in `parse_issue`. Every other function takes the objects.
- **Data from outside goes through the model before any code uses it.** Every
  row from a CSV file goes through `Subscriber.model_validate` first; a row the
  model rejects is reported with its reason and never used.
- **Report every problem with its row.** Reading data never stops at the first
  bad row: it returns the good records and every problem, each with its row
  (the header is row 1), its field and its reason. A command prints all the
  problems and exits with 1.
- **No traceback for a user's mistake.** A missing file or wrong columns stop
  the program with one plain sentence and exit code 2. A traceback means a bug
  in our code, never a mistake by the person running it.
- **Only the commands module prints.** Every other module returns values;
  `print()` and `sys.exit()` belong in `commands.py` only.
- Put a **type label on every function parameter and return value**.
- Money is always whole **cents** as `int`, never `float`.
- **Never read today's date inside the logic.** Functions take a `run_date: date`
  parameter. Only the command line (`main()` in `commands.py`) may call
  `date.today()`, and only when `--run-date` is not typed.
- Write small **pure functions** and check them with **pytest tests** in
  `test_mailroom.py`: one `test_...` function per behavior, named for the
  behavior it checks, each with a `-> None` return label.
- **I decide the test cases and their answers.** Never change an expected
  answer to make a test pass. If you think an answer is wrong, stop and tell me.
- **Tests first means two commits.** First commit the new tests with a
  placeholder function, and show them failing. Then commit the real function,
  and show them passing. Never put new tests and their real code in one commit.
- After a change, run the checks:
  - `uv run pytest` — every test must pass.
  - `uv run mailroom` — does it run?
  - `uv run pyright` — strict type check must show `0 errors`.
- Commit at the end of each step with a short message that says what we did.
  Tell me the git commands you run.

## Project layout

```
mailroom/
├── AGENTS.md        rules for AI agents (this file)
├── CLAUDE.md        imports this file for Claude Code
├── README.md        short project description
├── src/mailroom/    the mailroom package, one module per job
│   ├── __init__.py    marks the folder as a package
│   ├── subscribers.py Subscriber (Pydantic model), read_signups (Problem, SignupReport), counts and dates
│   ├── issue.py       Issue (with personalize), parse_issue, find_links, count_text
│   ├── checks.py      the checks from docs/email-rules.md, each takes an Issue
│   └── commands.py    the command line (main), the only module that prints
├── test_mailroom.py pytest tests for the mailroom package
├── data/            sample data (subscribers.csv)
├── pyproject.toml   project settings (uv, Pyright strict)
├── uv.lock          exact package versions (do not edit by hand)
└── .python-version  Python 3.14
```

## Commands

```
uv run mailroom          # run the program (try: subscribers, next-send, check FILE, import FILE)
uv run pytest            # run the tests
uv run pyright           # type check (strict)
uv sync                  # install or update packages from uv.lock
```
