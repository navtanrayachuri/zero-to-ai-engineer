<!-- CUSTOM -->
# Week 3 · Silver challenge

**Time:** 60 to 90 minutes. Independent build, checked by `pytest`.

## Task

Build a command-line Pomodoro and study-session timer that validates input and calculates study streaks. Put the logic in `solution/study_timer.py`:

| Function | Behaviour |
| --- | --- |
| `parse_minutes(text)` | `"25"` → `25`. Strips spaces. Raises `ValueError` if it is not a whole number from 1 to 180. |
| `pomodoro_plan(total_minutes, work=25, rest=5)` | A list of `("work", m)` and `("rest", m)` blocks that adds up to `total_minutes`. Start with work and never end on rest. If the minutes left after a work block are `rest` or fewer, add them to that work block instead. Example: 40 gives work 25, rest 5, work 10; 30 gives one work block of 30. |
| `current_streak(days, today)` | Days in a row, ending today or yesterday, that appear in `days` (a list of `datetime.date`, may have duplicates). |
| `longest_streak(days)` | The longest run of consecutive dates. |

Then add a `main()` that asks for minutes with `input()`, prints the plan, counts down with `time.sleep` (use a `--fast` flag to skip waiting), and appends today's date to `study_log.txt`.

## Done when

- [ ] `pytest tests/test_silver.py` passes.
- [ ] Your journal explains one bug you hit and how the debugger helped.
