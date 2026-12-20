"""Week 3 lesson: Python core, the call stack and recursion.

Run it:   python lesson.py
Then set a breakpoint: in VS Code click left of a line number in factorial()
and press F5. Watch the CALL STACK panel grow and shrink.
"""
import sys

# 1. Types --------------------------------------------------------------------
values = [42, 3.14, "42", True, None]
for v in values:
    print(f"{v!r:>6} is {type(v).__name__}")

# 2. Decisions and loops -----------------------------------------------------------
def grade(score: int) -> str:
    """Return a letter grade. First True condition wins, so test the highest first."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    return "F"

print("\nGrades:", [grade(s) for s in (95, 85, 72, 40)])

total = 0
for minutes in [25, 25, 50]:      # for: walk through a known collection
    total += minutes               # the accumulator pattern
print("Total study minutes:", total)

# 3. Scope ------------------------------------------------------------------------
level = "global"

def show_scope():
    level = "local"                # a new name that lives only inside this call
    return level

print("\nInside the function:", show_scope(), "| outside:", level)

# 4. Recursion and the call stack ----------------------------------------------------
def factorial(n: int, depth: int = 0) -> int:
    """n! = n * (n-1)!, with 1! = 1 as the base case. Prints each stack frame."""
    pad = "    " * depth
    print(f"{pad}factorial({n}) called")
    if n <= 1:                                   # base case: stop recursing
        print(f"{pad}factorial({n}) returns 1")
        return 1
    result = n * factorial(n - 1, depth + 1)     # recursive case: smaller problem
    print(f"{pad}factorial({n}) returns {result}")
    return result

print()
factorial(4)

# 5. Recursion vs. iteration -----------------------------------------------------------
def sum_to_recursive(n: int) -> int:
    return 0 if n == 0 else n + sum_to_recursive(n - 1)

def sum_to_loop(n: int) -> int:
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print("\nsum_to(100):", sum_to_recursive(100), sum_to_loop(100))

# 6. Stack overflow ------------------------------------------------------------------
print("Recursion limit:", sys.getrecursionlimit())
try:
    sum_to_recursive(100_000)
except RecursionError:
    print("sum_to_recursive(100_000) -> RecursionError: too many frames on the stack.")
    print("The loop version has no such limit:", sum_to_loop(100_000))
