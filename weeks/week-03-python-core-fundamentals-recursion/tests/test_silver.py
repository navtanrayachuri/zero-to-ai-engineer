"""Tests for Week 3 Silver: solution/study_timer.py"""
import datetime as dt
import importlib.util
import pathlib

import pytest

SOLUTION = pathlib.Path(__file__).parent.parent / "solution" / "study_timer.py"
if not SOLUTION.exists():
    pytest.skip("create solution/study_timer.py to run these tests", allow_module_level=True)
spec = importlib.util.spec_from_file_location("study_timer", SOLUTION)
st = importlib.util.module_from_spec(spec)
spec.loader.exec_module(st)

D = dt.date


@pytest.mark.parametrize("text,expected", [("25", 25), (" 50 ", 50), ("1", 1), ("180", 180)])
def test_parse_minutes_valid(text, expected):
    assert st.parse_minutes(text) == expected


@pytest.mark.parametrize("text", ["", "abc", "0", "181", "-5", "2.5"])
def test_parse_minutes_invalid(text):
    with pytest.raises(ValueError):
        st.parse_minutes(text)


def test_pomodoro_exact():
    assert st.pomodoro_plan(55) == [("work", 25), ("rest", 5), ("work", 25)]


def test_pomodoro_short_last_block():
    plan = st.pomodoro_plan(40)
    assert plan == [("work", 25), ("rest", 5), ("work", 10)]
    assert sum(m for _, m in plan) == 40


def test_pomodoro_leftover_joins_last_work_block():
    assert st.pomodoro_plan(30) == [("work", 30)]


def test_pomodoro_short_session():
    assert st.pomodoro_plan(10) == [("work", 10)]


def test_current_streak_through_today():
    days = [D(2027, 1, 3), D(2027, 1, 4), D(2027, 1, 5), D(2027, 1, 5)]
    assert st.current_streak(days, today=D(2027, 1, 5)) == 3


def test_current_streak_ending_yesterday_still_counts():
    days = [D(2027, 1, 3), D(2027, 1, 4)]
    assert st.current_streak(days, today=D(2027, 1, 5)) == 2


def test_current_streak_broken():
    assert st.current_streak([D(2027, 1, 1)], today=D(2027, 1, 5)) == 0


def test_longest_streak():
    days = [D(2027, 1, 1), D(2027, 1, 2), D(2027, 1, 4), D(2027, 1, 5), D(2027, 1, 6), D(2027, 1, 6)]
    assert st.longest_streak(days) == 3


def test_longest_streak_empty():
    assert st.longest_streak([]) == 0
