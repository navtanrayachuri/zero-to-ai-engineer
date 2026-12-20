<!-- CUSTOM -->
# Week 1 · Silver challenge

**Time:** 60 to 90 minutes. Independent build, checked by `pytest`.

## Task

Write a setup checker that verifies the Python version, virtual environment activation and folder structure, and exits with code 0 (all good) or 1 (something is wrong).

Create `solution/check_setup.py` with these functions:

| Function | Returns |
| --- | --- |
| `python_version_ok(minimum=(3, 11))` | `True` if the running Python is at least `minimum` |
| `in_virtualenv()` | `True` if a virtual environment is active |
| `missing_folders(root, required)` | a sorted list of names from `required` that are not folders inside `root` |
| `main(root=".", required=("src", "tests"))` | `0` if every check passes, otherwise `1`, printing one line per check |

End the file with:

```python
if __name__ == "__main__":
    raise SystemExit(main())
```

Bonus: a 3-line Bash wrapper `check.sh` that runs it and prints `READY` or `NOT READY` using `$?`.

## Check it

```bash
pip install pytest     # once, inside your venv
pytest                 # from this week's folder
```

## Done when

- [ ] All tests pass.
- [ ] `python solution/check_setup.py; echo $?` prints 0 inside your venv and 1 outside it.
