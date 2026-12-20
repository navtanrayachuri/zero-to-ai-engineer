"""Tests for Week 1 Silver: solution/check_setup.py"""
import importlib.util
import pathlib
import sys

import pytest

SOLUTION = pathlib.Path(__file__).parent.parent / "solution" / "check_setup.py"
if not SOLUTION.exists():
    pytest.skip("create solution/check_setup.py to run these tests", allow_module_level=True)
spec = importlib.util.spec_from_file_location("check_setup", SOLUTION)
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)


def test_version_ok_for_old_minimum():
    assert cs.python_version_ok((3, 0)) is True


def test_version_not_ok_for_future_minimum():
    assert cs.python_version_ok((99, 0)) is False


def test_in_virtualenv_matches_prefixes():
    assert cs.in_virtualenv() == (sys.prefix != sys.base_prefix)


def test_missing_folders(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "tests").write_text("a file, not a folder")
    assert cs.missing_folders(tmp_path, ["tests", "src", "docs"]) == ["docs", "tests"]


def test_main_returns_1_when_folder_missing(tmp_path):
    assert cs.main(root=tmp_path, required=("src",)) == 1


def test_main_return_code_when_folders_exist(tmp_path):
    (tmp_path / "src").mkdir()
    expected = 0 if (cs.in_virtualenv() and cs.python_version_ok()) else 1
    assert cs.main(root=tmp_path, required=("src",)) == expected
