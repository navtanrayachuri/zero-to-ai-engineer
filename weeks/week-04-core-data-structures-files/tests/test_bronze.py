"""Tests for Week 4 Bronze: solution/summarize.py"""
import importlib.util
import json
import pathlib

import pytest

SOLUTION = pathlib.Path(__file__).parent.parent / "solution" / "summarize.py"
if not SOLUTION.exists():
    pytest.skip("create solution/summarize.py to run these tests", allow_module_level=True)
spec = importlib.util.spec_from_file_location("summarize", SOLUTION)
sm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sm)

CSV = "date,subject,minutes\n2027-01-04,math,30\n2027-01-04,python,45\n2027-01-05,math,20\n2027-01-05,math,oops\n"


def test_summarize_totals(tmp_path):
    p = tmp_path / "log.csv"; p.write_text(CSV)
    assert sm.summarize(p) == {"math": 50, "python": 45}


def test_summarize_empty_file(tmp_path):
    p = tmp_path / "log.csv"; p.write_text("date,subject,minutes\n")
    assert sm.summarize(p) == {}


def test_write_report(tmp_path):
    p = tmp_path / "log.csv"; p.write_text(CSV)
    out = tmp_path / "report.json"
    sm.write_report(p, out)
    assert json.loads(out.read_text()) == {"math": 50, "python": 45}
