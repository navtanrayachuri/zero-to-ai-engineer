"""Checks that every week folder follows the standard weekly folder formula."""
import pathlib
import py_compile

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEEKS = sorted(p for p in (ROOT / "weeks").iterdir() if p.is_dir())


def test_there_are_42_weeks():
    assert [int(p.name[5:7]) for p in WEEKS] == list(range(1, 43))


@pytest.mark.parametrize("week", WEEKS, ids=lambda p: p.name)
def test_week_has_required_files(week):
    for rel in ["README.md", "diagram.mmd", "challenges/bronze.md", "challenges/silver.md", "challenges/gold.md"]:
        assert (week / rel).is_file(), f"{week.name} is missing {rel}"


@pytest.mark.parametrize("lesson", sorted(ROOT.glob("weeks/*/lesson.py")), ids=lambda p: p.parent.name)
def test_lesson_compiles(lesson):
    py_compile.compile(str(lesson), doraise=True)
