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

I have finished lessons **13.1 to 13.7**. Use only these concepts:

| Lesson | Concepts I know |
|---|---|
| 13.1 You read, the agent writes | values, strings, lists, variables, indexing from 0, `print()` |
| 13.2 The workbench | `uv run python file.py`, type labels (`cents: int`), Pyright in strict mode, tracebacks, basic git |
| 13.3 Values, types, variables | `str`, `int`, `float`, `bool`, `None`; `int("...")` conversion; `TypeError`, `ValueError`; money in whole cents, never `float` |
| 13.4 Decisions and repetition | `if` / `elif` / `else`, `==`, `<`, `<=`, `>`, `>=`, `for` loops, filtering with `if` inside a loop, list comprehensions |
| 13.5 Two conditions, empty values, while | `and`, `or`, `not`; truthy and falsy values (`""`, `None`, `0`); the `x = x or default` fallback and its 0 trap; `while` loops that update their condition |
| 13.6 Functions | `def`, parameters, arguments, return values, type hints on every signature, pure functions, `assert` as a simple test |
| 13.7 Lists and dictionaries | `list[...]`, `dict[str, ...]`, `len()`, key lookup, `KeyError`, `IndexError`, `.get(key, default)`, records as dicts, `sorted()` with `key=` and `reverse=True`, `lambda` used only as a sort key |
| Extra (taught early) | `isinstance(value, type)` returns `True` / `False`; `assert` tests written before the code (preview of 13.11) |
| Extra (taught early, from 13.8) | `with open(path, encoding="utf-8") as file:`, `for line in file:`, `file.read()`; `\n` is one newline character; `.strip()` (removes whitespace from both ends only; `"   ".strip()` is `""`, which is falsy); `.split(",")` (empty piece `''` at a cut at the start or end); `.splitlines()` (no empty piece at the end, handles `\r\n`); string slicing `text[0:10]` |
| Extra (taught early) | `import sys`; `sys.argv` is a list of strings: `[0]` is the file name, `[1]` is the first word typed after it; check `len(sys.argv)` before reading `sys.argv[1]` (else `IndexError`) |
| Extra (taught early) | `sys.exit(0)` stops the program and reports success; `sys.exit(1)` (any number not 0) reports failure; see it with `$LASTEXITCODE` in PowerShell or `$?` in Git Bash |
| Extra (taught early) | importing your own file: `from tools import double` (file name without `.py`; import runs the whole file); the guard `if __name__ == "__main__":` (code under it runs only when you run that file yourself, not when it is imported) |
| Extra (taught early, from 13.9) | `from datetime import date, timedelta`; `date.fromisoformat("2026-11-20")` turns text into a date; `date(2026, 12, 1)` builds one; dates compare with `<`, `>=`; `run_date - timedelta(days=30)`; `.year`, `.month`, `.day`; `.weekday()` (Monday is `0`); `date.today()`; `type(value)` |
| Extra (taught early, from 13.11) | pytest: `uv run pytest` finds files named `test_*.py` and runs every function whose name starts with `test_`, with no call needed; one test per behavior, named for that behavior; each test runs on its own, so one failure does not stop the others; `.` = pass, `F` = fail; a failing `assert` shows the real value (`assert 4 == 5`) |

**Not covered yet:** reading files (13.8), dates (13.9), reading errors in
depth (13.10), the test-first / TDG loop (13.11), classes and objects,
async, imports beyond the standard ones a lesson shows, `try` / `except`,
modules and packages.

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
- Put a **type label on every function parameter and return value**.
- Money is always whole **cents** as `int`, never `float`.
- **Never read today's date inside the logic.** Functions take a `run_date: date`
  parameter. Only the command line (under `if __name__ == "__main__":`) may call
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
  - `uv run python main.py` — does it run?
  - `uv run pyright` — strict type check must show `0 errors`.
- Commit at the end of each step with a short message that says what we did.
  Tell me the git commands you run.

## Project layout

```
mailroom/
├── AGENTS.md        rules for AI agents (this file)
├── CLAUDE.md        imports this file for Claude Code
├── README.md        short project description
├── main.py          the program
├── mailroom.py      the mailroom functions and command line
├── test_mailroom.py pytest tests for mailroom.py
├── data/            sample data (subscribers.csv)
├── pyproject.toml   project settings (uv, Pyright strict)
├── uv.lock          exact package versions (do not edit by hand)
└── .python-version  Python 3.14
```

## Commands

```
uv run python main.py    # run the program
uv run pytest            # run the tests
uv run pyright           # type check (strict)
uv sync                  # install or update packages from uv.lock
```
