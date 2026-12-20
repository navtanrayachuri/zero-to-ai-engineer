<!-- CUSTOM -->
# Week 1 · Bronze challenge

**Time:** about 30 minutes. Guided warm-up: fill in the blanks.

## Task

Create a project folder tree from the terminal and run a Python script inside an isolated virtual environment that prints system info.

## Steps (fill in each `____`)

```bash
mkdir -p ~/code/week01/____          # make a folder called src inside week01
cd ~/code/____                       # move into week01
uv venv                              # create .venv (or: python -m venv .venv)
source .venv/bin/____                # activate it (Windows: .venv\Scripts\activate)
which python                         # should print a path ending in .venv/bin/python
```

Now create `src/sysinfo.py`:

```python
import platform, sys

print("Python:", platform.____())     # hint: the function that returns "3.13.1"
print("OS:", platform.system())
print("In venv:", sys.prefix != sys.____)
```

Run it with `python src/sysinfo.py`.

## Hints

- `ls`, `pwd` and `tree` (if installed) show where you are.
- `mkdir -p` makes every missing folder in the path.
- Answers: `src`, `week01`, `activate`, `python_version`, `base_prefix`.

## Done when

- [ ] `In venv: True` prints.
- [ ] You can explain what `source .venv/bin/activate` changed (hint: run `echo $PATH` before and after).
