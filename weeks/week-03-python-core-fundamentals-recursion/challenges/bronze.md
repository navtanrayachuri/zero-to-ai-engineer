<!-- CUSTOM -->
# Week 3 · Bronze challenge

**Time:** about 30 minutes. Guided warm-up, checked by `pytest`.

## Task

Implement unit converters and a quiz grader in `solution/bronze.py` so that the 10 assertions in `tests/test_bronze.py` pass.

```python
def km_to_miles(km: float) -> float:
    """1 km = 0.621371 miles. Round to 2 decimals."""
    return round(km * ____, 2)

def c_to_f(celsius: float) -> float:
    """F = C * 9/5 + 32"""
    return ____

def minutes_to_hours(minutes: int) -> str:
    """135 -> '2h 15m'. Hint: // and %"""
    return f"{minutes // 60}h {____}m"

def quiz_grade(correct: int, total: int) -> str:
    """Percent >= 90: 'A', >= 80: 'B', >= 70: 'C', else 'F'. total == 0 -> 'F'."""
    ...
```

## Done when

- [ ] `pytest tests/test_bronze.py` shows 10 passed.
