"""Week 2 lesson: Git history is a graph (a DAG).

Every commit stores a snapshot and points to its parent commit(s). A merge
commit has two parents. Because arrows only point backwards in time, there are
no cycles: a Directed Acyclic Graph.

Run it:   python lesson.py
"""
from collections import deque

# commit id -> list of parent ids (the first commit has no parent)
PARENTS = {
    "c1": [],
    "c2": ["c1"],
    "c3": ["c2"],          # main moves on
    "f1": ["c2"],          # a feature branch starts at c2
    "f2": ["f1"],
    "m1": ["c3", "f2"],    # merge commit: two parents
}
MESSAGES = {
    "c1": "chore: initial commit",
    "c2": "docs: add roadmap",
    "c3": "feat: add week 1 lesson",
    "f1": "feat(journal): add template",
    "f2": "fix(journal): typo",
    "m1": "Merge branch 'journal'",
}


def log(head):
    """Walk history from head, newest first, like `git log` (breadth-first)."""
    seen, order, queue = set(), [], deque([head])
    while queue:
        commit = queue.popleft()
        if commit in seen:
            continue
        seen.add(commit)
        order.append(commit)
        queue.extend(PARENTS[commit])
    return order


def ancestors(commit):
    """Every commit reachable from `commit`, including itself."""
    return set(log(commit))


def merge_base(a, b):
    """The newest commit both branches share: where Git starts a 3-way merge."""
    common = ancestors(a) & ancestors(b)
    # the best common ancestor is not an ancestor of any other common one
    return next(c for c in log(a) if c in common)


print("git log from m1:")
for c in log("m1"):
    print(f"  {c}  {MESSAGES[c]}")

print("\nmerge base of c3 and f2:", merge_base("c3", "f2"))
print("Git compares c3 and f2 against c2 to decide what each branch changed.")

print("\nConventional Commits cheat sheet:")
for kind, meaning in [("feat", "a new feature"), ("fix", "a bug fix"), ("docs", "documentation only"),
                      ("refactor", "code change, same behaviour"), ("test", "tests only"), ("chore", "tooling, setup")]:
    print(f"  {kind}: {meaning}")
