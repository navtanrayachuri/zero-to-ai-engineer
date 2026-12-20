"""Week 4 lesson: core data structures, files and Big-O.

Run it:   python lesson.py
"""
import csv
import json
import tempfile
import time
from collections import deque
from pathlib import Path

# 1. The four workhorses -------------------------------------------------------
subjects = ["math", "physics", "python"]          # list: ordered, growable array
point = (3, 4)                                    # tuple: fixed
minutes = {"math": 120, "python": 90}             # dict: hash table, key -> value
seen = {"math", "physics"}                        # set: hash table of keys only

stack = []                                        # stack: last in, first out
stack.append("open file"); stack.append("read line")
print("stack pop  ->", stack.pop())               # 'read line'

queue = deque(["card 1", "card 2"])               # queue: first in, first out
queue.append("card 3")
print("queue pop  ->", queue.popleft())           # 'card 1' in O(1); list.pop(0) is O(n)

# 2. Big-O you can feel -----------------------------------------------------------
n = 200_000
as_list = list(range(n))
as_set = set(as_list)
target = n - 1                                    # worst case for the list

t = time.perf_counter(); _ = target in as_list; list_ms = (time.perf_counter() - t) * 1000
t = time.perf_counter(); _ = target in as_set;  set_ms = (time.perf_counter() - t) * 1000
print(f"\n'in' on a list of {n:,}: {list_ms:.3f} ms  (O(n): checks items one by one)")
print(f"'in' on a set  of {n:,}: {set_ms:.4f} ms  (O(1): jumps to one hash bucket)")

# 3. O(n^2) vs O(n): finding duplicates ----------------------------------------------
def has_duplicates_slow(items):          # compares every pair: n*(n-1)/2 checks
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False

def has_duplicates_fast(items):          # one pass with a set
    seen = set()
    for x in items:
        if x in seen:
            return True
        seen.add(x)
    return False

data = list(range(3000))
for fn in (has_duplicates_slow, has_duplicates_fast):
    t = time.perf_counter(); fn(data); ms = (time.perf_counter() - t) * 1000
    print(f"{fn.__name__:22} on 3,000 items: {ms:8.2f} ms")

# 4. Two pointers: is it a palindrome? --------------------------------------------------
def is_palindrome(text):
    s = [c.lower() for c in text if c.isalnum()]
    left, right = 0, len(s) - 1
    while left < right:                   # walk inwards from both ends
        if s[left] != s[right]:
            return False
        left, right = left + 1, right - 1
    return True

print("\nNever odd or even ->", is_palindrome("Never odd or even"))

# 5. Sliding window: best 3-day total ---------------------------------------------------
daily = [30, 0, 45, 60, 20, 90, 10]
k = 3
window = sum(daily[:k]); best = window; best_start = 0
for i in range(k, len(daily)):
    window += daily[i] - daily[i - k]     # add the day entering, drop the day leaving
    if window > best:
        best, best_start = window, i - k + 1
print(f"Best {k}-day stretch starts on day {best_start} with {best} minutes")

# 6. Files with pathlib, CSV in, JSON out, errors handled -------------------------------
folder = Path(tempfile.mkdtemp())
log = folder / "study_log.csv"
log.write_text("date,subject,minutes\n2027-01-04,math,30\n2027-01-04,python,45\n2027-01-05,math,oops\n")

totals = {}
with log.open(newline="") as f:
    for row in csv.DictReader(f):
        try:
            totals[row["subject"]] = totals.get(row["subject"], 0) + int(row["minutes"])
        except ValueError:
            print("Skipping bad row:", row)      # separate I/O problems from core logic
report = folder / "report.json"
report.write_text(json.dumps(totals, indent=2))
print("Report:", report.read_text())
