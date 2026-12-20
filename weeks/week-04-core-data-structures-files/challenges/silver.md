<!-- CUSTOM -->
# Week 4 · Silver challenge

**Time:** 60 to 90 minutes. Independent build, checked by `pytest`.

## Task

Refactor an O(n²) duplicate finder into O(n) with sets and dicts, and build a sliding-window calculator for the best 7-day study stretch. Write `solution/fast.py`:

| Function | Behaviour |
| --- | --- |
| `find_duplicates(items)` | The items that appear more than once, in the order their **second** appearance happens, each listed once. Must be O(n). |
| `best_window(daily_minutes, k=7)` | `(start_index, total)` of the k consecutive days with the most minutes; earliest start wins ties. Raise `ValueError` if `k < 1` or `k > len(daily_minutes)`. O(n). |

In your journal, write the Big-O of the slow and fast versions and why.

## Done when

- [ ] `pytest tests/test_silver.py` passes, including the 200,000-item speed test.
