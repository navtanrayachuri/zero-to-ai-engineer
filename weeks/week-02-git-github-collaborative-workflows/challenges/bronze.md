<!-- CUSTOM -->
# Week 2 · Bronze challenge

**Time:** about 30 minutes. Guided warm-up.

## Task

Initialize a repo, make 3 structured commits, create a branch, and open and merge a pull request to yourself.

## Steps

```bash
mkdir git-practice && cd git-practice
git init -b main
echo "# Git practice" > README.md
git add README.md && git commit -m "docs: add README"
echo "print('hi')" > hello.py
git add hello.py && git commit -m "feat: add hello script"
printf ".venv/\n__pycache__/\n" > .gitignore
git add .gitignore && git commit -m "chore: add gitignore"
git log --oneline --graph
```

Create an empty repository on GitHub named `git-practice`, then:

```bash
git remote add origin https://github.com/<your-username>/git-practice.git
git push -u origin main
git switch -c feat/greeting
# edit hello.py to print your name, then:
git commit -am "feat: greet by name"
git push -u origin feat/greeting
```

On GitHub, open a pull request from `feat/greeting` into `main`, read the diff, and merge it.

## Done when

- [ ] `git log --oneline --graph` shows 4 or more commits with Conventional Commit messages.
- [ ] The merged pull request is visible on GitHub.
