# Python basics primer

A from-zero companion to [Week 3](../weeks/week-03-python-core-fundamentals-recursion/README.md) and [Week 4](../weeks/week-04-core-data-structures-files/README.md). Eight short parts take you from your first variable to turning a plain-English problem into a working program. Each part has a big idea, a picture, worked examples, a memory trick and practice problems. Work through it before or alongside Week 3 if you have never coded before.

## How to use this primer

Work through the parts in order, at your own pace, and type every example yourself. Copy-pasting skips the part that builds memory.

**One-time setup (part 1, about 1 hour)**

1. Install the latest Python 3 from [python.org/downloads](https://www.python.org/downloads/). On Windows, tick "Add python.exe to PATH".
2. Install [VS Code](https://code.visualstudio.com/) and its Python extension.
3. Make a folder called `python-practice` with one subfolder per part.
4. Bookmark [Python Tutor](https://pythontutor.com/) to watch code run line by line.
5. Keep a paper notebook for predictions, trace tables and memory tricks.

**The study loop**

| Step | What to do |
| --- | --- |
| Read | Read the big idea and the memory trick |
| Type | Type and run every worked example |
| Predict | Before running any snippet, write the output on paper |
| Practice | Do the practice problems, easiest first |
| Build | Make the part's mini project |
| Recall | At the end of each part, explain the idea out loud in 2 minutes with no notes |

The golden rule: **if stuck for 20 minutes, ask for a hint, not the answer.** That includes AI assistants.

## Part 1: Variables and data types

**Big idea:** a program is a list of instructions the computer follows top to bottom, one line at a time. A **variable** is a name tag stuck on a value so you can use it later.

```python
name = "Navtan"        # str: text, always in quotes
age = 17               # int: whole number
height_m = 1.75        # float: number with a decimal point
is_student = True      # bool: True or False only

print(name, "is", age, "years old")
print(type(height_m))  # <class 'float'>
```

**Worked example: updating a variable.** The `=` sign does not mean "equals". It means "take the value on the right, then stick the name on the left onto it".

```python
score = 10
score = score + 5   # right side first: 10 + 5 = 15, then score points to 15
print(score)        # 15
```

```mermaid
flowchart LR
  name([name]) --> v1["&quot;Navtan&quot; (str)"]
  age([age]) --> v2["17 (int)"]
  score([score]) -. old .-> v3["10"]
  score == new ==> v4["15"]
```

The tag moves; the old value is left behind. This picture explains most beginner surprises in Python, including part 6's list puzzle.

| Type | Example | Think of it as |
| --- | --- | --- |
| `int` | `42`, `-7` | Counting things |
| `float` | `3.14`, `0.5` | Measuring things |
| `str` | `"hello"`, `'42'` | Words, even if they look like numbers |
| `bool` | `True`, `False` | A light switch |

**Memory tricks**

- **"Right side runs first."** In `x = x + 1`, Python finishes the math on the right before moving the label.
- **"Quotes make it words."** `"5"` is text, `5` is a number. `"5" + "5"` is `"55"`, but `5 + 5` is `10`.
- **Name rules:** letters, digits, underscores; never start with a digit; use `snake_case` like `total_score`.

**Practice**

1. Make variables for your name, school, graduation year and favourite subject, then print one sentence using all four.
2. Predict, then run: `a = 3`, `b = a`, `a = 10`, `print(b)`.
3. What does `type("3.0")` print? Why?
4. Swap two variables `x = 1`, `y = 2` so x becomes 2 and y becomes 1. (Hint: Python allows `x, y = y, x`.)
5. **Build:** a profile card that prints a boxed summary of you using `print` and `*` characters.

## Part 2: Input, math and strings

**Big idea:** programs follow **Input, Process, Output** (IPO). Get data, do something with it, show the result. `input()` always hands you a **string**, so convert it before doing math.

```python
name = input("Your name? ")          # str
age = int(input("Your age? "))       # convert str to int
print(f"Hi {name}, in 5 years you will be {age + 5}.")
```

| Operator | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` `-` `*` | add, subtract, multiply | `7 * 3` | `21` |
| `/` | divide (always a float) | `7 / 2` | `3.5` |
| `//` | floor divide (whole part) | `7 // 2` | `3` |
| `%` | remainder (modulo) | `7 % 2` | `1` |
| `**` | power | `2 ** 10` | `1024` |

**Worked example: split minutes into hours and minutes.**

```python
total = 135
hours = total // 60     # 2
minutes = total % 60    # 15
print(f"{hours}h {minutes}m")   # 2h 15m
```

**Strings are rows of numbered boxes.**

```python
word = "PYTHON"
#        P  Y  T  H  O  N
# index  0  1  2  3  4  5
# neg   -6 -5 -4 -3 -2 -1
print(word[0], word[-1], len(word))   # P N 6
print(word.lower(), word * 2)          # python PYTHONPYTHON
```

**Memory tricks**

- **PEMDAS still rules:** `**` first, then `* / // %`, then `+ -`. When unsure, add parentheses.
- **"// is the hours, % is the leftover minutes."** Every time-, money- or digit-splitting problem uses this pair.
- **"Even check = % 2 == 0."** A number is even when the remainder after dividing by 2 is zero.
- **"f for format, curly for code."** In an f-string, anything inside `{ }` is run as Python.
- **"Input gives text."** Wrap `input()` in `int()` or `float()` before math.

**Practice**

1. Ask for a bill amount and tip percent; print the tip and the total with 2 decimals (`f"{x:.2f}"`).
2. Convert Celsius to Fahrenheit: F = C × 9/5 + 32.
3. Given a 3-digit number like 472, print its digits separately using only `//` and `%`.
4. Predict: `print("3" + "4")`, `print(3 + 4)`, `print("ha" * 3)`, `print(17 % 5)`.
5. **Build:** a unit-converter menu (km to miles, kg to pounds, C to F).

## Part 3: Decisions and logic

**Big idea:** a program chooses a path with `if`, `elif` and `else`. Python checks the conditions **top to bottom and runs only the first one that is True**, then skips the rest. This is the heart of logical thinking.

```python
score = int(input("Score: "))
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print("Grade:", grade)
```

```mermaid
flowchart TD
  A{"score >= 90?"} -- yes --> GA["grade = A"]
  A -- no --> B{"score >= 80?"}
  B -- yes --> GB["grade = B (score 85 stops here)"]
  B -- no --> C{"score >= 70?"}
  C -- yes --> GC["grade = C"]
  C -- no / else --> GF["grade = F"]
```

For a score of 85, Python asks "85 >= 90?" (no), then "85 >= 80?" (yes), sets B, and **never looks at the rest**. That is why the order of conditions matters: put the strictest test first.

**Comparison operators:** `==` equal, `!=` not equal, `<`, `>`, `<=`, `>=`. Each one produces a `bool`.

**Truth table: and, or, not**

| A | B | A and B | A or B | not A |
| --- | --- | --- | --- | --- |
| True | True | True | True | False |
| True | False | False | True | False |
| False | True | False | True | True |
| False | False | False | False | True |

**Worked example: leap year.** A year is a leap year if it is divisible by 4 and not by 100, or if it is divisible by 400.

```python
year = 2028
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap year")
else:
    print("Not a leap year")
```

**Memory tricks**

- **"One = sets, two == asks."** `x = 5` stores; `x == 5` asks a question.
- **"AND is a strict parent, OR is a chill parent."** AND says yes only if *everything* is True; OR says yes if *anything* is True.
- **"The colon opens a door, the indent is the room."** Every `if` line ends with `:` and its body is indented 4 spaces.
- **"First True wins."** In an if/elif chain, only one branch ever runs.

**Practice**

1. Ask for a number; print positive, negative or zero.
2. Ask for age and whether the person has a ticket (y/n); allow entry only if age >= 13 and they have a ticket.
3. Fill in a truth table for `not (A and B)` and compare it with `(not A) or (not B)`. What do you notice? (This is De Morgan's law, which returns in CMPSC 360.)
4. Bug hunt: this grader gives everyone with 95 a "C". Why? `if s >= 70: ... elif s >= 80: ... elif s >= 90: ...`
5. **Build:** a grade calculator and a leap-year checker in one menu program.

## Part 4: Loops and trace tables

**Big idea:** loops repeat work. Use **`for`** when you know how many times (or have a collection to walk through). Use **`while`** when you repeat *until* something happens.

```python
for i in range(1, 6):        # 1, 2, 3, 4, 5 (stops BEFORE 6)
    print(i, "squared is", i * i)

password = ""
while password != "open":    # repeat until correct
    password = input("Password: ")
print("Welcome!")
```

**The accumulator pattern** is the most-used loop pattern in all of programming: start a total, add to it each time round.

```python
total = 0
for n in range(1, 5):
    total = total + n
print(total)   # 10
```

**Trace table: run the code by hand.** Write one row per pass of the loop.

| Pass | n | total before | total after |
| --- | --- | --- | --- |
| 1 | 1 | 0 | 1 |
| 2 | 2 | 1 | 3 |
| 3 | 3 | 3 | 6 |
| 4 | 4 | 6 | 10 |

Tracing by hand is the single best way to understand code and to find bugs. Penn State exams often ask "what does this print?", which is exactly a trace table.

**`range` cheat sheet:** `range(5)` gives 0 to 4; `range(2, 6)` gives 2 to 5; `range(10, 0, -2)` gives 10, 8, 6, 4, 2.

**Memory tricks**

- **"range stops one short, like a fence."** `range(1, 6)` has 5 posts: 1 to 5.
- **"for = playlist, while = alarm clock."** A playlist plays a known list of songs; an alarm rings until you switch it off.
- **"Every while needs an exit."** Something inside the loop must change the condition, or it runs forever (Ctrl+C stops it).
- **`break` = leave the loop now; `continue` = skip to the next round.**

**Practice**

1. Print the 7 times table from 7 × 1 to 7 × 12.
2. Add up all even numbers from 1 to 100 (answer: 2550).
3. Count down from 10 to 1, then print "Liftoff!".
4. Ask for numbers until the user types 0, then print their sum and average.
5. Make a trace table for `x = 1` then `while x < 50: x = x * 3`. What is x at the end?
6. **Build:** a number guessing game. The computer picks `random.randint(1, 100)`; the player guesses; print "higher" or "lower"; count the guesses.

## Part 5: Functions

**Big idea:** a function is a named, reusable recipe. You write it once with `def`, then call it as many times as you like. Inputs go in through **parameters**; the answer comes out with **`return`**.

```python
def area_of_rectangle(width, height):   # parameters
    area = width * height
    return area                         # hand the answer back

room = area_of_rectangle(4, 5)          # arguments 4 and 5
print(room)                             # 20
```

**return versus print.** `print` shows a value on screen and then it is gone. `return` hands the value back so the rest of the program can use it.

```python
def double_print(x):
    print(x * 2)

def double_return(x):
    return x * 2

a = double_print(5)    # shows 10, but a is None
b = double_return(5)   # shows nothing, b is 10
print(b + 1)           # 11
```

**Scope:** variables made inside a function live only inside it, like notes written on a whiteboard that gets wiped when the function ends.

**Worked example: a function that uses another function.**

```python
def is_even(n):
    return n % 2 == 0

def count_evens(limit):
    count = 0
    for i in range(1, limit + 1):
        if is_even(i):
            count += 1
    return count

print(count_evens(10))   # 5
```

**Memory tricks**

- **"A function is a vending machine."** Put coins in (arguments), press the button (call it), a snack comes out (return value). You don't need to see the inside.
- **"print is talking, return is handing over."** Telling someone the answer is not the same as giving them the paper with the answer.
- **DRY: Don't Repeat Yourself.** If you copy-paste code twice, make it a function.
- **Good names are verbs:** `calculate_tip`, `is_valid`, `get_average`.

**Practice**

1. Write `max_of_three(a, b, c)` without using Python's `max`.
2. Write `is_vowel(letter)` returning True or False.
3. Write `celsius_to_f(c)` and use it in a loop to print a table from 0 to 100 in steps of 10.
4. Predict: what does `print(double_print(3))` show? (Two lines.)
5. **Build:** a toolbox file with 10 small functions (`is_prime`, `factorial`, `reverse_string`, `count_vowels` and six of your own), each tested with a few `print` calls.

## Part 6: Lists, tuples, indexing and slicing

**Big idea:** a **list** holds many values in order under one name, like a row of numbered lockers. Lists can grow, shrink and change. A **tuple** is a list that is locked: it can't change after you make it.

```python
marks = [72, 85, 91, 64, 88]
#  index  0   1   2   3   4

print(marks[0])      # 72  first
print(marks[-1])     # 88  last
print(len(marks))    # 5

marks.append(95)     # add to the end
marks[3] = 70        # change locker 3
print(marks)         # [72, 85, 91, 70, 88, 95]

point = (3, 4)       # tuple: fixed pair
```

**Slicing: `list[start:stop:step]`.** Start is included, stop is not.

| Slice | Result from `[10, 20, 30, 40, 50]` | Meaning |
| --- | --- | --- |
| `[1:3]` | `[20, 30]` | index 1 up to (not incl.) 3 |
| `[:2]` | `[10, 20]` | first two |
| `[2:]` | `[30, 40, 50]` | from index 2 to the end |
| `[-2:]` | `[40, 50]` | last two |
| `[::2]` | `[10, 30, 50]` | every second item |
| `[::-1]` | `[50, 40, 30, 20, 10]` | reversed |

**Worked example: class marks analyzer, written by hand before using shortcuts.**

```python
marks = [72, 85, 91, 64, 88]
highest = marks[0]
total = 0
for m in marks:
    total += m
    if m > highest:
        highest = m
print("Average:", total / len(marks))   # 80.0
print("Highest:", highest)              # 91
# Shortcuts once you understand the loop: sum(marks), max(marks), sorted(marks)
```

**Memory tricks**

- **"Computers count from zero, like floors in a European building."** The ground floor is 0.
- **"-1 is the last one, always."** No need to know the length.
- **"Slices are like range: stop is a fence, not a post."**
- **"Tuple = Tied up."** Lists are flexible; tuples are tied shut.

**Practice**

1. Make a list of 5 favourite foods; print the first, last and middle.
2. Write a loop that builds a new list of only the marks above 80.
3. Reverse a list without `[::-1]` or `.reverse()`.
4. Predict: `nums = [1, 2, 3]`, `other = nums`, `other.append(4)`, `print(nums)`. Then explain the surprise with the name-tag picture from part 1.
5. **Build:** a marks analyzer that reads 5 marks from input and prints the average, highest, lowest, and how many passed (60 or more).

## Part 7: Dictionaries, sets and string methods

**Big idea:** a **dictionary** stores pairs: a **key** you look up and the **value** you get back, like a contact list (name to phone number). A **set** is a bag of unique items with no order and no duplicates.

```python
ages = {"Navtan": 17, "Asha": 15}
print(ages["Navtan"])          # 17  look up by key
ages["Ravi"] = 19              # add a new pair
ages["Asha"] = 16              # update a value
print("Asha" in ages)          # True
for name, age in ages.items():
    print(name, age)

colours = {"red", "blue", "red"}
print(colours)                 # {'red', 'blue'}  duplicates vanish
```

**Worked example: word-frequency counter.** This pattern (counting things in a dictionary) appears everywhere, from grading to search engines to AI text processing.

```python
text = "the cat and the hat and the bat"
counts = {}
for word in text.split():
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1
print(counts)   # {'the': 3, 'cat': 1, 'and': 2, 'hat': 1, 'bat': 1}
```

**String methods you will use weekly**

| Method | Example | Result |
| --- | --- | --- |
| `.upper()` / `.lower()` | `"Hi".upper()` | `"HI"` |
| `.strip()` | `"  hi ".strip()` | `"hi"` |
| `.split()` | `"a b c".split()` | `["a", "b", "c"]` |
| `" ".join(list)` | `"-".join(["a", "b"])` | `"a-b"` |
| `.replace(a, b)` | `"cat".replace("c", "b")` | `"bat"` |
| `.count(x)` | `"banana".count("a")` | `3` |

**Choosing a container**

| Need | Use |
| --- | --- |
| Items in order, may repeat | list |
| Fixed group that never changes | tuple |
| Look something up by a name | dict |
| Only unique items, fast "is it in?" | set |

**Memory tricks**

- **"A dictionary is a real dictionary."** Look up the word (key), read the meaning (value).
- **"Keys are unique, like roll numbers."** Two students can share a name in a list, but not a roll number in a dict.
- **"Square to get, curly to make."** Make dicts and sets with `{ }`; read a value with `d[key]`.
- **"split breaks, join glues."**

**Practice**

1. Store 5 countries and their capitals; ask the user for a country and print its capital, or "unknown".
2. Count how many times each letter appears in your full name.
3. Given two lists of friends, print the friends they share (hint: `set(a) & set(b)`).
4. Check if a word is a palindrome after removing spaces and lowercasing ("Never odd or even").
5. **Build:** a word-frequency counter that prints the 5 most common words in a paragraph you paste in.

## Part 8: Problem solving, debugging and the Primer project

**Big idea:** good programmers don't start by typing. They follow a method. Use **UPER** on every problem from now until graduation.

| Step | Question to ask | What it looks like |
| --- | --- | --- |
| **U**nderstand | What goes in? What comes out? | Write 2 or 3 example inputs and the exact outputs you expect |
| **P**lan | How would I do it by hand? | Write the steps in plain English (pseudocode) or draw them |
| **E**xecute | Can I turn each step into code? | Code one step at a time, run after every few lines |
| **R**eflect | Does it work on tricky inputs? Can it be simpler? | Test empty input, zero, negatives, very large values |

**Worked example with UPER: "Is this number prime?"**

- **Understand:** in 7 gives True; in 8 gives False; in 1 gives False (1 is not prime); in 2 gives True.
- **Plan:** a prime has no divisor between 2 and itself minus 1. Try each one; if any divides evenly, it is not prime.
- **Execute:**

```python
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True
```

- **Reflect:** it works, but for n = 1,000,000 it tries almost a million divisors. Smarter: stop at the square root (`range(2, int(n ** 0.5) + 1)`). Thinking about speed like this is the start of Phase 3's Big-O.

**Debugging: read the error from the bottom up.** The last line names the error; the line above it says where.

| Error | Usually means | Fix |
| --- | --- | --- |
| `SyntaxError` | Missing `:`, bracket or quote | Check the line shown and the one before it |
| `IndentationError` | Spaces don't line up | Use 4 spaces per level, never mix tabs |
| `NameError` | Using a name that doesn't exist yet | Check spelling and that it was assigned first |
| `TypeError` | Mixing types, like `"5" + 3` | Convert with `int()` or `str()` |
| `IndexError` | Asking for a locker past the end | Remember the last index is `len - 1` |
| `KeyError` | Dict key isn't there | Check with `in` or use `.get(key)` |

**Three debugging moves:** (1) add `print` statements to see values; (2) make a trace table; (3) **rubber-duck it**: explain the code line by line to a rubber duck (or a parent). The bug usually appears halfway through the explanation.

**Memory tricks**

- **UPER = "You PERform."** Understand, Plan, Execute, Reflect.
- **"Errors read bottom up, code reads top down."**
- **"Small steps, run often."** Ten lines between runs is the most a beginner should write.

**Primer project (choose one, 4 to 6 hours)**

1. **Quiz game:** questions stored in a list of dictionaries, random order, score, and a final grade using part 3's grader.
2. **Text adventure:** rooms stored in a dictionary, the player types directions, an inventory list, and a win condition.
3. **Personal finance tracker:** enter expenses with categories, then print totals per category and the biggest spend.

The project must use: variables, input, if/elif/else, a loop, at least 3 functions, a list and a dictionary. Write the UPER plan on paper first.

## Primer checkpoint quiz

Do this closed-book at the end of part 8, on paper, in 60 minutes. Passing is 12 of 15. Questions 1 to 11 ask "what does this print?"

1. `print(7 // 2, 7 % 2)`
2. `x = 5` then `x = x * 2 + 1` then `print(x)`
3. `print("4" * 2)`
4. `s = 75` then `if s >= 60: print("pass")` then `elif s >= 70: print("good")`
5. `for i in range(3): print(i, end=" ")`
6. `total = 0` then `for n in [3, 5, 7]: total += n` then `print(total)`
7. `nums = [4, 8, 15, 16, 23, 42]` then `print(nums[1:4], nums[-2])`
8. `d = {"a": 1}` then `d["b"] = d["a"] + 1` then `print(d)`
9. `def f(x): return x * x` then `print(f(f(2)))`
10. `print(len({"a", "b", "a"}))`
11. `print(not (True and False))`
12. **Write** `count_long_words(sentence, n)` that returns how many words in the sentence have more than n letters.
13. **Write** FizzBuzz for 1 to 20: print "Fizz" for multiples of 3, "Buzz" for multiples of 5, "FizzBuzz" for both, otherwise the number.
14. **Find the bug.** This always returns the wrong average. Why?

```python
def average(nums):
    total = 0
    for n in nums:
        total += n
        return total / len(nums)
```

15. **Logic.** A shop takes 10% off orders over $50. Shipping is free over $75 (after the discount), otherwise $5. Write `final_price(amount)` and give the result for $40, $60 and $100.

## Answer key

**Quiz answers**

| # | Answer | Why |
| --- | --- | --- |
| 1 | `3 1` | `//` keeps the whole part, `%` the remainder |
| 2 | `11` | Right side first: 5 × 2 + 1 |
| 3 | `44` | A string times 2 repeats it |
| 4 | `pass` | First True wins; the elif is never checked |
| 5 | `0 1 2` | range stops one short of 3 |
| 6 | `15` | Accumulator: 0 + 3 + 5 + 7 |
| 7 | `[8, 15, 16] 23` | Slice 1 up to (not incl.) 4; -2 is second from last |
| 8 | `{'a': 1, 'b': 2}` | New key b gets a's value plus 1 |
| 9 | `16` | Inside first: f(2) = 4, then f(4) = 16 |
| 10 | `2` | Sets drop duplicates |
| 11 | `True` | True and False is False; not False is True |
| 14 | `return` is inside the loop | It returns after the first number; un-indent it one level |
| 15 | $45, $59, $90 | 40 + 5; 60 × 0.9 = 54, + 5; 100 × 0.9 = 90, free shipping |

**Sample solutions for 12, 13 and 15**

```python
def count_long_words(sentence, n):
    count = 0
    for word in sentence.split():
        if len(word) > n:
            count += 1
    return count

for i in range(1, 21):
    if i % 15 == 0:          # check "both" FIRST (first True wins)
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

def final_price(amount):
    if amount > 50:
        amount = amount * 0.9
    if amount <= 75:
        amount = amount + 5
    return amount
```

**Selected practice answers:** part 1 #2 prints `3`; part 3 #4: 95 passes the first test (`>= 70`) so it never reaches the others, so put `>= 90` first; part 4 #5 ends with x = 81 (1, 3, 9, 27, 81); part 6 #4 prints `[1, 2, 3, 4]` because `nums` and `other` are two name tags on the same list.

## One-page memory sheet

Print this and keep it next to the keyboard.

| Topic | Remember it as |
| --- | --- |
| `=` | "Right side runs first, then stick the label on" |
| `"5"` vs `5` | "Quotes make it words" |
| `input()` | "Input gives text; convert before math" |
| `//` and `%` | "// is the hours, % is the leftover minutes" |
| Even numbers | `n % 2 == 0` |
| `=` vs `==` | "One = sets, two == asks" |
| `and` / `or` | "AND is a strict parent, OR is a chill parent" |
| if/elif/else | "First True wins"; strictest test first |
| Colon and indent | "The colon opens a door, the indent is the room" |
| `range(a, b)` | "Stops one short, like a fence" |
| for vs while | "for = playlist, while = alarm clock" |
| Accumulator | Start at 0, add each time round |
| Functions | "Vending machine": arguments in, return value out |
| print vs return | "print is talking, return is handing over" |
| Indexing | Count from 0; -1 is always the last |
| Slices | `[start:stop:step]`, stop is a fence; `[::-1]` reverses |
| Tuple | "Tied up": can't change |
| Dict | "A real dictionary": key in, value out; keys unique |
| Set | Unique items only |
| Problem solving | UPER: Understand, Plan, Execute, Reflect |
| Errors | "Read bottom up"; then print, trace, rubber-duck |
