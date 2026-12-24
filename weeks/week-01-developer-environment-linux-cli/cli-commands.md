# Week 1 · The 25 basic terminal commands

Week 1, Session 1. About 45 minutes. Keep this page open beside a terminal, type every command yourself, and don't copy-paste.

Linux and macOS share the same Unix roots, so their commands are almost identical. Windows Command Prompt (CMD) has its own names for most of them. The **PowerShell** column matters because PowerShell is the default terminal on Windows 10 and 11, and it accepts many Unix-style names (`ls`, `cd`, `pwd`, `cat`, `cp`, `mv`, `rm`) as aliases.

```mermaid
flowchart LR
  nav["1 · Navigate<br/>ls cd pwd clear tree"] --> manage["2 · Manage files<br/>mkdir rmdir touch cp mv rm"]
  manage --> read["3 · Read & search<br/>cat less grep find diff"]
  read --> sys["4 · System & processes<br/>ps kill uname df whoami"]
  sys --> net["5 · Network & help<br/>ip ping history man"]
```

## 1. File and directory navigation

| # | Task | Windows (CMD) | Linux / macOS | PowerShell | What it does |
| --- | --- | --- | --- | --- | --- |
| 1 | List files | `dir` | `ls` | `ls` / `Get-ChildItem` | Lists the files and folders where you are. To see hidden files, use `ls -la` (Linux/macOS) or `dir /a` (CMD). |
| 2 | Change directory | `cd` | `cd` | `cd` | Moves into a folder, for example `cd Documents`. `cd ..` goes up one level. |
| 3 | Print current path | `cd` (no arguments) | `pwd` | `pwd` | Shows the full path of the folder you're in. |
| 4 | Clear screen | `cls` | `clear` | `cls` / `clear` | Wipes the old output off the screen. Shortcut: `Ctrl+L` on Linux/macOS. |
| 5 | Directory tree | `tree` | `tree` (or `find .`) | `tree` | Draws all the subfolders as a tree. It comes with Windows; on Linux or macOS, install it first (`sudo apt install tree`, `brew install tree`). |

## 2. File and folder management

| # | Task | Windows (CMD) | Linux / macOS | PowerShell | What it does |
| --- | --- | --- | --- | --- | --- |
| 6 | Create folder | `mkdir` | `mkdir` | `mkdir` | Makes a new folder. `mkdir -p a/b/c` creates every folder in the path at once. |
| 7 | Remove empty folder | `rmdir` | `rmdir` | `rmdir` | Deletes a folder only if it's empty. To delete a folder and everything in it: `rmdir /s` (CMD), `rm -rf` (Linux/macOS). ⚠️ No undo. |
| 8 | Create empty file | `type nul > notes.txt` | `touch notes.txt` | `ni notes.txt` | Makes an empty file. |
| 9 | Copy | `copy` | `cp` | `cp` | `cp file.txt backup.txt`. Add `-r` to copy a folder on Linux/macOS. |
| 10 | Move / rename | `move` / `ren` | `mv` | `mv` | Moves a file, or renames it if you keep it in the same folder: `mv old.txt new.txt`. |
| 11 | Delete files | `del` | `rm` | `rm` | Deletes for good. It skips the Recycle Bin/Trash. |

## 3. Viewing and searching text

| # | Task | Windows (CMD) | Linux / macOS | PowerShell | What it does |
| --- | --- | --- | --- | --- | --- |
| 12 | Print a file | `type` | `cat` | `cat` | Dumps the whole file into the terminal. |
| 13 | Page through big files | `more` | `less` | `more` | Shows a long file one screen at a time. In `less`: Space goes forward, `b` goes back, `/word` searches, `q` quits. |
| 14 | Search inside files | `findstr` | `grep` | `Select-String` | `grep "error" log.txt` prints every line that contains *error*. Add `-i` to ignore case and `-r` to search folders. |
| 15 | Find files by name | `dir /s` / `where` | `find` | `Get-ChildItem -Recurse` | `find . -name "*.py"` finds every Python file under the current folder. |
| 16 | Compare files | `fc` | `diff` | `Compare-Object` | Shows the lines that differ between two files. |

## 4. System information and processes

| # | Task | Windows (CMD) | Linux / macOS | PowerShell | What it does |
| --- | --- | --- | --- | --- | --- |
| 17 | Running programs | `tasklist` | `ps` / `top` | `Get-Process` | Lists running programs with their process ID (PID). `top` refreshes live; press `q` to quit. |
| 18 | Force-quit a program | `taskkill` | `kill` | `Stop-Process` | Stops a program by its PID: `kill 1234`. Use `kill -9 1234` only when a plain `kill` doesn't work. |
| 19 | System specs | `systeminfo` | `uname -a` | `Get-ComputerInfo` | Shows the OS version and the CPU architecture. |
| 20 | Disk space | `wmic logicaldisk` | `df -h` | `Get-PSDrive` | Shows used and free space on each drive. `-h` means human-readable (GB instead of bytes). Newer Windows 11 builds drop `wmic`, so use the PowerShell command there. |
| 21 | Current user | `whoami` | `whoami` | `whoami` | Prints the account you're logged in as. |

## 5. Networking and help

| # | Task | Windows (CMD) | Linux / macOS | PowerShell | What it does |
| --- | --- | --- | --- | --- | --- |
| 22 | Network config | `ipconfig` | `ip a` (Linux) / `ifconfig` (macOS) | `ipconfig` | Shows your IP address and network adapters. |
| 23 | Test a connection | `ping` | `ping` | `ping` / `Test-Connection` | `ping google.com` sends test packets and reports the round-trip time. That's the **latency** you'll meet in this week's lesson. On Linux/macOS, stop it with `Ctrl+C`. |
| 24 | Command history | `doskey /history` | `history` | `history` | Lists the commands you typed recently. The ↑ arrow brings them back one at a time, and `Ctrl+R` searches them. |
| 25 | Help | `help` or `command /?` | `man ls` or `ls --help` | `Get-Help` | Explains a command and its flags. In `man`, press `q` to quit. |

## Memory tricks

- **`ls` = "list stuff"**, **`pwd` = "print working directory"** ("where am I?"), **`cd` = "change directory"**.
- **`cp` and `mv` are short for copy and move**. Unix drops the vowels to save typing.
- **`cat` = con*cat*enate.** It was built to glue files together, and printing one file is the simplest case.
- **`grep` = "global regular expression print"**. Think of it as "grab the lines that match."
- **`less` is more**. It's the newer, better version of `more`, because you can scroll backwards.
- **`df` = disk free, `-h` = human.**
- **`..` means "parent", `.` means "here", `~` means "home".** So `cd ~/code/..` lands you back in your home folder.
- **Tab is your best friend.** Type the first few letters of a file or folder and press Tab to autocomplete it.

## Practice drill (about 20 minutes)

Use the column for your computer. Before you press Enter, say out loud what you expect to happen.

```bash
cd ~                              # 2. go home
pwd                               # 3. where am I?
mkdir -p code/week01/drill        # 6. make nested folders
cd code/week01/drill
touch notes.txt                   # 8. empty file
echo "hello terminal" > notes.txt # write a line into it
echo "error: disk full" >> notes.txt   # >> appends instead of overwriting
cat notes.txt                     # 12. read it
grep "error" notes.txt            # 14. search it
cp notes.txt backup.txt           # 9. copy
mv backup.txt old-notes.txt       # 10. rename
diff notes.txt old-notes.txt      # 16. no output means identical
ls -la                            # 1. list, including hidden files
cd ..                             # 2. up one level
tree drill || find drill          # 5. picture of the folder
rm drill/old-notes.txt            # 11. delete one file
whoami; uname -a; df -h           # 19–21. who, what and how much space
ping -c 3 google.com              # 23. 3 packets (Windows: ping -n 3 google.com)
history | tail -20                # 24. what did I just do?
man grep                          # 25. read the manual, q to quit
```

`|` (the pipe) sends one command's output into the next command. `history | tail -20` means "take my history and show only the last 20 lines." You'll use pipes all through this course.

## Check yourself

Cover the tables and answer these. The answers are at the bottom.

1. You're lost. Which command tells you where you are?
2. How do you go up one folder?
3. Which command finds every line containing `TODO` in `app.py`?
4. What's the difference between `rmdir` and `rm -rf`?
5. A program has frozen. Which two commands do you use, in order, to stop it on Linux/macOS?
6. How do you rename `draft.md` to `final.md`?
7. How do you see hidden files such as `.venv` or `.git`?

<details><summary>Answers</summary>

1. `pwd` (or `cd` with no arguments in Windows CMD)
2. `cd ..`
3. `grep "TODO" app.py`
4. `rmdir` deletes only an empty folder. `rm -rf` deletes a folder and everything inside it, with no undo.
5. `ps` (or `top`) to find the PID, then `kill <PID>`
6. `mv draft.md final.md` (CMD: `ren draft.md final.md`)
7. `ls -la` (CMD: `dir /a`)

</details>

## Done when

- [ ] You've run every command in the drill on your own computer.
- [ ] You can answer all seven check-yourself questions without looking.
- [ ] You've written a journal entry listing the three commands you found hardest to remember.

Source: "Top 25 basic commands: Windows, Linux, macOS", shared by Ramesh Rayachuri. The PowerShell column, the memory tricks and the drill were added for this course.
