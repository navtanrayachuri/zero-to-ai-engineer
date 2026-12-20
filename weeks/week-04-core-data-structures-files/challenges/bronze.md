<!-- CUSTOM -->
# Week 4 · Bronze challenge

**Time:** about 30 minutes. Guided warm-up, checked by `pytest`.

## Task

Parse a CSV of study logs with `pathlib` and summarize total minutes per subject into a JSON report. Write `solution/summarize.py`:

```python
import csv, json
from pathlib import Path

def summarize(csv_path: Path) -> dict[str, int]:
    """Columns: date,subject,minutes. Skip rows whose minutes are not a whole number."""
    totals = {}
    with Path(csv_path).open(newline="") as f:
        for row in csv.____(f):              # hint: reads each row as a dict
            ...
    return totals

def write_report(csv_path: Path, json_path: Path) -> None:
    Path(json_path).write_text(json.dumps(summarize(csv_path), indent=2, sort_keys=True))
```

## Done when

- [ ] `pytest tests/test_bronze.py` passes.
