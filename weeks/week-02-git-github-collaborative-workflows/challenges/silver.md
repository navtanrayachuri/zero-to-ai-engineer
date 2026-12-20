<!-- CUSTOM -->
# Week 2 · Silver challenge

**Time:** 60 to 90 minutes. Independent.

## Task

Intentionally trigger and cleanly resolve a merge conflict across two feature branches that change the same README table.

## Steps

1. In `git-practice`, add a table to `README.md` on `main`:

   ```markdown
   | Day | Topic |
   | --- | --- |
   | Mon | Terminal |
   ```

   Commit it.
2. `git switch -c feat/tuesday` and change the `Mon` row's topic to `Terminal and pipes`. Commit.
3. `git switch main`, then `git switch -c feat/monday-fix` and change the same row's topic to `Linux CLI`. Commit.
4. `git switch main`, then `git merge feat/tuesday` (this goes through cleanly).
5. `git merge feat/monday-fix` (this one conflicts). Open `README.md` and find the `<<<<<<<`, `=======` and `>>>>>>>` markers.
6. Keep the best wording, delete the markers, `git add README.md` and `git commit`.

## Explain in your journal

- Why did the second merge conflict and the first did not? Use the words *merge base*. You can run `python lesson.py` to see one.
- What does `git log --oneline --graph` look like now?

## Done when

- [ ] The graph shows a merge commit with two parents.
- [ ] No conflict markers remain anywhere (`git grep "<<<<<<<"` prints nothing).
