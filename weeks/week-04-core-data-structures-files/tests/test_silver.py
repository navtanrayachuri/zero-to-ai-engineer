"""Tests for Week 4 Silver: solution/fast.py"""
import importlib.util
import pathlib
import time

import pytest

SOLUTION = pathlib.Path(__file__).parent.parent / "solution" / "fast.py"
if not SOLUTION.exists():
    pytest.skip("create solution/fast.py to run these tests", allow_module_level=True)
spec = importlib.util.spec_from_file_location("fast", SOLUTION)
fast = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fast)


def test_no_duplicates():
    assert fast.find_duplicates([1, 2, 3]) == []


def test_duplicates_in_second_appearance_order():
    assert fast.find_duplicates(["b", "a", "a", "b", "b", "c"]) == ["a", "b"]


def test_duplicates_is_linear():
    data = list(range(200_000)) + [5]
    start = time.perf_counter()
    assert fast.find_duplicates(data) == [5]
    assert time.perf_counter() - start < 1.0, "too slow: is it still O(n^2)?"


def test_best_window_basic():
    assert fast.best_window([30, 0, 45, 60, 20, 90, 10], k=3) == (3, 170)


def test_best_window_tie_takes_earliest():
    assert fast.best_window([10, 10, 10, 10], k=2) == (0, 20)


def test_best_window_default_seven():
    days = [0] * 10 + [60] * 7 + [0] * 3
    assert fast.best_window(days) == (10, 420)


@pytest.mark.parametrize("k", [0, 5])
def test_best_window_bad_k(k):
    with pytest.raises(ValueError):
        fast.best_window([1, 2, 3, 4], k=k)
