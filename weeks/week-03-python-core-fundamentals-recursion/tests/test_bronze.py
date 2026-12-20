"""Tests for Week 3 Bronze: solution/bronze.py"""
import importlib.util
import pathlib

import pytest

SOLUTION = pathlib.Path(__file__).parent.parent / "solution" / "bronze.py"
if not SOLUTION.exists():
    pytest.skip("create solution/bronze.py to run these tests", allow_module_level=True)
spec = importlib.util.spec_from_file_location("bronze", SOLUTION)
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)


def test_km_to_miles():
    assert b.km_to_miles(10) == 6.21

def test_km_zero():
    assert b.km_to_miles(0) == 0

def test_c_to_f_boiling():
    assert b.c_to_f(100) == 212

def test_c_to_f_negative():
    assert b.c_to_f(-40) == -40

def test_minutes_to_hours():
    assert b.minutes_to_hours(135) == "2h 15m"

def test_minutes_under_an_hour():
    assert b.minutes_to_hours(45) == "0h 45m"

def test_grade_a():
    assert b.quiz_grade(9, 10) == "A"

def test_grade_b_boundary():
    assert b.quiz_grade(8, 10) == "B"

def test_grade_f():
    assert b.quiz_grade(6, 10) == "F"

def test_grade_empty_quiz():
    assert b.quiz_grade(0, 0) == "F"
