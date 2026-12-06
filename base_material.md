# Study Material — base export (rebuilt)

Regenerated from the parsed content after the original study_material_export.md
was lost. Lessons and decks below are the original material only; programs,
expansions, questions and extra cards still live in their own files.


# PART 1 — LESSONS


---

## Unit 1 — Variables, Types & Operators

## 0. Overview

!! FULL LESSON. Covers how names and values actually work, the numeric types and their traps, every operator with precedence, conversion, f-string formatting, and naming style. Pairs with the "Python 1" deck. Budget about 2 hours including the practice.

## 1. What a variable really is

Most introductions say "a variable is a box that holds a value." That model is wrong in Python and it will mislead you later, so replace it now.

A value lives somewhere in memory. A name is a label pointing at it. Assignment attaches the label.

@@@
student_count = 24
@@@

This does not put 24 into a box called student_count. It creates the integer 24 somewhere, then points the name at it.

Why it matters:

@@@
a = 24
b = a          # b points at the SAME 24
a = 25         # a now points at a different value; b is untouched
print(b)       # 24
@@@

For numbers and strings this distinction is invisible, because those values cannot be changed in place. For lists it becomes the single most common bug in the language, and Unit 5 covers it properly. Learn the model here so that lesson is easy.

You can see the identity directly:

@@@
a = 24
b = a
print(id(a) == id(b))    # True — same object
@@@

## 2. Names are not declared

Nothing announces a type. Python works it out from the value, and the same name can later point at something entirely different.

@@@
value = 42          # int
value = "forty-two" # now a str, perfectly legal
@@@

This is convenient and it is also a trap. A name that changes type halfway through a program is very hard to reason about. Pick one meaning per name and keep it.

## 3. The core types

### int

Whole numbers, positive or negative. Python integers have no fixed size limit, so this works:

@@@
big = 2 ** 200
print(big)      # a 61-digit number, exactly correct
@@@

In C or Verilog that would overflow. In Python it does not, which is convenient now and worth remembering when you move to fixed-width hardware types later.

### float

Numbers with a decimal point, stored in binary floating point.

@@@
print(0.1 + 0.2)          # 0.30000000000000004
print(0.1 + 0.2 == 0.3)   # False
@@@

!! This is not a Python bug. Binary floating point cannot represent 0.1 exactly, in the same way decimal cannot represent one third exactly. Every language with floats behaves this way. Never compare floats with ==. Compare the difference against a tolerance.

@@@
if abs(measured - expected) < 0.001:
    print("close enough")
@@@

Floats carry roughly 15 to 17 significant decimal digits. That is plenty for lab work and nowhere near exact.

### str

Text in quotes. Single and double quotes are identical in meaning.

@@@
course = "EECE2140"
course = 'EECE2140'      # exactly the same
@@@

Use double quotes by default and single quotes when the text itself contains a double quote. Consistency matters more than the choice.

### bool

Exactly two values, capitalized: True and False. They are a subclass of int, so True equals 1 and False equals 0.

@@@
print(True + True)     # 2
print(sum([True, False, True]))   # 2 — a neat way to count matches
@@@

### None

A value meaning "no value at all." A function with no return statement gives you None. It is not zero, not the empty string, and not False, though it is falsy.

## 4. Checking a type

@@@
print(type(24))          # <class 'int'>
print(type(24.0))        # <class 'float'>
print(type("24"))        # <class 'str'>
print(isinstance(24, int))   # True
@@@

When something behaves strangely, print the type before you print anything else. Half of all beginner bugs are a type you did not expect, and this answers it in one line.

## 5. Arithmetic operators

@@@
7 + 2     # 9      addition
7 - 2     # 5      subtraction
7 * 2     # 14     multiplication
7 / 2     # 3.5    true division — ALWAYS a float
7 // 2    # 3      floor division
7 % 2     # 1      modulo, the remainder
7 ** 2    # 49     exponent
@@@

Four built-in functions finish the job: `abs(x)` gives a number's size without its sign, `max(a, b)` and `min(a, b)` give the larger and the smaller, and `round(x, 2)` rounds to two places.

### True division always returns a float

@@@
6 / 3         # 2.0, not 2
type(6 / 3)   # <class 'float'>
@@@

Even when it divides evenly. If you need an integer result, use // or wrap it in int().

### Floor division rounds DOWN, not toward zero

This is the edge case that catches people:

@@@
 7 // 2     #  3
-7 // 2     # -4    NOT -3
@@@

Floor means "toward negative infinity." -3.5 rounds down to -4. If you want truncation toward zero, use int(-7 / 2), which gives -3.

### Modulo follows the sign of the divisor

@@@
 7 % 3     #  1
-7 % 3     #  2     not -1
 7 % -3    # -2
@@@

The relationship that always holds:

@@@
(a // b) * b + (a % b) == a
@@@

For positive numbers, which is nearly every case you will meet, modulo behaves exactly as you expect. Know the negative case exists so it does not surprise you.

### What modulo is actually for

@@@
x % 2 == 0            # x is even
x % 3 == 0            # x divisible by 3
total_minutes % 60    # leftover minutes after whole hours
index % len(items)    # wrap around to the start — very common
@@@

## 6. Operator precedence

Highest to lowest:

1. Parentheses
2. Exponent **
3. Unary minus -x
4. Multiplication, division, floor division, modulo
5. Addition, subtraction
6. Comparisons: < <= > >= == !=
7. not
8. and
9. or

@@@
2 + 3 * 4        # 14, not 20
(2 + 3) * 4      # 20
2 ** 3 ** 2      # 512 — ** groups RIGHT to left, so 2**(3**2)
-2 ** 2          # -4 — ** binds tighter than unary minus
(-2) ** 2        # 4
@@@

!! Do not memorize the whole table to write clever expressions. Memorize enough to READ other people's code, and use parentheses in your own. Explicit parentheses are never marked down.

## 7. Assignment forms

@@@
count = 0
count = count + 1
count += 1                # same, and preferred

x = y = z = 0             # chained: all three point at 0
a, b = 1, 2               # multiple assignment
a, b = b, a               # swap, no temporary variable needed
@@@

The augmented operators: += -= *= /= //= %= **=

The swap is worth noting. In most languages you need a temporary variable. Python evaluates the whole right side first, then assigns, so the swap just works.

## 8. Comparison operators

@@@
a == b     # equal in value
a != b     # not equal
a < b      a > b      a <= b      a >= b
@@@

All return a bool. Chaining works and reads well:

@@@
if 0 < x < 100:        # same as x > 0 and x < 100
@@@

!! One equals sign assigns, two compare. Python makes "if x = 5" a SyntaxError, which saves you here, but confusing the two in your reasoning still produces wrong logic elsewhere.

## 9. Type conversion

Python will not silently mix types.

@@@
"5" + 5       # TypeError: can only concatenate str (not "int") to str
"5" * 3       # "555" — legal, but probably not what you meant
5 * 3         # 15
@@@

The conversion functions:

@@@
int("42")        # 42
int("42.7")      # ValueError — int() will not parse a decimal string
int(42.7)        # 42, truncates toward zero
int(-42.7)       # -42, also toward zero
float("3.5")     # 3.5
float(3)         # 3.0
str(42)          # "42"
bool(0)          # False
bool("")         # False
bool("anything") # True
@@@

Note the asymmetry: int(42.7) truncates but int("42.7") raises. To convert a decimal string to an integer, go through float first:

@@@
int(float("42.7"))    # 42
@@@

### round() is not truncation

@@@
round(3.7)        # 4
round(3.2)        # 3
round(3.567, 2)   # 3.57
int(3.7)          # 3 — truncation, not rounding
@@@

One surprise: Python rounds halves to the nearest EVEN number, called banker's rounding.

@@@
round(0.5)    # 0
round(1.5)    # 2
round(2.5)    # 2
@@@

This is deliberate. Always rounding halves up biases a large dataset upward; rounding to even cancels out. It only matters when you round a lot of data, so otherwise do not worry.

## 10. Input

@@@
name = input("Name: ")
@@@

!! input() ALWAYS returns a string, even when the user types digits. This is the single most common first-program bug.

@@@
age = input("Age: ")
print(age + 1)          # TypeError

age = int(input("Age: "))
print(age + 1)          # works
@@@

The prompt string is optional but you should always give one. A program that stops with a blank screen looks broken.

For a decimal number, use float:

@@@
voltage = float(input("Voltage: "))
@@@

## 11. f-strings

Prefix with f, put expressions in braces.

@@@
name = "Rehan"
credits = 17
print(f"{name} is taking {credits} credits")
@@@

Any expression works inside the braces, including arithmetic and function calls:

@@@
print(f"Total: {credits * 4} hours")
print(f"Name length: {len(name)}")
print(f"Half: {credits / 2:.1f}")
@@@

### The format specification

After a colon inside the braces:

@@@
value = 3.14159
f"{value:.2f}"      # 3.14        two decimal places
f"{value:8.2f}"     # '    3.14'  width 8, right-aligned
f"{value:<8.2f}"    # '3.14    '  left-aligned
f"{value:^8.2f}"    # '  3.14  '  centred
f"{value:.3e}"      # 3.142e+00   scientific notation

count = 1234567
f"{count:,}"        # 1,234,567   thousands separators
f"{count:>10}"      # right-align in 10 columns

fraction = 0.856
f"{fraction:.1%}"   # 85.6%       percentage
@@@

Alignment matters when printing a table:

@@@
print(f"{'Name':<10}{'Value':>8}")
print(f"{'R1':<10}{1000:>8}")
print(f"{'R2':<10}{220:>8}")
@@@

@@@
Name         Value
R1            1000
R2             220
@@@

## 12. Comments

@@@
# A full-line comment
total = price * quantity    # a trailing comment
@@@

Comment WHY, not what. "# add tax" above a line that adds tax is noise that will go stale. "# state law taxes the pre-discount total" is worth writing.

## 13. Naming and constants

@@@
# Good
student_count = 24
average_grade = 87.5
MAX_CREDITS = 18
VOLTAGE_LIMIT = 5.0

# Marked down
StudentCount = 24        # PascalCase is for classes
studentCount = 24        # camelCase is not the Python convention
sc = 24                  # not descriptive
x = 24                   # not descriptive
list = [1, 2, 3]         # shadows a built-in — now list() is broken
@@@

- snake_case for variables and functions
- UPPER_CASE for constants
- PascalCase for classes, which arrives in Unit 7

!! Python does not enforce constants. UPPER_CASE is a promise to other readers, not a lock. You can reassign MAX_CREDITS and Python will let you. The convention still matters, because EECE2140 grades style.

Never name a variable after a built-in: list, str, sum, type, input, max, min, id. It works until the moment you need the original.

## 14. A complete worked program

Every idea from this unit in one place.

@@@
# Resistor power calculator
# Reads a resistance and a voltage, reports current and power,
# and warns if a quarter-watt part would be overloaded.

QUARTER_WATT = 0.25

resistance = float(input("Resistance in ohms: "))
voltage = float(input("Voltage across it: "))

current = voltage / resistance
power = voltage * current

print(f"Current: {current * 1000:.2f} mA")
print(f"Power:   {power:.3f} W")

if power > QUARTER_WATT:
    headroom = power / QUARTER_WATT
    print(f"WARNING: {headroom:.1f}x over a quarter-watt rating")
@@@

Walk through what each part uses: a named constant in UPPER_CASE, float() around input because input returns a string, true division producing a float, an f-string scaling amps to milliamps inline, format specs fixing the decimal places, and a comparison driving a conditional.

## 15. Common mistakes, with the actual error text

**Forgetting int() or float() around input**

@@@
TypeError: can only concatenate str (not "int") to str
@@@

You are treating typed input as a number without converting it.

**Using = instead of ==**

@@@
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
@@@

**Lowercase booleans**

@@@
NameError: name 'true' is not defined
@@@

It is True, capitalized.

**Comparing floats exactly** No error at all. The condition is simply never true. Compare against a tolerance.

**Expecting / to give an integer** No error. You silently get 3.0 where you wanted 3, and it propagates.

**Shadowing a built-in**

@@@
TypeError: 'list' object is not callable
@@@

You named a variable list, and now list() is that variable.

## 16. Practice

Do these without scrolling back. Answers and hints follow, so cover them.

1. Ask for two numbers and print their sum, difference, product, and quotient, each on its own line.
2. Ask for a Fahrenheit temperature and print Celsius to one decimal place.
3. Ask for total minutes and print it as hours and minutes using // and %.
4. Ask for a price and a quantity and print a receipt line reading exactly: 3 x $2.50 = $7.50
5. Set radius = 4.7, store pi as a properly named constant, and print the circle area to two decimals.
6. Ask for a number of seconds and print it as hours, minutes, and seconds.
7. Print a three-row table of component names and values, right-aligning the values in a column of width 8.
8. Predict the output of each of these before running them, then check:

@@@
print(7 // 2)
print(-7 // 2)
print(7 % 3)
print(2 ** 3 ** 2)
print(-2 ** 2)
print(0.1 + 0.2 == 0.3)
print(round(2.5))
print(type(6 / 3))
@@@

## 17. Answers to the tricky ones

Problem 3: the pattern is

@@@
hours = total_minutes // 60
minutes = total_minutes % 60
@@@

Problem 4: the dollar signs are literal text, the numbers are formatted.

@@@
print(f"{quantity} x ${price:.2f} = ${price * quantity:.2f}")
@@@

Note the doubled dollar sign is only needed here because of how this page renders; in your editor a single dollar sign is fine.

Problem 8 answers, in order: 3, -4, 1, 512, -4, False, 2, class float.

If you missed -7 // 2 or 2 ** 3 ** 2 or -2 ** 2, reread sections 5 and 6. Those three carry most of the surprise in this unit.

## 18. Before moving on

[] I can explain why a name is a label rather than a box
[] I can name the core types and give an example of each
[] I know what 7/2, 7//2, -7//2, and 7%2 each give and why
[] I know why 0.1 + 0.2 does not equal 0.3 and what to do instead
[] I can write an f-string with two decimals, thousands separators, and column alignment
[] I never forget int() or float() around input()
[] I can name variables and constants in PEP 8 style without thinking
[] I got all eight predictions in problem 8 right
[] I have drilled the "Python 1" deck at least once


---

## Unit 2 — Strings & f-strings

## 0. Overview

!! FULL LESSON. Covers the sequence model, complete slice semantics, every string method worth knowing grouped by job, the format mini-language, and text-cleaning patterns. Pairs with the "Python 2" deck. Budget about 2 hours.

## 1. A string is a sequence

An ordered sequence of characters, each at a numbered position starting from 0.

@@@
course = "EECE2140"
#         0 1 2 3 4 5 6 7
#        -8-7-6-5-4-3-2-1
@@@

Two index systems for the same characters. Positive counts forward from 0, negative counts backward from -1.

Because a string is a sequence, `list(s)` turns it into a list of its characters: `list("abc")` is `['a', 'b', 'c']`.

@@@
course[0]     # "E"
course[4]     # "2"
course[-1]    # "0"
course[-2]    # "4"
len(course)   # 8
@@@

Negative indexing is not a shortcut, it is the normal way to reach the end of something whose length you do not know in advance. course[-1] always gives the last character; course[len(course)-1] does the same thing with more room for error.

Indexing out of range raises:

@@@
course[8]     # IndexError: string index out of range
@@@

The last valid positive index is always len - 1. That off-by-one is the source of a large fraction of IndexErrors.

## 2. Slicing, completely

The general form is s[start:stop:step].

@@@
course[0:4]     # "EECE"     from 0, up to but NOT including 4
course[4:8]     # "2140"
course[:4]      # "EECE"     omit start, means 0
course[4:]      # "2140"     omit stop, means to the end
course[:]       # "EECE2140" a full copy
@@@

!! The stop index is EXCLUDED. s[0:4] gives four characters, at indices 0, 1, 2, and 3. Internalize this one thing and most slicing questions become trivial. The useful mental rule: the number of characters you get is stop minus start.

### Step

@@@
course[::2]     # "EE10"      every second character
course[1::2]    # "EC24"      every second, starting at 1
course[::-1]    # "0412ECEE"  reversed
course[::-2]    # "0122"      every second, backwards
@@@

A negative step walks backwards, so the default start becomes the end and the default stop becomes the beginning. That is why s[::-1] is the idiomatic reverse.

### Slicing never raises

@@@
course[0:99]    # "EECE2140"  no error, gives what exists
course[99:]     # ""          empty string, no error
course[99]      # IndexError  single indexing DOES raise
@@@

This asymmetry is worth remembering. If you slice defensively you never crash; if you index, you must check.

### Negative indices in slices

@@@
course[-4:]     # "2140"   the last four
course[:-4]     # "EECE"   everything except the last four
course[-4:-2]   # "21"
@@@

The pattern s[:-n] meaning "drop the last n" is extremely common, for example stripping a file extension.

## 3. Immutability, and why it matters

Strings cannot be changed in place.

@@@
course[0] = "X"    # TypeError: 'str' object does not support item assignment
@@@

Every operation that appears to modify a string actually builds a new one and returns it.

@@@
name = "  rehan  "
name.strip()            # returns "rehan" and immediately discards it
print(name)             # still "  rehan  "

name = name.strip()     # correct — reassign the result
@@@

!! This is the number one string bug. A method call that you do not assign does nothing observable. If a string method appears on a line by itself, that line is almost certainly wrong.

To build a modified string, construct a new one:

@@@
course = "X" + course[1:]        # replace the first character
filename = filename[:-4]         # drop a four-character extension
@@@

## 4. Concatenation and repetition

@@@
"EECE" + "2140"       # "EECE2140"
"ab" * 3              # "ababab"
"-" * 40              # a 40-character divider line
@@@

Concatenation only works between strings. "Total: " + 42 raises TypeError; use str(42) or an f-string.

!! Building a long string by repeated concatenation in a loop is slow, because each += creates a whole new string. For a few dozen pieces it does not matter. For thousands, collect them in a list and use join, which Unit 5 revisits.

## 5. The methods, grouped by job

### Changing case

@@@
s.upper()        # "HELLO"
s.lower()        # "hello"
s.title()        # "Hello World"   capitalizes each word
s.capitalize()   # "Hello world"   first character only
@@@

### Trimming whitespace

@@@
s.strip()        # both ends
s.lstrip()       # left only
s.rstrip()       # right only
s.strip(".,")    # strips those characters, not just whitespace
@@@

strip() with no argument removes spaces, tabs, and newlines. This is what you call on every line read from a file.

### Splitting and joining

@@@
"a,b,c".split(",")          # ["a", "b", "c"]
"one two  three".split()    # ["one", "two", "three"]  any whitespace, collapses runs
"a,b,c".split(",", 1)       # ["a", "b,c"]  at most one split
"a\nb\nc".splitlines()      # ["a", "b", "c"]

"-".join(["EECE", "2140"])  # "EECE-2140"
" ".join(words)
"".join(characters)
@@@

!! join reads backwards the first several times. The separator is the string you call the method on, and the list goes inside the parentheses. Not list.join(separator). Getting this the wrong way round is a classic exam slip.

Note that split() with no argument is smarter than split(" "): it collapses runs of whitespace and ignores leading and trailing whitespace. For parsing user input it is almost always what you want.

### Searching

@@@
"cat" in s               # True or False — use this for a yes/no question
s.find("cat")            # index of the first match, or -1 if absent
s.index("cat")           # same, but raises ValueError if absent
s.count("a")             # how many non-overlapping occurrences
s.startswith("EECE")     # True or False
s.endswith(".csv")       # True or False
@@@

!! find() returns -1 when it fails, and -1 is a perfectly valid index in Python. So "if s.find(x):" is a bug, because -1 is truthy. Write "if s.find(x) != -1:" or better, use "if x in s:".

### Replacing

@@@
s.replace("a", "b")          # every occurrence
s.replace("a", "b", 1)       # only the first
s.replace(" ", "")           # delete all spaces
@@@

### Testing content

@@@
s.isdigit()      # every character is a digit
s.isalpha()      # every character is a letter
s.isalnum()      # letters or digits
s.isspace()      # only whitespace
s.islower()      s.isupper()
@@@

These are how you validate input without a try block:

@@@
raw = input("Age: ")
if raw.isdigit():
    age = int(raw)
else:
    print("That is not a number")
@@@

Note isdigit() is False for "-5" and for "3.5", so it validates non-negative integers only.

### Padding and alignment

@@@
"R1".ljust(10)       # "R1        "
"R1".rjust(10)       # "        R1"
"R1".center(10)      # "    R1    "
"7".zfill(3)         # "007"
@@@

f-strings do this more flexibly, but zfill is genuinely convenient for numbering.

## 6. Comparison and ordering

@@@
"abc" == "abc"     # True
"abc" == "ABC"     # False — comparison is case sensitive
"apple" < "banana" # True — lexicographic, like a dictionary
"Zebra" < "apple"  # True — all uppercase sorts before all lowercase
@@@

That last one surprises people. Comparison uses character codes, and every uppercase letter has a lower code than every lowercase letter. To compare fairly, normalize first:

@@@
if a.lower() == b.lower():
@@@

## 7. Escape sequences and raw strings

@@@
"line one\nline two"      # \n is a newline
"col1\tcol2"              # \t is a tab
"she said \"hi\""         # \" is a literal double quote
'she said "hi"'           # or just use single quotes outside
"back\\slash"             # \\ is one literal backslash
@@@

A raw string, prefixed with r, turns escapes off. Useful for Windows paths:

@@@
path = r"C:\Users\rehan\data.txt"
@@@

Remember that print() adds a newline for you, and file write() does not. That difference matters in Unit 6.

## 8. The f-string format mini-language

@@@
value = 3.14159
f"{value}"          # 3.14159
f"{value:.2f}"      # 3.14
f"{value:10.2f}"    # '      3.14'
f"{value:<10.2f}"   # '3.14      '
f"{value:>10.2f}"   # '      3.14'
f"{value:^10.2f}"   # '   3.14   '
f"{value:+.2f}"     # +3.14  always show the sign
f"{value:.3e}"      # 3.142e+00

n = 1234567
f"{n:,}"            # 1,234,567
f"{n:_}"            # 1_234_567

frac = 0.0856
f"{frac:.1%}"       # 8.6%

i = 255
f"{i:b}"            # 11111111   binary
f"{i:x}"            # ff         hex
f"{i:08b}"          # 11111111   zero-padded to 8
@@@

The general shape is fill, align, sign, width, comma, precision, type. You will not memorize all of it. Know .2f, the width and alignment characters, and the comma, and look the rest up.

### Debugging shorthand

@@@
voltage = 4.7
print(f"{voltage=}")     # voltage=4.7
@@@

The trailing equals sign prints the expression AND its value. This is the fastest debug print in the language.

## 9. Text-cleaning patterns worth memorizing

### Cleaning one line from a file

@@@
line = raw_line.strip()
if not line:
    continue          # skip blank lines
@@@

### Splitting a CSV row safely

@@@
parts = [p.strip() for p in line.split(",")]
@@@

The comprehension arrives properly in Unit 5, but the pattern is worth seeing now: split, then strip each field, because "a, b, c" leaves leading spaces.

### Normalizing user input

@@@
answer = input("Continue? ").strip().lower()
if answer in ("y", "yes"):
@@@

Chaining strip and lower handles trailing spaces and capitalization in one step.

### Stripping a file extension

@@@
stem = filename[:-4] if filename.endswith(".csv") else filename
@@@

## 10. A complete worked program

@@@
# Name formatter
# Takes a messy full name and produces initials and a tidy display form.

raw = input("Full name: ")
name = raw.strip()

if not name:
    print("Nothing entered")
else:
    parts = name.split()
    initials = ".".join(part[0].upper() for part in parts) + "."
    display = " ".join(part.capitalize() for part in parts)

    print(f"Display:  {display}")
    print(f"Initials: {initials}")
    print(f"Length:   {len(name)} characters, {len(parts)} words")
@@@

Trace it with "  rehan   SHAH  ":

1. strip removes the outer spaces, giving "rehan   SHAH"
2. split with no argument collapses the run of spaces, giving ["rehan", "SHAH"]
3. part[0].upper() takes the first character of each and capitalizes it
4. join inserts dots between them, and the trailing dot is added afterwards
5. capitalize gives "Rehan" and "Shah"

Output: Display: Rehan Shah, Initials: R.S.

## 11. Common mistakes

- Calling a method and not assigning the result. Nothing changes and there is no error.
- Off-by-one on slices from forgetting the stop is excluded.
- Getting join backwards.
- Treating find()'s -1 as falsy.
- Comparing strings without normalizing case.
- Using split(" ") on input that might have double spaces, when split() would have handled it.
- Concatenating a number to a string without str() or an f-string.

## 12. Practice

1. Ask for a full name and print the initials, so "Rehan Shah" gives "R.S."
2. Ask for a word and report whether it is a palindrome, using slicing rather than a loop.
3. Ask for a comma-separated list of numbers as one string, and print how many there are and their sum.
4. Print each word of a sentence on its own line with its length, aligned in two columns.
5. From "EECE2140", print just the letters and just the digits, using only slicing.
6. Ask for a filename and warn if it does not end in .csv, case-insensitively.
7. Ask for a phone number that may contain spaces, dashes, or parentheses, and print only the digits.
8. Format a table of three components with names left-aligned in 12 columns and values right-aligned in 10, with thousands separators.
9. Predict the output before running:

@@@
s = "EECE2140"
print(s[2:5])
print(s[-3:])
print(s[:-3])
print(s[::-1])
print(s[10:])
print(len(s[1:4]))
print("a,b,,c".split(","))
print("  x  ".strip() == "x")
@@@

## 13. Answers to the tricky ones

Problem 2: a palindrome check is one comparison.

@@@
word = input("Word: ").lower()
print(word == word[::-1])
@@@

Problem 7: keep only the characters that are digits.

@@@
digits = "".join(c for c in raw if c.isdigit())
@@@

Problem 9 answers in order: "CE2", "140", "EECE2", "0412ECEE", "" (empty string, no error), 3, ['a', 'b', '', 'c'], True.

Note the seventh: splitting "a,b,,c" on commas gives an EMPTY STRING for the missing field, not a skipped entry. That is exactly the malformed-row case you will handle in Unit 6.

## 14. Before moving on

[] I can index from both ends without counting on my fingers
[] I can state why s[0:4] returns four characters
[] I know that slicing never raises but indexing does
[] I can write s[::-1] and explain why a negative step reverses
[] I know strings are immutable and what that implies for every method call
[] I can write split and join in the right direction from memory
[] I know why "if s.find(x):" is a bug
[] I can format a float to fixed decimals, set a column width, and add thousands separators
[] I got all eight predictions in problem 9 right
[] I have drilled the "Python 2" deck at least once


---

## Unit 3 — Conditionals & Loops

## 0. Overview

!! FULL LESSON. Covers indentation as syntax, truthiness, short-circuit evaluation, both loop types in depth, range in full, the loop patterns you will reuse constantly, and the else clause almost nobody knows about. Pairs with the "Python 3" deck. Budget about 2.5 hours.

## 1. Indentation is syntax, not style

Most languages mark a block with braces and treat indentation as decoration. Python has no braces: indentation IS the block structure.

@@@
if voltage > 5:
    print("over limit")
    shut_down()
print("this always runs")
@@@

The last line is outside the if purely because it is not indented. Move it four spaces right and it only runs when the condition is true.

Rules that are not negotiable:

- Four spaces per level. Configure your editor to insert spaces when you press Tab.
- Never mix tabs and spaces. They look identical and Python rejects the file.
- Every block header ends with a colon: if, elif, else, for, while, def, class.

@@@
if x > 0
    print("positive")
@@@

@@@
SyntaxError: expected ':'
@@@

@@@
if x > 0:
print("positive")
@@@

@@@
IndentationError: expected an indented block after 'if' statement
@@@

!! When a SyntaxError points at a line that looks fine, check the line ABOVE it. A missing colon or unclosed bracket is only noticed when the parser reaches the next line.

## 2. if, elif, else

@@@
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
@@@

A block can never be empty. While you sketch a program, `pass` stands in as a do-nothing body that keeps the syntax valid: `if error: pass`, to be filled in later.

Python checks top to bottom and stops at the first true branch. Everything below is skipped, which is why order matters enormously.

@@@
# BROKEN — every passing score comes out as C
if score >= 70:
    grade = "C"
elif score >= 80:
    grade = "B"
elif score >= 90:
    grade = "A"
@@@

A score of 95 hits the first test, which is true, assigns C, and never looks at the rest. For threshold chains, always order from most restrictive to least.

elif is one word. "else if" is a SyntaxError. else takes no condition.

### Nested versus chained

@@@
# Nested — use when the second test only makes sense inside the first
if is_enrolled:
    if credits > 12:
        status = "full time"

# Chained — use when the tests are independent
if is_enrolled and credits > 12:
    status = "full time"
@@@

Prefer the chained form. Every level of nesting makes code harder to follow, and most nesting collapses into an and.

### The conditional expression

@@@
status = "pass" if score >= 60 else "fail"
@@@

Reads as "this value if condition else that value." Use it for a single simple choice. If you find yourself nesting them, write a normal if.

## 3. Comparison and logic

@@@
==   equal in value
!=   not equal
<  >  <=  >=
@@@

Arithmetic works inside a condition: `x % 2 == 0` is True when x is even, because the remainder after dividing by 2 is zero.

All return a bool. Chaining works and is idiomatic:

@@@
if 0 < x < 100:          # same as x > 0 and x < 100
if 1 <= month <= 12:
@@@

Logical operators, in words rather than symbols:

@@@
and    both must be true
or     at least one must be true
not    inverts
@@@

@@@
if is_enrolled and not is_graduated:
if voltage > LIMIT or current > MAX_CURRENT:
@@@

### Short-circuit evaluation

This matters more than it first appears. Python stops evaluating as soon as the answer is decided.

- In "A and B", if A is false, B is never evaluated.
- In "A or B", if A is true, B is never evaluated.

That lets you use the first test as a guard for the second:

@@@
if count > 0 and total / count > 10:      # safe
@@@

If count is zero, the division never happens. Reverse the order and you get a ZeroDivisionError:

@@@
if total / count > 10 and count > 0:      # crashes when count is 0
@@@

The same pattern guards against None and against indexing an empty list:

@@@
if readings and readings[0] > 5:
@@@

## 4. Truthiness

Every value counts as true or false in a condition. The falsy values are a short list, and everything else is truthy.

Falsy:

- 0 and 0.0
- "" the empty string
- Empty containers: an empty list, dict, tuple, or set
- None
- False

So these are idiomatic:

@@@
if readings:              # if the list has anything in it
if not name:              # if the string is empty
if count:                 # if count is not zero
@@@

rather than the longer forms:

@@@
if len(readings) > 0:
if name == "":
if count != 0:
@@@

!! One place to be careful: 0 is falsy, so "if value:" is wrong when 0 is a legitimate reading. A voltage of 0.0 V is real data, not missing data. In that case test explicitly, for example "if value is not None:".

## 5. The for loop

Use a for loop when you know what you are iterating over.

@@@
for course in course_list:
    print(course)

for character in "EECE":
    print(character)
@@@

Python's for loop iterates over the ITEMS of a sequence directly. There is no counter to initialize, increment, and get wrong. If you come from C, resist writing an index and then indexing with it; iterate the thing itself.

The loop variable is a name you choose. Make it singular and descriptive: "for reading in readings" beats "for x in y". If you genuinely do not use it, the convention is a single underscore:

@@@
for _ in range(3):
    print("hello")
@@@

## 6. range, completely

@@@
range(5)           # 0 1 2 3 4           stop only
range(2, 6)        # 2 3 4 5             start, stop
range(2, 10, 3)    # 2 5 8               start, stop, step
range(10, 0, -1)   # 10 9 8 7 6 5 4 3 2 1  counting down
range(0, 10, 2)    # 0 2 4 6 8           evens
@@@

!! The stop value is EXCLUDED, exactly as in slicing. range(1, 11) produces ten numbers, 1 through 10. The count of values produced is stop minus start, divided by step. Getting this wrong is the classic off-by-one.

@@@
for i in range(10):
    print(i)               # 0 through 9, ten iterations
@@@

To count down you must give a negative step, and the stop is still excluded:

@@@
range(10, 0, -1)     # 10 down to 1, does NOT include 0
range(10, -1, -1)    # 10 down to 0
@@@

A range with an impossible direction is simply empty, with no error:

@@@
range(10, 0)         # empty — no step given, so step is +1, and 10 > 0
@@@

That silently-empty loop is a real bug source. If a loop body never runs, print the range first.

## 7. enumerate, zip, reversed, sorted

These four remove most of the reasons to write an index by hand.

### enumerate — index and value together

@@@
for index, reading in enumerate(readings):
    print(f"{index}: {reading}")

for number, line in enumerate(lines, start=1):    # start counting at 1
    print(f"Line {number}: {line}")
@@@

The start argument is genuinely useful for line numbers and for anything a human reads.

### zip — walk two sequences together

@@@
for name, value in zip(names, values):
    print(f"{name} = {value}")
@@@

zip stops at the shorter sequence. It does not raise if the lengths differ, it just ends early, which can hide a data problem.

### reversed and sorted

@@@
for reading in reversed(readings):
    ...

for reading in sorted(readings):
    ...

for reading in sorted(readings, reverse=True):
    ...
@@@

Both return something you can loop over without touching the original list.

## 8. The while loop

Use while when you do not know how many iterations you need, only the condition to stop on.

@@@
count = 0
while count < 5:
    print(count)
    count += 1
@@@

Three parts, and missing any one causes a classic bug:

1. Initialize the variable BEFORE the loop
2. Test it in the condition
3. Update it INSIDE the loop

!! If nothing in the body changes the variable in the condition, the loop runs forever. That single omission causes nearly every infinite loop. If your program hangs, look at the while condition and ask what is supposed to change it.

### Sentinel loops

@@@
answer = ""
while answer != "quit":
    answer = input("Command: ").strip().lower()
    print(f"You said {answer}")
@@@

### while True with break

Often cleaner than contorting the condition:

@@@
while True:
    raw = input("Number, or blank to stop: ").strip()
    if not raw:
        break
    print(float(raw) * 2)
@@@

This is not a hack. When the exit test naturally belongs in the middle of the body, "while True" plus "break" is the readable form.

## 9. break and continue

@@@
for reading in readings:
    if reading < 0:
        continue          # skip this one, move to the next iteration
    if reading > LIMIT:
        break             # stop the loop entirely
    process(reading)
@@@

- continue skips the REST of the current iteration
- break exits the loop completely

Both affect only the innermost loop they sit in. To break out of nested loops you need a flag or a function with a return, which Unit 4 provides.

## 10. The loop else clause

Python has a feature most languages do not, and it is worth knowing precisely because it is unusual.

@@@
for reading in readings:
    if reading > LIMIT:
        print("Found one over the limit")
        break
else:
    print("None exceeded the limit")
@@@

The else runs only if the loop finished WITHOUT hitting a break. Read it as "no break" rather than "else".

This is the clean way to express a search that may fail. The alternative is a flag variable:

@@@
found = False
for reading in readings:
    if reading > LIMIT:
        found = True
        break
if not found:
    print("None exceeded the limit")
@@@

Both work. The else version is shorter and, once you know it, clearer.

## 11. Nested loops

@@@
for row in range(3):
    for col in range(3):
        print(f"({row}, {col})")
@@@

The inner loop runs completely for every single pass of the outer one. Three by three is nine iterations. Ten by ten is a hundred. A thousand by a thousand is a million, and that is where a program that felt instant starts taking seconds.

You do not need formal complexity analysis yet. You do need the instinct: a loop inside a loop multiplies, it does not add.

A grid with formatting:

@@@
for row in range(1, 6):
    for col in range(1, 6):
        print(f"{row * col:4}", end="")
    print()
@@@

The "end" argument on print suppresses the newline, so the inner loop builds one row; the bare print() at the end of the outer loop ends it.

## 12. The patterns you will reuse constantly

Learn these five shapes. Between them they cover most of the loops you will write in your own scripts.

### Accumulator

@@@
total = 0
for value in readings:
    total += value
average = total / len(readings)
@@@

Initialize OUTSIDE the loop, update inside, use after. Putting the initialization inside is a silent bug that resets it every pass.

### Counter with a condition

@@@
over_limit = 0
for reading in readings:
    if reading > LIMIT:
        over_limit += 1
@@@

### Tracking a maximum

@@@
largest = readings[0]
for reading in readings:
    if reading > largest:
        largest = reading
@@@

Seed it with the first element, not with 0. Seeding with 0 breaks the moment all your data is negative.

### Flag

@@@
has_error = False
for line in lines:
    if not line.strip():
        has_error = True
@@@

Though a loop else or an "any" expression is usually cleaner.

### Building a new list

@@@
valid = []
for reading in readings:
    if reading >= 0:
        valid.append(reading)
@@@

Unit 5 turns this exact shape into a one-line comprehension. Recognize the pattern now so that translation is obvious later.

## 13. Loop pitfalls

### Modifying a list while iterating over it

@@@
for reading in readings:
    if reading < 0:
        readings.remove(reading)     # silently skips elements
@@@

Removing shifts everything left while the loop's internal position keeps advancing, so items get skipped. Build a new list instead, or iterate over a copy with readings[:].

### Off-by-one

@@@
for i in range(len(items)):
    print(items[i])          # fine

for i in range(1, len(items)):
    print(items[i])          # skips the first item — was that intended?

for i in range(len(items) + 1):
    print(items[i])          # IndexError on the last pass
@@@

Better still, iterate the list directly and avoid the indices entirely.

### The silently empty loop

@@@
for i in range(5, 1):        # empty, no error, body never runs
@@@

## 14. A complete worked program

@@@
# Reading validator
# Collects voltage readings until the user types done,
# then reports count, average, range, and how many were out of spec.

UPPER_LIMIT = 5.0
LOWER_LIMIT = 0.0

readings = []

while True:
    raw = input("Reading in volts, or 'done': ").strip().lower()
    if raw == "done":
        break
    if not raw:
        continue
    if not raw.replace(".", "", 1).isdigit():
        print("  Not a number, ignored")
        continue
    readings.append(float(raw))

if not readings:
    print("No readings entered")
else:
    total = 0
    out_of_spec = 0
    highest = readings[0]
    lowest = readings[0]

    for reading in readings:
        total += reading
        if reading > UPPER_LIMIT or reading < LOWER_LIMIT:
            out_of_spec += 1
        if reading > highest:
            highest = reading
        if reading < lowest:
            lowest = reading

    print(f"Count:   {len(readings)}")
    print(f"Average: {total / len(readings):.3f} V")
    print(f"Range:   {lowest:.3f} to {highest:.3f} V")
    print(f"Out of spec: {out_of_spec}")
@@@

Every pattern from section 12 appears here: a sentinel while loop, continue for skipping bad input, an accumulator for the total, a counter for out-of-spec values, and two max/min trackers seeded from the first element.

## 15. Common mistakes

- Missing colon on a header line
- Inconsistent indentation, especially tabs mixed with spaces
- Threshold chains ordered from least restrictive to most
- Off-by-one in range from forgetting the stop is excluded
- Infinite while loops from never updating the condition variable
- Initializing an accumulator inside the loop
- Seeding a maximum tracker with 0 instead of the first element
- Removing from a list while iterating over it
- Writing "else if" instead of elif

## 16. Practice

1. Ask for a number and print whether it is positive, negative, or zero.
2. Print every even number from 0 to 20 using range with a step, not an if.
3. Sum the numbers 1 through 100 and print the total. It should be 5050.
4. Ask for numbers until the user types "done", then print how many and their average.
5. Print a 5 by 5 multiplication table, aligned in columns.
6. Given a list of voltage readings, print each one over 5.0 along with its index.
7. Find the largest value in a list without using max(), and make it work when all values are negative.
8. Ask for a number and print whether it is prime, using a loop and a loop else clause.
9. Count vowels in a sentence.
10. Print a countdown from 10 to 1, then "Go".
11. Debug this and say exactly what is wrong:

@@@
count = 0
while count < 5
    print(count)
count = count + 1
@@@

1. Predict the output before running:

@@@
for i in range(3, 0, -1):
    print(i)
print(len(range(1, 11)))
print(list(range(5, 1)))
for i in range(2):
    for j in range(3):
        print(i, j, end="  ")
@@@

## 17. Answers to the tricky ones

Problem 7: seed from the first element.

@@@
largest = readings[0]
for reading in readings:
    if reading > largest:
        largest = reading
@@@

Problem 8: the loop else is exactly right here.

@@@
number = int(input("Number: "))
if number < 2:
    print("Not prime")
else:
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            print(f"Not prime, divisible by {divisor}")
            break
    else:
        print("Prime")
@@@

Only testing up to the square root is the standard optimization: if a factor exists above it, its partner is below it.

Problem 11: three separate faults. The while header is missing its colon. The increment is outside the loop body, so count never changes and the loop is infinite. And even if it were indented, printing before incrementing gives 0 through 4, which may or may not be what was wanted.

Problem 12 answers: 3 2 1 on separate lines, then 10, then an empty list, then "0 0  0 1  0 2  1 0  1 1  1 2".

## 18. Before moving on

[] I can write a for header and a while header from memory, colons included
[] I know exactly what range(2, 10, 3) and range(10, 0, -1) produce
[] I can explain short-circuit evaluation and use it as a guard
[] I can list the falsy values and know when "if value:" is the wrong test
[] I know the difference between break and continue
[] I can use the loop else clause and say when it runs
[] I can write all five loop patterns from section 12 without thinking
[] I know why removing from a list while iterating skips elements
[] I got all four predictions in problem 12 right
[] I have drilled the "Python 3" deck at least once


---

## Unit 4 — Functions & Scope

## 0. Overview

!! FULL LESSON. Covers how a call actually works, return versus print, every argument form, scope and the LEGB rule, the mutable default trap, docstrings, lambda, and the main guard. Pairs with the "Python 4" deck. Budget about 2.5 hours.

## 1. Why functions exist

Three reasons, in the order they will matter to you.

**Testing.** A function can be run on its own with known inputs. Forty lines of inline code cannot be checked without running the whole program.

**Reuse.** Copying logic means fixing the same bug in four places, and forgetting one.

**Naming.** calculate_parallel_resistance() explains itself. The arithmetic inline does not, not in three weeks and not to a grader.

There is a fourth that arrives later: functions are the unit you reason about. Once a function is correct you stop thinking about its insides. That is the only way a large program stays manageable.

## 2. Defining and calling

@@@
def add(a, b):
    return a + b

result = add(3, 5)
print(result)          # 8
@@@

The def line ends in a colon; the body is indented. Nothing happens when you define a function. The body runs only when you call it.

Definition must come before the call in execution order:

@@@
print(add(1, 2))       # NameError: name 'add' is not defined
def add(a, b):
    return a + b
@@@

The usual arrangement is all functions at the top, then the code that calls them at the bottom.

## 3. What a call actually does

Understanding the sequence prevents most of the confusion later.

@@@
def double(x):
    return x * 2

value = double(21)
@@@

1. Python evaluates the argument, 21.
2. It creates a new local namespace for this call.
3. It binds the parameter name x to 21 inside that namespace.
4. It runs the body.
5. return hands a value back and destroys the local namespace.
6. The returned value replaces the call expression, so value becomes 42.

Step 5 is why locals disappear. The namespace is created per call and thrown away at the end.

## 4. return versus print

!! The single most common confusion in this unit, and it survives well past the beginner stage. print DISPLAYS a value to a human. return HANDS a value back to the code that called the function. They are not alternatives.

@@@
def bad_add(a, b):
    print(a + b)       # shows it, gives back nothing

def good_add(a, b):
    return a + b       # gives it back

x = bad_add(3, 5)      # prints 8, then x is None
y = good_add(3, 5)     # y is 8, nothing printed
@@@

Watch what happens next:

@@@
print(bad_add(3, 5) * 2)
@@@

@@@
8
TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'
@@@

The 8 appears because print ran. Then the function returned None, and None times 2 is an error. That two-line output, a correct-looking number followed by a NoneType error, is the fingerprint of this mistake.

**Rule:** functions that compute should return. Only the top level of your program should print.

### Every function returns something

A function with no return statement returns None. So does a bare return with no value.

@@@
def show(x):
    print(x)

result = show(5)       # prints 5
print(result)          # None
@@@

Methods that modify in place follow this rule too, which is why "readings = readings.sort()" destroys your list. Unit 5 covers that.

### return exits immediately

@@@
def classify(n):
    if n > 0:
        return "positive"
    if n < 0:
        return "negative"
    return "zero"
@@@

No elif needed. Once return fires, the function is over, so the remaining lines are unreachable for that path. This early-return style is usually clearer than nesting.

## 5. Parameters versus arguments

The names in the def header are **parameters**. The values you pass are **arguments**. Error messages and documentation use the right word, so learn it.

@@@
def greet(name):           # name is a parameter
    return f"Hello, {name}"

greet("Rehan")             # "Rehan" is an argument
@@@

### Positional arguments

Matched by position, left to right.

@@@
def divide(numerator, denominator):
    return numerator / denominator

divide(10, 2)     # 5.0
divide(2, 10)     # 0.2 — order matters and there is no warning
@@@

### Keyword arguments

Matched by name, so order stops mattering.

@@@
divide(numerator=10, denominator=2)
divide(denominator=2, numerator=10)     # identical
@@@

Use keywords when a call has several arguments of the same type. Compare:

@@@
make_resistor(1000, 0.05, 0.25)
make_resistor(value=1000, tolerance=0.05, power=0.25)
@@@

The second is self-documenting. The first requires you to remember the order.

!! Positional arguments must come before keyword arguments in a call. divide(numerator=10, 2) is a SyntaxError.

### Default parameters

@@@
def greet(name="World"):
    return f"Hello, {name}"

greet()            # "Hello, World"
greet("Rehan")     # "Hello, Rehan"
@@@

Parameters with defaults must come AFTER those without:

@@@
def f(a=1, b):     # SyntaxError: parameter without a default follows one with a default
@@@

That rule exists because otherwise a single positional argument would be ambiguous.

### The mutable default trap

!! Never use a list, dict, or set as a default value. The default is created ONCE when the function is defined, not each time it is called, so it persists between calls.

@@@
def add_reading(value, log=[]):
    log.append(value)
    return log

print(add_reading(1))    # [1]
print(add_reading(2))    # [1, 2]   the same list, still there
print(add_reading(3))    # [1, 2, 3]
@@@

The fix is the standard None sentinel:

@@@
def add_reading(value, log=None):
    if log is None:
        log = []
    log.append(value)
    return log
@@@

Now a fresh list is created per call. Immutable defaults, meaning numbers, strings, tuples, True, False, and None, are always safe.

## 6. Returning several values

@@@
def series_and_parallel(r1, r2):
    series = r1 + r2
    parallel = (r1 * r2) / (r1 + r2)
    return series, parallel

total, equivalent = series_and_parallel(100, 220)
print(f"{total} ohms series, {equivalent:.1f} ohms parallel")
@@@

You are returning one TUPLE and unpacking it on the other side. Catch it in a single variable and you can see that:

@@@
both = series_and_parallel(100, 220)
print(both)          # (320, 68.75)
print(type(both))    # <class 'tuple'>
@@@

Unpacking requires matching counts:

@@@
a, b, c = series_and_parallel(100, 220)
@@@

@@@
ValueError: not enough values to unpack (expected 3, got 2)
@@@

## 7. Variable numbers of arguments

@@@
def total(*values):
    return sum(values)

total(1, 2, 3)          # 6
total(1, 2, 3, 4, 5)    # 15
total()                 # 0
@@@

Inside the function, values is a TUPLE of everything passed positionally.

@@@
def configure(**settings):
    for key, value in settings.items():
        print(f"{key} = {value}")

configure(voltage=5, current=0.02)
@@@

Inside, settings is a DICT. The names args and kwargs are convention rather than syntax, but use them; everyone expects them.

Combined, with the required order:

@@@
def report(title, *values, **options):
    ...
@@@

A practical example:

@@@
def parallel(*resistances):
    """Return the equivalent parallel resistance of any number of resistors."""
    if not resistances:
        return 0
    reciprocal_sum = 0
    for r in resistances:
        reciprocal_sum += 1 / r
    return 1 / reciprocal_sum

parallel(100, 220, 470)      # about 57.7
@@@

## 8. Scope

A name created inside a function exists only inside it.

@@@
def compute():
    temp = 42
    return temp

compute()
print(temp)
@@@

@@@
NameError: name 'temp' is not defined
@@@

### The LEGB rule

Python resolves a name by searching four scopes in order:

1. **Local** — inside the current function
2. **Enclosing** — inside any function wrapping this one
3. **Global** — at module level, the top of your file
4. **Built-in** — len, print, sum, and the rest

The first match wins. This is why naming a variable "list" breaks list(): your global shadows the built-in.

### Reading versus assigning

Functions can READ an outer variable freely:

@@@
LIMIT = 100

def check(x):
    return x > LIMIT      # fine
@@@

But assigning anywhere in a function makes that name local for the WHOLE function, including lines before the assignment:

@@@
count = 0

def increment():
    count = count + 1     # UnboundLocalError
@@@

@@@
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
@@@

Python scans the function body first, sees "count =", decides count is local, and then the right-hand side tries to read a local that has no value yet.

### global, and why you should not need it

@@@
count = 0

def increment():
    global count
    count += 1
@@@

This works. It is also usually a sign the design is wrong, because the function now has an invisible effect on the outside world, which makes it hard to test and hard to reason about.

The better shape passes the value in and hands it back:

@@@
def increment(count):
    return count + 1

count = increment(count)
@@@

Explicit, testable, no hidden state. Reach for global only when there is genuinely no alternative.

### Mutation is not assignment

This distinction catches people. You cannot ASSIGN to an outer name without global, but you can MUTATE an outer object freely:

@@@
readings = []

def record(value):
    readings.append(value)     # works — no assignment to the name
@@@

append changes the object the name points at. It never rebinds the name, so the rule does not apply.

## 9. Docstrings

@@@
def parallel_resistance(r1, r2):
    """Return the equivalent resistance of r1 and r2 in parallel, in ohms."""
    return (r1 * r2) / (r1 + r2)
@@@

A triple-quoted string as the FIRST line of the body. Not a comment above the def, which does not attach to the function.

@@@
print(parallel_resistance.__doc__)
help(parallel_resistance)
@@@

State what it returns and in what units. Units are the part people skip and then regret at 2am.

For longer functions:

@@@
def read_log(path, skip_header=True):
    """Read a measurement log and return a list of (name, value) tuples.

    path: path to the CSV file
    skip_header: whether to discard the first line
    Raises FileNotFoundError if the path does not exist.
    """
@@@

## 10. lambda

A one-expression anonymous function.

@@@
square = lambda x: x ** 2      # legal, but just write a def
@@@

The real use is as an argument to something else:

@@@
readings.sort(key=lambda r: r[1])            # sort by second element
components.sort(key=lambda c: c.value)       # sort by an attribute
sorted(names, key=lambda n: n.lower())       # case-insensitive sort
@@@

A lambda holds one expression and cannot contain statements, so no if blocks, no loops, no assignments. If it will not fit on one readable line, write a def.

## 11. The main guard

@@@
def main():
    readings = collect()
    report(readings)

if __name__ == "__main__":
    main()
@@@

When a file is run directly, Python sets __name__ to "__main__". When it is imported by another file, __name__ becomes the module name instead. So this guard runs main() on direct execution and stays quiet on import.

Two underscores on each side of both name and main. Getting the count wrong produces a guard that silently never fires.

## 12. Designing a function well

**One job.** If the docstring needs the word "and", split it.

**Name it as an action.** Functions do things, so use verbs: calculate_average, read_sensor_log, is_within_tolerance. A function called data is a warning sign.

**Boolean functions read as questions.** is_valid, has_errors, exceeds_limit. Then "if is_valid(row):" reads as English.

**Keep the parameter list short.** More than four or five arguments usually means related values should be grouped, which is a hint toward Unit 5 and Unit 7.

**Return rather than print.** Then the caller decides what to do with the result.

## 13. A complete worked program

@@@
# Voltage divider designer
# Given a supply, a target output, and a chosen lower resistor,
# reports the upper resistor needed and checks it against E12 stock values.

E12 = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82]

def divider_output(v_in, r1, r2):
    """Return the output voltage of a divider, in volts."""
    return v_in * r2 / (r1 + r2)

def required_r1(v_in, v_out, r2):
    """Return the upper resistor needed to hit v_out, in ohms."""
    if v_out >= v_in:
        raise ValueError("A divider cannot raise voltage")
    return r2 * (v_in - v_out) / v_out

def nearest_e12(value):
    """Return the closest standard E12 resistor value at or above 10 ohms."""
    best = None
    best_error = None
    decade = 1
    while decade <= 1000000:
        for base in E12:
            candidate = base * decade
            error = abs(candidate - value)
            if best_error is None or error < best_error:
                best = candidate
                best_error = error
        decade *= 10
    return best

def main():
    v_in = float(input("Supply voltage: "))
    v_out = float(input("Target output: "))
    r2 = float(input("Lower resistor in ohms: "))

    r1 = required_r1(v_in, v_out, r2)
    r1_real = nearest_e12(r1)
    actual = divider_output(v_in, r1_real, r2)

    print(f"Ideal R1:    {r1:.1f} ohms")
    print(f"Nearest E12: {r1_real} ohms")
    print(f"Actual out:  {actual:.3f} V")
    print(f"Error:       {abs(actual - v_out) / v_out:.2%}")

if __name__ == "__main__":
    main()
@@@

Read what each function does and notice that each does exactly one thing, each returns rather than prints, each has a docstring naming its units, and main() is the only place that talks to the user. That separation is what makes the first three testable on their own.

## 14. Common mistakes, with the actual error text

**Printing where you should return** No error. You get None back and hit a NoneType error later, often far from the cause.

**Forgetting the parentheses on a call**

@@@
result = add
print(result)     # <function add at 0x7f...>
@@@

You assigned the function itself rather than calling it.

**Wrong argument count**

@@@
TypeError: add() missing 1 required positional argument: 'b'
TypeError: add() takes 2 positional arguments but 3 were given
@@@

**Assigning to an outer variable**

@@@
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
@@@

**Mutable default** No error. Data leaks between calls and looks like a logic bug.

**Unpacking the wrong number of returns**

@@@
ValueError: not enough values to unpack (expected 3, got 2)
@@@

## 15. Practice

1. Write is_even(number) returning True or False, then use it in a loop over 1 to 20.
2. Write celsius_to_fahrenheit(celsius) with a docstring, and print a table from 0 to 100 in steps of 10.
3. Write statistics(values) returning minimum, maximum, and mean as three values, and unpack them at the call site.
4. Write voltage_divider(v_in, r1, r2) returning v_out, with a sensible default for r2.
5. Write count_vowels(text) using a loop, then rewrite the body as a single expression.
6. Write parallel(*resistances) taking any number of resistors.
7. Write is_within_tolerance(measured, nominal, tolerance) returning True or False, and name it so the call site reads as English.
8. Explain in one sentence why this prints None:

@@@
def double(x):
    print(x * 2)

print(double(4))
@@@

1. Predict the output before running each:

@@@
def f(a, b=2):
    return a * b
print(f(3))
print(f(3, 4))
print(f(b=4, a=3))

def g(items=[]):
    items.append(1)
    return items
print(g())
print(g())

x = 10
def h():
    x = 20
h()
print(x)
@@@

## 16. Answers to the tricky ones

Problem 3: return three values, unpack three.

@@@
def statistics(values):
    """Return the minimum, maximum, and mean of a list of numbers."""
    return min(values), max(values), sum(values) / len(values)

low, high, mean = statistics(readings)
@@@

Problem 5: the one-expression version counts truthy tests.

@@@
def count_vowels(text):
    """Return the number of vowels in text, case-insensitively."""
    return sum(1 for c in text.lower() if c in "aeiou")
@@@

Problem 8: double prints but does not return, so it hands back None, and the outer print displays that None. Output is 8 then None.

Problem 9 answers: 6, 12, 12, then [1] and [1, 1] because of the mutable default, then 10 because the assignment inside h created a local and never touched the global.

If the [1, 1] surprised you, reread section 5. That trap bites in real code precisely because it produces no error.

## 17. Before moving on

[] I can state the difference between return and print in one sentence
[] I know every function returns something, and what a bare def returns
[] I can name the six steps of what a call actually does
[] I can use positional, keyword, and default parameters correctly
[] I know why a mutable default is a trap and can write the None-sentinel fix
[] I can return several values and unpack them
[] I can state the LEGB rule and explain UnboundLocalError
[] I know why mutating an outer list works but assigning to an outer name does not
[] I can write a docstring that names its units
[] I got all seven predictions in problem 9 right
[] I have drilled the "Python 4" deck at least once


---

## Unit 5 — Lists, Tuples, Dicts & Sets

## 0. Overview

!! FULL LESSON. Covers all four collections, every method that matters, references versus copies, comprehensions, nesting, and the judgement of which structure to reach for. Pairs with the "Python 5" deck. Budget about 3 hours. This is the longest unit and the one that pays off most.

## 1. Four containers, four jobs

- **list** — ordered, changeable, duplicates allowed. The default choice.
- **tuple** — ordered, duplicates allowed, CANNOT be changed.
- **dict** — key to value pairs, looked up by key rather than position.
- **set** — unordered, no duplicates, fast membership tests.

Choosing correctly is worth more marks than reciting methods, and section 12 covers the decision directly.

## 2. Lists

@@@
readings = [3.2, 4.8, 3.2, 5.1]
empty = []
mixed = [1, "two", 3.0, True]     # legal, rarely a good idea
@@@

Indexing and slicing work exactly as they do on strings, so Unit 2 transfers directly:

@@@
readings[0]       # 3.2
readings[-1]      # 5.1
readings[1:3]     # [4.8, 3.2]
readings[::-1]    # reversed copy
len(readings)     # 4
@@@

The difference from strings is that lists are MUTABLE:

@@@
readings[0] = 9.9        # legal
readings[1:3] = [1, 2]   # slice assignment also works
@@@

## 3. List methods, and what each returns

@@@
readings.append(6.0)        # add one item to the end          -> None
readings.extend([7, 8])     # add several items                -> None
readings.insert(0, 1.1)     # insert at a position             -> None
readings.pop()              # remove and RETURN the last item  -> the item
readings.pop(0)             # remove and return item at index 0 -> the item
readings.remove(3.2)        # delete the first matching VALUE  -> None
readings.sort()             # sort IN PLACE                    -> None
readings.reverse()          # reverse IN PLACE                 -> None
readings.clear()            # empty it                         -> None
readings.count(3.2)         # occurrences                      -> int
readings.index(4.8)         # index of first match             -> int
readings.copy()             # shallow copy                     -> new list
@@@

!! Almost everything that modifies a list returns None. The exception is pop, which returns what it removed. Assigning the result of the others destroys your data:

@@@
readings = readings.sort()     # readings is now None
readings = readings.append(5)  # readings is now None
@@@

That mistake produces no error at the time. It surfaces later as "AttributeError: 'NoneType' object has no attribute ...", which is why Unit 9 flags NoneType errors as usually meaning exactly this.

### sort versus sorted

@@@
readings.sort()                     # changes readings, returns None
new_list = sorted(readings)         # readings untouched, returns a new list
sorted(readings, reverse=True)      # descending
sorted(words, key=len)              # sort by length
sorted(pairs, key=lambda p: p[1])   # sort by second element
@@@

Use sort when you own the list and want it ordered. Use sorted when you need an ordered view but must leave the original alone.

### remove versus pop versus del

@@@
readings.remove(3.2)     # by VALUE, first match only, ValueError if absent
readings.pop(2)          # by INDEX, returns the item
del readings[2]          # by INDEX, returns nothing
del readings[1:3]        # deletes a slice
@@@

Mixing up remove and pop is common: one takes a value, the other an index. remove(2) on [10, 20, 30] raises ValueError because there is no item equal to 2.

## 4. Built-ins that work on lists

@@@
len(readings)
sum(readings)
min(readings)      max(readings)
sorted(readings)   reversed(readings)
any(readings)      # True if any element is truthy
all(readings)      # True if every element is truthy
@@@

any and all are underused. They collapse a whole flag loop:

@@@
if any(r > LIMIT for r in readings):
    print("At least one over limit")

if all(r >= 0 for r in readings):
    print("No negative readings")
@@@

## 5. References and copies

This is the highest-value section in the unit.

@@@
a = [1, 2, 3]
b = a               # NOT a copy
b.append(4)
print(a)            # [1, 2, 3, 4]
@@@

Assignment copies the REFERENCE, not the data. Both names point at the same list object. This is the same model from Unit 1, and here it becomes visible because lists can be changed in place.

If you know pointers from C, this is exactly that: you copied the pointer, not the array.

Real copies:

@@@
b = a.copy()
b = a[:]
b = list(a)
@@@

All three produce a new list. Check with is, which compares identity rather than value:

@@@
b = a
print(b is a)        # True — same object
b = a.copy()
print(b is a)        # False
print(b == a)        # True — equal contents, different objects
@@@

### Shallow versus deep

A copy is SHALLOW: the outer list is new, but the inner objects are shared.

@@@
grid = [[1, 2], [3, 4]]
copy = grid.copy()
copy[0].append(99)
print(grid)          # [[1, 2, 99], [3, 4]] — the inner list was shared
@@@

For nested structures you need a deep copy:

@@@
import copy
real_copy = copy.deepcopy(grid)
@@@

You will rarely need this in a small script, but knowing why a shallow copy failed you is worth the paragraph.

### The multiplication trap

@@@
grid = [[0] * 3] * 3      # BROKEN
grid[0][0] = 1
print(grid)               # [[1,0,0],[1,0,0],[1,0,0]] — three references to ONE row
@@@

The correct way builds a new inner list per row:

@@@
grid = [[0] * 3 for _ in range(3)]
@@@

## 6. Comprehensions

A compact way to build a list from another sequence.

@@@
squares = [x ** 2 for x in range(10)]
above = [r for r in readings if r > 4.0]
labels = [f"R{i}" for i in range(1, 5)]
cleaned = [line.strip() for line in lines]
@@@

Read the shape as: EXPRESSION for ITEM in SEQUENCE if CONDITION.

Every comprehension has an equivalent loop, and writing the loop first is a fine way to learn:

@@@
above = []
for r in readings:
    if r > 4.0:
        above.append(r)
@@@

The condition can also go in the expression, which is a different thing:

@@@
[r if r > 0 else 0 for r in readings]     # replaces negatives with 0, keeps length
[r for r in readings if r > 0]            # removes negatives, shortens the list
@@@

The first is a conditional expression inside the output; the second is a filter. Know which you want.

!! Use a comprehension when it fits on one readable line. When it needs two conditions and a nested loop, write the loop. Compressed code that nobody can read, including you next month, is not an improvement.

Dict and set comprehensions exist too:

@@@
{name: len(name) for name in names}
{c for c in text if c.isalpha()}
@@@

## 7. Tuples

Ordered, allow duplicates, immutable.

@@@
point = (3, 7)
single = (5,)        # the trailing comma is required
empty = ()
bare = 3, 7          # parentheses are optional — this is still a tuple
@@@

@@@
point[0]         # 3
point[0] = 9     # TypeError: 'tuple' object does not support item assignment
@@@

### Why bother

**Guarantee.** A tuple cannot be modified, so passing one around means nobody downstream can change it. That is a feature, not a limitation.

**Dictionary keys.** Lists cannot be dict keys; tuples can, because they are immutable and therefore hashable.

@@@
grid = {(0, 0): "origin", (1, 2): "point A"}
@@@

**Multiple returns.** Every function returning several values is returning a tuple, as Unit 4 showed.

### Unpacking

@@@
x, y = point
name, value = ("R1", 1000)
a, b = b, a                       # the swap, which is tuple packing and unpacking

first, *rest = [1, 2, 3, 4]       # first is 1, rest is [2, 3, 4]
*most, last = [1, 2, 3, 4]        # most is [1, 2, 3], last is 4
@@@

The starred form is genuinely useful for splitting a header off a list of rows.

## 8. Dictionaries

Key to value pairs. Modern Python preserves insertion order.

@@@
component = {"name": "R1", "value": 1000, "tolerance": 0.05}
empty = {}
@@@

@@@
component["name"]              # "R1"
component["power"] = 0.25      # add a new key, or overwrite an existing one
del component["tolerance"]     # remove a key
"value" in component           # True — checks KEYS, not values
len(component)                 # number of pairs
@@@

Keys must be immutable: strings, numbers, and tuples work; lists do not.

### Missing keys

@@@
component["power"]
@@@

@@@
KeyError: 'power'
@@@

When absence is acceptable, use get:

@@@
component.get("power")          # None if missing
component.get("power", 0.25)    # 0.25 if missing
@@@

Related methods:

@@@
component.setdefault("power", 0.25)   # get it, or insert the default and return it
component.pop("power", None)          # remove and return, default if missing
component.update({"value": 2200})     # merge another dict in
@@@

### Iterating

@@@
for key in component:                     # keys, the default
    print(key)

for value in component.values():
    print(value)

for key, value in component.items():      # both — use this most
    print(f"{key}: {value}")
@@@

Note that "for x in some_dict" gives you the KEYS, not the pairs. Forgetting that is a common slip.

### The counting pattern

Memorize this shape. It appears constantly.

@@@
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
@@@

get with a default of 0 handles the first sighting of each word without a separate "if key in counts" check.

### The grouping pattern

Equally common, and the core of your November portfolio piece:

@@@
by_component = {}
for name, value in readings:
    if name not in by_component:
        by_component[name] = []
    by_component[name].append(value)
@@@

Or more compactly with setdefault:

@@@
by_component.setdefault(name, []).append(value)
@@@

## 9. Nesting

Real data nests. Read the access left to right.

@@@
inventory = {
    "R1": {"value": 1000, "count": 42},
    "C1": {"value": 0.0001, "count": 7},
}

inventory["R1"]["count"]         # 42

for name, data in inventory.items():
    print(f"{name}: {data['count']} in stock at {data['value']}")
@@@

Note the inner quotes: inside an f-string using double quotes, the dictionary key needs single quotes.

A list of dicts is just as common:

@@@
components = [
    {"name": "R1", "value": 1000},
    {"name": "C1", "value": 0.0001},
]

for c in components:
    print(c["name"], c["value"])

total = sum(c["value"] for c in components)
@@@

## 10. Sets

Unordered, unique, and very fast for membership.

@@@
unique = set(readings)        # duplicates removed
unique.add(7.5)
unique.discard(3.2)           # no error if absent
unique.remove(3.2)            # KeyError if absent
3.2 in unique                 # fast, regardless of size
@@@

!! An empty set is set(), not {}. Braces with nothing inside create an empty DICT.

Set operations, which map directly onto real questions:

@@@
a = {1, 2, 3}
b = {3, 4, 5}

a | b        # union         {1,2,3,4,5}   in either
a & b        # intersection  {3}           in both
a - b        # difference    {1,2}         in a but not b
a ^ b        # symmetric     {1,2,4,5}     in exactly one
@@@

"Which components appear in both lists" is an intersection. "Which are in the order but not in stock" is a difference. Recognizing that saves you writing a nested loop.

### Why membership is fast

A set uses hashing: checking "is x in here" takes roughly constant time no matter how large the set is. Checking membership in a LIST scans it, so it gets slower as the list grows.

For a hundred items nobody notices. For a hundred thousand inside a loop, the difference is a program that finishes and one that does not.

Note that set() loses order and duplicates. To dedupe while PRESERVING order you need a different approach:

@@@
seen = set()
unique = []
for item in items:
    if item not in seen:
        seen.add(item)
        unique.append(item)
@@@

## 11. Common errors, with the actual text

@@@
IndexError: list index out of range
@@@

Usually len(items) used where len(items) - 1 was meant.

@@@
KeyError: 'power'
@@@

A dict key that is not there. Use .get with a default.

@@@
ValueError: list.remove(x): x not in list
@@@

remove takes a value, not an index.

@@@
TypeError: unhashable type: 'list'
@@@

You tried to use a list as a dict key or put it in a set. Use a tuple.

@@@
AttributeError: 'NoneType' object has no attribute 'append'
@@@

You assigned the result of sort() or append() earlier.

@@@
TypeError: 'dict_keys' object is not subscriptable
@@@

d.keys() is a view, not a list. Wrap it in list() if you need indexing.

## 12. Choosing the right structure

Ask in this order:

1. **Do I look items up by a meaningful name rather than a position?** Use a dict. If you are scanning a list to find the entry whose first field matches, a dict was the right structure and it will also be faster.
2. **Do I only care whether something is present, and want no duplicates?** Use a set.
3. **Must this group of values never change?** Use a tuple.
4. **Otherwise** use a list.

!! This judgement is worth more than method recall. The clearest tell is a loop that searches a list for a matching key. That is a dict lookup written the long way.

## 13. A complete worked program

@@@
# Component stock report
# Reads name and value pairs, groups them, and reports per component.

def group_readings(pairs):
    """Group (name, value) pairs into a dict of name -> list of values."""
    grouped = {}
    for name, value in pairs:
        grouped.setdefault(name, []).append(value)
    return grouped

def summarise(values):
    """Return count, minimum, maximum, and mean for a list of numbers."""
    return len(values), min(values), max(values), sum(values) / len(values)

def main():
    readings = [
        ("R1", 998), ("R2", 221), ("R1", 1004),
        ("C1", 0.98), ("R2", 219), ("R1", 1001),
    ]

    grouped = group_readings(readings)

    print(f"{'Part':<8}{'N':>4}{'Min':>10}{'Max':>10}{'Mean':>10}")
    for name in sorted(grouped):
        count, low, high, mean = summarise(grouped[name])
        print(f"{name:<8}{count:>4}{low:>10.2f}{high:>10.2f}{mean:>10.2f}")

    all_names = set(name for name, _ in readings)
    expected = {"R1", "R2", "C1", "L1"}
    missing = expected - all_names
    if missing:
        print(f"Missing from this batch: {sorted(missing)}")

if __name__ == "__main__":
    main()
@@@

Every structure appears with a reason: tuples for the fixed pairs, a dict for grouping by name, lists for the values per group, and a set difference to find what was expected but never seen.

## 14. Practice

1. Given a list of numbers, print the largest without using max().
2. Remove duplicates from a list while PRESERVING the original order.
3. Count how many times each letter appears in a word and print the results sorted by letter.
4. Build a dictionary of five components with value and count, then print a formatted report.
5. Given two lists, print the values in both, then those in only the first.
6. Write a comprehension producing the squares of every odd number from 1 to 20.
7. Given a list of (name, voltage) tuples, print the name with the highest voltage.
8. Given a list of dicts each with "name" and "value", sort by value descending and print the top three.
9. Group a list of (course, grade) pairs into a dict of course to list of grades, then print each average.
10. Predict the output before running:

@@@
a = [1, 2, 3]
b = a
b.append(4)
print(a)

c = [1, 2, 3]
d = c.copy()
d.append(4)
print(c)

nums = [3, 1, 2]
print(nums.sort())
print(nums)

d2 = {"a": 1}
print(d2.get("b", 0))
print(len({1, 2, 2, 3, 3, 3}))
print(type({}))

grid = [[0] * 2] * 2
grid[0][0] = 9
print(grid)
@@@

## 15. Answers to the tricky ones

Problem 2: a set for the fast check, a list for the order.

@@@
seen = set()
unique = []
for item in items:
    if item not in seen:
        seen.add(item)
        unique.append(item)
@@@

Problem 7: track the best as you go, seeded from the first element.

@@@
best_name, best_voltage = pairs[0]
for name, voltage in pairs:
    if voltage > best_voltage:
        best_name, best_voltage = name, voltage
@@@

Or in one line, once you trust it: max(pairs, key=lambda p: p[1])

Problem 9: group first, then summarise. Same shape as the worked program.

Problem 10 answers, in order: [1, 2, 3, 4] because b is a, then [1, 2, 3] because d was a copy, then None then [1, 2, 3] because sort returns None, then 0, then 3, then class dict, then [[9, 0], [9, 0]] because the row was one object repeated.

If the last one surprised you, reread section 5. It catches people in real code because it produces no error.

## 16. Before moving on

[] I know which list methods return None and which return a value
[] I can state the difference between sort() and sorted() and when each is right
[] I can explain why b = a does not copy, and give three ways that do
[] I know why [[0] * 3] * 3 is broken
[] I can write a comprehension with a filter, and say how it differs from a conditional expression
[] I know why a tuple can be a dict key and a list cannot
[] I can write the dict counting pattern and the grouping pattern from memory
[] I know that "for x in some_dict" gives keys, and how to get pairs
[] I can state when a set beats a list and why membership is faster
[] I can justify choosing a dict over a list in one sentence
[] I got all eight predictions in problem 10 right
[] I have drilled the "Python 5" deck at least once


---

## Unit 6 — Files & Exceptions

## 0. Overview

!! FULL LESSON. Covers file modes, all three reading styles, writing, manual CSV parsing, the full try structure, choosing exceptions, raising your own, and a production-grade reader. Pairs with the "Python 6" deck. Budget about 2.5 hours. This is where your programs stop being toys.

## 1. Opening a file

@@@
with open("data.txt", "r") as f:
    contents = f.read()
# the file is closed here, automatically
@@@

The with-statement opens the file, binds it to f, runs the block, and closes it on the way out.

!! Always use with. The manual alternative is open() then close(), and close() gets skipped whenever an exception fires partway through, which is exactly when you most want the file released. A file left open can lose buffered writes.

@@@
# Fragile
f = open("data.txt", "r")
value = int(f.read())     # if this raises, close() never runs
f.close()
@@@

## 2. Modes

@@@
"r"    read, the default. FileNotFoundError if it does not exist.
"w"    write. CREATES the file, or ERASES an existing one.
"a"    append. Creates if needed, adds to the end.
"x"    exclusive create. Fails if the file already exists.
"r+"   read and write.
@@@

!! "w" truncates the file the instant you open it, before you write a single byte. Opening a data file in "w" by mistake is not recoverable. When you mean "add to this", the mode is "a".

Text mode is the default. Adding "b" gives binary, which you need for images and other non-text data.

## 3. Three ways to read

@@@
with open("data.txt", "r") as f:
    everything = f.read()          # ONE string, whole file
@@@

@@@
with open("data.txt", "r") as f:
    lines = f.readlines()          # list of strings, newlines INCLUDED
@@@

@@@
with open("data.txt", "r") as f:
    for line in f:                 # one line at a time
        print(line.strip())
@@@

**Prefer the third.** It never loads the whole file into memory, so it works identically on a ten-line file and a ten-million-line log. read() and readlines() both hold everything at once.

You can also read a single line, which is how you skip a header:

@@@
with open("readings.csv", "r") as f:
    header = f.readline()          # consume and discard the first line
    for line in f:
        ...
@@@

A file object is consumed as you read it. Reading to the end and then looping again gives you nothing, with no error. If you need a second pass, store the data or reopen the file.

### Newlines

Every line you read keeps its trailing newline character:

@@@
line = "3.5\n"
float(line)          # actually works, float tolerates whitespace
int("42\n")          # also works
"abc\n" == "abc"     # False — string comparison does NOT
@@@

Strip every line as a habit:

@@@
for line in f:
    line = line.strip()
    if not line:
        continue          # skip blank lines
@@@

## 4. Writing

@@@
with open("report.txt", "w") as f:
    f.write("Component report\n")
    f.write(f"Total readings: {count}\n")
@@@

!! write() does NOT add a newline. print() does. Forgetting this produces one enormous run-on line, and it is the most common file-writing bug.

write takes a string only:

@@@
f.write(42)
@@@

@@@
TypeError: write() argument must be str, not int
@@@

Use str() or an f-string. To write several lines at once:

@@@
f.writelines(line + "\n" for line in rows)
@@@

You can also redirect print into a file, which handles newlines for you:

@@@
with open("report.txt", "w") as f:
    print("Component report", file=f)
    print(f"Total: {count}", file=f)
@@@

## 5. Paths

@@@
open("data.txt")              # relative to the CURRENT WORKING DIRECTORY
open("data/readings.csv")     # a subfolder
open("/home/rehan/data.txt")  # absolute
@@@

FileNotFoundError very often means the file exists but you are running from a different folder than you think. Print your working directory when confused:

@@@
import os
print(os.getcwd())
@@@

On Windows, backslashes in paths need escaping or a raw string:

@@@
open("C:\\Users\\rehan\\data.txt")
open(r"C:\Users\rehan\data.txt")     # clearer
@@@

## 6. Parsing CSV by hand

Parse a CSV by hand at least once: doing it forces you to confront the messy rows. For real projects, the standard library's `csv` module does the splitting for you and copes with quoted fields that contain commas; Bridge 2 uses it.

@@@
with open("readings.csv", "r") as f:
    header = f.readline()
    for line in f:
        parts = line.strip().split(",")
        name = parts[0]
        voltage = float(parts[1])
        print(name, voltage)
@@@

That works on clean data. Real data breaks it in four ways:

1. A blank line, so parts is [""] and parts[1] raises IndexError
2. A row with a missing column, same problem
3. An empty field, so float("") raises ValueError
4. Text where a number should be, so float("n/a") raises ValueError

Strip each field as well as the line, since "a, b, c" leaves leading spaces:

@@@
parts = [p.strip() for p in line.strip().split(",")]
@@@

Which brings us to exceptions.

## 7. try and except

@@@
try:
    voltage = float(parts[1])
except ValueError:
    print("Not a number, skipping")
@@@

The try block holds code that might fail. The except block runs ONLY if the named exception occurs. If nothing goes wrong, except is skipped entirely.

Each kind of failure raises its own exception: `ValueError` for a conversion that cannot work, `ZeroDivisionError` for dividing by zero, `FileNotFoundError` for a file that is not there. Name the one you expect.

### Catch specific exceptions

@@@
# Bad
try:
    voltage = float(parts[1])
except:
    pass

# Good
try:
    voltage = float(parts[1])
except ValueError:
    continue
@@@

!! A bare "except:" catches EVERYTHING, including typos in your own code, KeyboardInterrupt when you press Ctrl+C, and MemoryError. You end up hiding bugs rather than handling one known failure. Name the exception you expect. If something else happens, you want to see the traceback.

"except Exception:" is a middle ground: it catches ordinary errors but leaves Ctrl+C alone. Still prefer naming the specific one.

### Several exceptions

@@@
try:
    voltage = float(parts[1])
except (ValueError, IndexError):
    continue
@@@

Or handle them differently:

@@@
try:
    voltage = float(parts[1])
except ValueError:
    print("Bad number")
except IndexError:
    print("Row too short")
@@@

Order matters when the exception types are related: Python takes the first matching except, so put the more specific one first.

### Capturing the exception object

@@@
try:
    value = int(user_input)
except ValueError as e:
    print(f"Could not convert: {e}")
@@@

The message is often specific enough to be worth printing.

## 8. else and finally

The full structure has four parts.

@@@
try:
    f = open("data.txt", "r")
except FileNotFoundError:
    print("No such file")
else:
    print("Opened fine")       # runs ONLY if no exception was raised
    f.close()
finally:
    print("Done")              # runs either way, always
@@@

- **else** is for code that should run on success but should not itself be protected. Keeping the try block small means you know exactly what raised.
- **finally** is for cleanup that must happen regardless. It runs even if the try block returns.

In practice, with-statements remove most of the need for finally.

## 9. Keep try blocks tight

@@@
# Bad — which line raised?
try:
    f = open(path)
    data = f.read()
    values = [float(x) for x in data.split(",")]
    average = sum(values) / len(values)
    f.close()
except:
    print("Something went wrong")
@@@

Four different failures, one useless message. Wrap only the line that can fail, and catch the specific error:

@@@
try:
    value = float(field)
except ValueError:
    print(f"Bad field: {field}")
    continue
@@@

## 10. Raising your own

@@@
def set_voltage(value):
    if value < 0:
        raise ValueError("Voltage cannot be negative")
    return value
@@@

Raise when a caller has handed you something impossible. Do not return a magic value like -1 and hope someone checks it; nobody checks it.

Pick the exception that fits: ValueError for a bad value, TypeError for a wrong type, KeyError for a missing key, and FileNotFoundError for a missing file.

You can also re-raise after logging:

@@@
try:
    process(row)
except ValueError:
    print(f"Failed on row {n}")
    raise                    # bare raise re-throws the current exception
@@@

## 11. The exceptions you will hit in file work

@@@
FileNotFoundError    wrong path, or running from a different folder
PermissionError      file open elsewhere, or read-only
IsADirectoryError    you gave a folder path
ValueError           float("abc"), or int on an empty string
IndexError           a row had fewer columns than you assumed
KeyError             a header name that is not there
UnicodeDecodeError   the file is not the text encoding you assumed
@@@

## 12. When NOT to use try

Exceptions are for exceptional conditions. If you can cheaply check first, check first.

@@@
# Fine
value = component.get("power", 0.25)

# Overkill
try:
    value = component["power"]
except KeyError:
    value = 0.25
@@@

But when the check would be as expensive as the operation, or when a race is possible, the try version is correct. Checking a file exists and then opening it leaves a gap where it could vanish; just open it and catch FileNotFoundError.

## 13. A production-grade reader

Put it all together. This is close to what your November portfolio piece needs.

@@@
def read_readings(path):
    """Read a measurement CSV and return a list of (name, value) tuples.

    Skips malformed rows and reports how many were skipped.
    Returns an empty list if the file cannot be opened.
    """
    readings = []
    skipped = 0

    try:
        with open(path, "r") as f:
            f.readline()                                  # discard the header
            for line_number, line in enumerate(f, start=2):
                line = line.strip()
                if not line:
                    continue                              # blank lines are not errors

                parts = [p.strip() for p in line.split(",")]
                if len(parts) < 2:
                    print(f"Line {line_number}: too few columns, skipped")
                    skipped += 1
                    continue

                name = parts[0]
                if not name:
                    print(f"Line {line_number}: missing name, skipped")
                    skipped += 1
                    continue

                try:
                    value = float(parts[1])
                except ValueError:
                    print(f"Line {line_number}: '{parts[1]}' is not a number, skipped")
                    skipped += 1
                    continue

                readings.append((name, value))

    except FileNotFoundError:
        print(f"No file at {path}")
        return []
    except PermissionError:
        print(f"Cannot read {path}, permission denied")
        return []

    if skipped:
        print(f"Skipped {skipped} malformed row(s), kept {len(readings)}")
    return readings
@@@

Points worth noticing:

- enumerate with start=2 gives real line numbers, because line 1 was the header. Telling someone "line 47 is bad" is useful; "a row was bad" is not.
- Blank lines use continue without counting as errors, because they are not.
- The inner try wraps ONLY the float call, so the message can name the offending field.
- Failures are REPORTED, not swallowed. Silent data loss is worse than a crash, because a crash tells you something happened.

## 14. Common mistakes

- Opening in "w" when you meant "a", erasing the file
- Forgetting to strip, so a trailing newline breaks a comparison
- Forgetting write() adds no newline
- A bare except hiding a real bug
- One giant try block, so you cannot tell what failed
- Assuming the file is in the current folder when it is not
- Reading a file twice without reopening, and silently getting nothing

## 15. Practice

1. Write a program that creates numbers.txt containing 1 to 20, one per line.
2. Read it back and print the sum. Handle the file not existing.
3. Read a text file and print line count, word count, and character count.
4. Make a CSV with deliberately broken rows: a blank line, a missing column, an empty field, and text where a number belongs. Write a reader that survives all four and reports each.
5. Write a function that appends a timestamped line to a log file each time it is called.
6. Write safe_divide(a, b) that returns None and prints a message rather than crashing.
7. Write a function that copies a file, line by line, converting each line to uppercase.
8. Write a function that reads a CSV and returns a dict of name to list of values, skipping bad rows.
9. Explain what is wrong with this and rewrite it properly:

@@@
try:
    f = open("data.txt")
    value = int(f.read())
except:
    pass
@@@

1. Predict what happens in each case:

@@@
# a) data.txt does not exist
with open("data.txt", "r") as f:
    print(f.read())

# b) data.txt contains "hello"
with open("data.txt", "w") as f:
    pass
print(open("data.txt").read())

# c)
with open("out.txt", "w") as f:
    f.write("a")
    f.write("b")
print(open("out.txt").read())
@@@

## 16. Answers to the tricky ones

Problem 6:

@@@
def safe_divide(a, b):
    """Return a / b, or None if b is zero."""
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
@@@

Though for this specific case a plain check is cleaner, and section 12 explains why:

@@@
if b == 0:
    return None
return a / b
@@@

Problem 9: four faults. The bare except hides everything including a typo in your own code. There is no with, so the file may never close. int() on a whole file's contents will fail on anything but a single bare number. And "pass" means a failure produces no output at all, so the program continues with value undefined and crashes later somewhere unrelated. Rewritten:

@@@
try:
    with open("data.txt") as f:
        value = int(f.read().strip())
except FileNotFoundError:
    print("data.txt not found")
    value = 0
except ValueError:
    print("data.txt did not contain a single integer")
    value = 0
@@@

Problem 10 answers: (a) FileNotFoundError, and the with-statement does not protect you, it only closes what it opened. (b) an empty string, because opening in "w" truncated the file even though nothing was written. (c) "ab" on one line with no newline between them.

## 17. Before moving on

[] I can write a with-statement header from memory
[] I know exactly what "w" does to an existing file, and when to use "a" instead
[] I know the three ways to read and why iterating the file object is usually best
[] I always strip lines read from a file
[] I know write() adds no newline and takes strings only
[] I catch specific exceptions and can explain why bare except is harmful
[] I keep try blocks tight enough to know what raised
[] I can explain when a plain check beats a try block
[] I can write a reader that survives all four kinds of malformed row and reports them
[] I got all three predictions in problem 10 right
[] I have drilled the "Python 6" deck at least once


---

## Unit 7 — Classes & Objects

## 0. Overview

!! FULL LESSON. Covers what a class actually is, self and the mechanics of a method call, instance versus class attributes, dunder methods, inheritance and super(), composition, and when a class is the wrong answer. Pairs with the "Python 7" deck. Budget about 3 hours. This is where most people get lost, so do not rush it.

## 1. The problem classes solve

Suppose you track components without classes. You end up with parallel lists:

@@@
names = ["R1", "R2", "C1"]
values = [1000, 220, 0.0001]
tolerances = [0.05, 0.01, 0.20]
@@@

Everything depends on index 2 meaning C1 in all three lists, forever. Sort one and the data is silently corrupted. Add a component and you must remember three appends. Delete one and you must remember three deletions.

A dict of dicts is better:

@@@
components = {
    "R1": {"value": 1000, "tolerance": 0.05},
}
@@@

That fixes the alignment problem. What it does not give you is behavior. Every operation on a component lives somewhere else, as a loose function, and nothing stops you writing a component dict that is missing its tolerance key.

A class fixes both:

@@@
class Resistor:
    def __init__(self, name, value, tolerance):
        self.name = name
        self.value = value
        self.tolerance = tolerance

    def tolerance_band(self):
        """Return the acceptable range as a (low, high) tuple."""
        margin = self.value * self.tolerance
        return (self.value - margin, self.value + margin)

r1 = Resistor("R1", 1000, 0.05)
print(r1.tolerance_band())      # (950.0, 1050.0)
@@@

The data and the operations on it now live together, and __init__ guarantees every Resistor has all three fields.

## 2. Class versus object

The class is the blueprint. An object, or instance, is one thing built from it.

@@@
r1 = Resistor("R1", 1000, 0.05)
r2 = Resistor("R2", 220, 0.01)

r1.value      # 1000
r2.value      # 220     completely independent
@@@

One class, as many objects as you like, each with its own data. Creating an object is called instantiation.

Naming: classes use PascalCase (Resistor, SensorReading, CircuitNode). Variables and methods stay snake_case. Getting this wrong is an easy style mark to lose.

## 3. __init__ and self

__init__ runs automatically when you create an object. Two underscores on each side.

@@@
class Sensor:
    def __init__(self, pin, label):
        self.pin = pin
        self.label = label
        self.readings = []        # attributes need not come from parameters
@@@

__init__ does not return anything. Its job is to set up the object's attributes. It is a setup routine, not a constructor in the C++ sense; the object already exists by the time it runs.

### What self actually is

!! self is the object the method was called on. It is how one object tells its own data apart from every other object of the same class.

You write self in every method header. You never pass it at the call site, because Python fills it in.

@@@
s = Sensor(4, "temp")
# Python effectively calls Sensor.__init__(s, 4, "temp")
@@@

Two consequences follow immediately.

**Forgetting self in a header:**

@@@
class Sensor:
    def read():
        return 42

s = Sensor()
s.read()
@@@

@@@
TypeError: Sensor.read() takes 0 positional arguments but 1 was given
@@@

That message is baffling until you know Python passed the object as a hidden first argument.

**Forgetting self on an attribute:**

@@@
def average(self):
    return sum(readings) / len(readings)      # NameError: readings is not defined
    return sum(self.readings) / len(self.readings)   # correct
@@@

Inside a method, reach the object's own data through self. A bare name looks for a local or a global, not an attribute.

The word self is a convention, not a keyword. You could name it anything. Do not.

## 4. Attributes and methods

An **attribute** is a variable belonging to an object. A **method** is a function belonging to a class.

@@@
class Sensor:
    def __init__(self, pin, label):
        self.pin = pin
        self.label = label
        self.readings = []

    def record(self, value):
        """Store one reading."""
        self.readings.append(value)

    def average(self):
        """Return the mean reading, or None if there are none yet."""
        if not self.readings:
            return None
        return sum(self.readings) / len(self.readings)

    def count(self):
        """Return how many readings have been stored."""
        return len(self.readings)

s = Sensor(4, "temp")
s.record(21.4)
s.record(22.1)
print(s.average())      # 21.75
print(s.count())        # 2
@@@

Every method takes self first, then its own parameters. Methods can call other methods on the same object through self:

@@@
def summary(self):
    return f"{self.label}: {self.count()} readings, mean {self.average():.2f}"
@@@

## 5. Instance versus class attributes

@@@
class Resistor:
    UNIT = "ohm"                # class attribute, shared by every instance
    count = 0                   # also shared

    def __init__(self, value):
        self.value = value      # instance attribute, one per object
        Resistor.count += 1
@@@

@@@
a = Resistor(100)
b = Resistor(220)
print(a.UNIT, b.UNIT)       # ohm ohm — same object
print(Resistor.count)       # 2
@@@

Use a class attribute for something genuinely common to every instance: a unit string, a constant, a shared counter. Everything that varies per object belongs in __init__.

!! A subtle trap: assigning through the instance creates an INSTANCE attribute that shadows the class one, rather than changing it for everybody.

@@@
a.UNIT = "kilohm"
print(a.UNIT)             # kilohm
print(b.UNIT)             # ohm — unchanged
print(Resistor.UNIT)      # ohm — unchanged
@@@

To change it for everyone, assign through the class: Resistor.UNIT = "kilohm".

And a mutable class attribute is the same trap as a mutable default parameter from Unit 4:

@@@
class Bad:
    readings = []          # SHARED by every instance

a = Bad(); b = Bad()
a.readings.append(1)
print(b.readings)          # [1] — not what anyone wanted
@@@

Put mutable state in __init__, always.

## 6. Dunder methods

Methods with two underscores on each side hook into Python's built-in behavior.

### __str__

By default, printing an object is useless:

@@@
print(Resistor(1000))
@@@

@@@
<__main__.Resistor object at 0x7f8b1c2d4e50>
@@@

Define __str__ to control it:

@@@
class Resistor:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __str__(self):
        return f"{self.name}: {self.value} ohm"

print(Resistor("R1", 1000))     # R1: 1000 ohm
@@@

__str__ must RETURN a string, not print one. Returning anything else:

@@@
TypeError: __str__ returned non-string (type NoneType)
@@@

### __repr__

__str__ is for humans; __repr__ is for developers and is what you see in a list:

@@@
print([Resistor("R1", 1000)])
@@@

That uses __repr__, so a list of your objects still prints as memory addresses unless you define it. A good __repr__ shows how the object was made:

@@@
def __repr__(self):
    return f"Resistor({self.name!r}, {self.value})"
@@@

If you only define one, define __repr__: Python falls back to it for __str__, but not the other way round.

### The others worth knowing

@@@
__len__(self)              # makes len(obj) work
__eq__(self, other)        # makes obj1 == obj2 work
__lt__(self, other)        # makes < work, and enables sorting
__getitem__(self, key)     # makes obj[key] work
@@@

@@@
class Log:
    def __init__(self):
        self.entries = []
    def __len__(self):
        return len(self.entries)
    def __getitem__(self, index):
        return self.entries[index]

log = Log()
len(log)        # works
log[0]          # works
@@@

Without __eq__, two objects are equal only if they are the SAME object, regardless of contents:

@@@
Resistor("R1", 1000) == Resistor("R1", 1000)     # False by default
@@@

## 7. Inheritance

A subclass gets everything the parent has and can add to or change it.

@@@
class Component:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def describe(self):
        return f"{self.name} = {self.value}"

    def label(self):
        return self.name.upper()

class Resistor(Component):
    def __init__(self, name, value, power_rating):
        super().__init__(name, value)        # run the parent setup FIRST
        self.power_rating = power_rating

    def describe(self):                      # override
        return f"{self.name} = {self.value} ohm, {self.power_rating} W"

class Capacitor(Component):
    def describe(self):
        return f"{self.name} = {self.value} F"
@@@

@@@
parts = [Resistor("R1", 1000, 0.25), Capacitor("C1", 0.0001)]
for part in parts:
    print(part.describe())      # each uses its own version
    print(part.label())         # both inherit this unchanged
@@@

### The vocabulary

- **Subclass**, child class, derived class — all the same: Resistor
- **Superclass**, parent class, base class — all the same: Component
- **Overriding** — a subclass redefining an inherited method
- **super()** — a reference to the parent, used to call the parent's version

### super() and why order matters

@@@
class Resistor(Component):
    def __init__(self, name, value, power_rating):
        self.power_rating = power_rating
        super().__init__(name, value)     # works, but call super FIRST by convention
@@@

Skip super().__init__() entirely and the parent's attributes are never created:

@@@
class Broken(Component):
    def __init__(self, power):
        self.power = power       # never called super

b = Broken(0.25)
b.name
@@@

@@@
AttributeError: 'Broken' object has no attribute 'name'
@@@

super() also works inside an overridden method to extend rather than replace:

@@@
def describe(self):
    return super().describe() + f", {self.power_rating} W"
@@@

### Polymorphism

The loop above is the point of inheritance. You call describe() on every part without knowing or caring which subclass it is, and each runs its own version. That is polymorphism, and it is why a common base class earns its keep.

## 8. Composition versus inheritance

Inheritance means **is a**. Composition means **has a**.

@@@
class Circuit:
    def __init__(self, name):
        self.name = name
        self.components = []          # a Circuit HAS components

    def add(self, component):
        self.components.append(component)

    def total_resistance(self):
        return sum(c.value for c in self.components if isinstance(c, Resistor))

    def __len__(self):
        return len(self.components)
@@@

A Resistor **is a** Component, so inheritance fits. A Circuit **is not a** Component, it **contains** them, so composition fits.

!! Getting this backwards is the classic design mistake. The test is the sentence. If "a Circuit is a Component" sounds wrong when you say it out loud, do not inherit.

Composition is also more flexible. A Circuit holding components can change what it holds at runtime; a subclass cannot change its parent.

## 9. Encapsulation by convention

Python has no truly private attributes. It has a convention:

@@@
class Sensor:
    def __init__(self, pin):
        self.pin = pin           # public — use freely
        self._buffer = []        # internal — leave alone unless you wrote this class
@@@

A single leading underscore means "internal, do not rely on this." Nothing enforces it. Two leading underscores trigger name mangling, which discourages accidental access but is still not real privacy.

The Pythonic attitude is that the convention is enough. Do not write get_value() and set_value() methods just to wrap a plain attribute; that is Java style and it adds noise. If you later need a computed attribute, the property decorator handles it without changing the call site:

@@@
class Resistor:
    def __init__(self, value):
        self.value = value

    @property
    def kilohms(self):
        return self.value / 1000

r = Resistor(4700)
print(r.kilohms)          # 4.7 — no parentheses, reads as an attribute
@@@

## 10. When a class is the wrong answer

Write a class when data and the operations on it belong together AND you need multiple independent copies.

Do not write one when:

- You have a single function and no state to carry. Write the function.
- You are wrapping one dictionary and adding nothing. Use the dictionary.
- The class has one method and is created, used once, and discarded. That is a function with extra ceremony.

!! Do not wrap everything in a class just because the unit is about classes. Graders notice, and so do the people reading your portfolio code.

## 11. A complete worked program

@@@
# Component inventory
# Demonstrates a base class, two subclasses, composition, and dunder methods.

class Component:
    """A generic circuit component with a name and a nominal value."""

    UNIT = ""

    def __init__(self, name, value, tolerance=0.05):
        self.name = name
        self.value = value
        self.tolerance = tolerance

    def range(self):
        """Return the acceptable (low, high) range for this component."""
        margin = self.value * self.tolerance
        return (self.value - margin, self.value + margin)

    def in_spec(self, measured):
        """Return True if a measured value falls inside tolerance."""
        low, high = self.range()
        return low <= measured <= high

    def __str__(self):
        return f"{self.name}: {self.value} {self.UNIT}"

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r}, {self.value})"


class Resistor(Component):
    UNIT = "ohm"

    def __init__(self, name, value, tolerance=0.05, power_rating=0.25):
        super().__init__(name, value, tolerance)
        self.power_rating = power_rating

    def max_voltage(self):
        """Return the highest voltage this part can take at its power rating."""
        return (self.power_rating * self.value) ** 0.5

    def __str__(self):
        return f"{self.name}: {self.value} ohm, {self.power_rating} W"


class Capacitor(Component):
    UNIT = "F"


class Circuit:
    """A named collection of components."""

    def __init__(self, name):
        self.name = name
        self.components = []

    def add(self, component):
        self.components.append(component)
        return self                       # allows chaining

    def resistors(self):
        return [c for c in self.components if isinstance(c, Resistor)]

    def series_resistance(self):
        return sum(r.value for r in self.resistors())

    def __len__(self):
        return len(self.components)

    def __str__(self):
        return f"{self.name} ({len(self)} components)"


def main():
    circuit = Circuit("Divider")
    circuit.add(Resistor("R1", 10000)).add(Resistor("R2", 4700, power_rating=0.5))
    circuit.add(Capacitor("C1", 0.0000001))

    print(circuit)
    for part in circuit.components:
        print("  " + str(part))

    print(f"Series resistance: {circuit.series_resistance()} ohm")

    r1 = circuit.resistors()[0]
    print(f"R1 range: {r1.range()}")
    print(f"9900 in spec: {r1.in_spec(9900)}")
    print(f"R1 max voltage: {r1.max_voltage():.1f} V")


if __name__ == "__main__":
    main()
@@@

Trace what each piece demonstrates: Component holds shared setup and behavior; UNIT is a class attribute overridden per subclass; Resistor extends __init__ with super() and adds a method of its own; Capacitor overrides nothing and still works; Circuit uses composition rather than inheritance; __len__ and __str__ make the objects behave like built-in types; and main() is the only place that prints.

## 12. Common mistakes, with the actual error text

**Leaving self out of a method header**

@@@
TypeError: read() takes 0 positional arguments but 1 was given
@@@

**Using a bare attribute name inside a method**

@@@
NameError: name 'readings' is not defined
@@@

You meant self.readings.

**Forgetting super().__init__()**

@@@
AttributeError: 'Broken' object has no attribute 'name'
@@@

**__str__ printing instead of returning**

@@@
TypeError: __str__ returned non-string (type NoneType)
@@@

**Calling a method without parentheses**

@@@
print(s.average)     # <bound method Sensor.average of ...>
@@@

No error, just the method object.

**A mutable class attribute** No error. State leaks between instances and looks like a logic bug.

**Wrong argument count to __init__**

@@@
TypeError: Sensor.__init__() missing 1 required positional argument: 'label'
@@@

## 13. Practice

1. Write a Student class with name, id, and a list of grades, plus methods to add a grade and return the average.
2. Add __str__ so printing a Student shows the name and average to one decimal.
3. Write a Component base class with name and value, then Resistor and Capacitor subclasses each overriding describe().
4. Write a Circuit class holding components, with add() and a method returning total series resistance.
5. Give Resistor a class attribute UNIT and use it inside __str__.
6. Write a SensorLog class that records readings and reports min, max, and mean, flagging anything outside a tolerance passed to __init__.
7. Add __len__ to SensorLog so len(log) returns the number of readings.
8. Add __eq__ to Component so two components with the same name and value compare equal.
9. Explain why this raises an error, and fix it:

@@@
class Counter:
    def __init__(self):
        count = 0

    def increment(self):
        self.count += 1
@@@

1. Predict the output before running:

@@@
class A:
    x = 1
    def __init__(self):
        self.y = 2

a = A()
b = A()
a.x = 99
print(b.x, A.x)

class B:
    items = []
c = B(); d = B()
c.items.append(1)
print(d.items)

class C:
    def __init__(self, v):
        self.v = v
print(C(5) == C(5))

class D:
    def __init__(self, v):
        self.v = v
    def __str__(self):
        return f"D({self.v})"
print(D(3))
print([D(3)])
@@@

## 14. Answers to the tricky ones

Problem 6:

@@@
class SensorLog:
    def __init__(self, label, tolerance):
        self.label = label
        self.tolerance = tolerance
        self.readings = []

    def record(self, value):
        self.readings.append(value)

    def mean(self):
        if not self.readings:
            return None
        return sum(self.readings) / len(self.readings)

    def out_of_spec(self):
        """Return every reading further than tolerance from the mean."""
        average = self.mean()
        if average is None:
            return []
        return [r for r in self.readings if abs(r - average) > self.tolerance]
@@@

Problem 9: __init__ assigns to a LOCAL variable called count, not to self.count. The local dies when __init__ ends, so increment finds no attribute and raises AttributeError. The fix is self.count = 0.

Problem 10 answers: "1 1" because assigning a.x created an instance attribute shadowing the class one; then [1] because items is a shared mutable class attribute; then False because without __eq__ two distinct objects are never equal; then "D(3)" from __str__, and then a list showing the default repr with a memory address, because lists use __repr__.

If the last one surprised you, that is exactly why section 6 says to define __repr__ rather than __str__ when you only define one.

## 15. Before moving on

[] I can write a class header and __init__ from memory
[] I can explain what self is in one sentence
[] I know why methods take self but calls do not pass it
[] I can explain the TypeError you get from omitting self
[] I know the difference between an instance attribute and a class attribute, and why a mutable class attribute is dangerous
[] I can define __str__ and __repr__ correctly and say which a list uses
[] I can write a subclass with super().__init__() and explain what breaks without it
[] I can define polymorphism using an example from my own code
[] I can argue when composition beats inheritance using the is-a versus has-a test
[] I can say when a class is the wrong answer
[] I got all four predictions in problem 10 right
[] I have drilled the "Python 7" deck at least once


---

## Unit 8 — NumPy & Matplotlib

## 0. Overview

!! FULL LESSON. Covers arrays and why they differ from lists, creation, shape and dtype, views versus copies, broadcasting, aggregation along axes, boolean masking, loading data, and plotting properly. Pairs with the "Python 8" deck. Budget about 3 hours.

!! This is the lab tooling unit: it is what turns a column of numbers from your board into a figure you can actually read. Do Units 1 through 7 first.

## 1. Installing and importing

@@@
pip install numpy matplotlib
@@@

If pip is not recognized, use python -m pip install numpy matplotlib.

@@@
import numpy as np
import matplotlib.pyplot as plt
@@@

Use exactly these aliases. Every tutorial, every answer you will ever search for, and every lab codebase assumes them. Deviating makes your code harder for everyone including future you.

## 2. Why arrays instead of lists

@@@
nums = [1, 2, 3]
nums * 2              # [1, 2, 3, 1, 2, 3]   duplicates the LIST

arr = np.array([1, 2, 3])
arr * 2               # array([2, 4, 6])     doubles each VALUE
@@@

Three differences that matter:

**One type.** An array holds a single fixed type, so the data sits in one contiguous block of memory rather than as scattered Python objects.

**Elementwise math.** Operators apply to every element. That is called vectorization.

**Speed.** Because the type is fixed and the memory is contiguous, the loop runs in compiled code rather than in Python. For a million elements the difference is roughly two orders of magnitude.

@@@
# The list version
doubled = []
for n in nums:
    doubled.append(n * 2)

# The array version
doubled = arr * 2
@@@

Shorter, and dramatically faster on real data. The rule of thumb: if you are writing a loop over an array to do arithmetic, there is almost certainly a vectorized form.

## 3. Creating arrays

@@@
np.array([1, 2, 3])              # from a list
np.array([[1, 2], [3, 4]])       # 2-D from nested lists

np.zeros(5)                      # [0. 0. 0. 0. 0.]
np.ones(3)                       # [1. 1. 1.]
np.full(4, 7)                    # [7 7 7 7]
np.empty(3)                      # uninitialized — contains garbage, be careful

np.arange(0, 10, 2)              # [0 2 4 6 8]      step given, stop EXCLUDED
np.linspace(0, 10, 5)            # [0. 2.5 5. 7.5 10.]  count given, stop INCLUDED

np.random.normal(0, 1, 100)      # 100 samples, mean 0, standard deviation 1
np.random.uniform(0, 5, 50)      # 50 samples between 0 and 5
@@@

!! arange takes a STEP and excludes the stop. linspace takes a COUNT and includes the stop. For plotting a smooth curve you almost always want linspace, because you care about the endpoints and the number of points, not the spacing.

@@@
np.arange(0, 1, 0.1)      # 10 values, and floating point makes the last one uncertain
np.linspace(0, 1, 11)     # exactly 11 values from 0.0 to 1.0 inclusive
@@@

Using arange with a float step is a known source of off-by-one surprises. Prefer linspace for floats.

## 4. Shape, size, dtype

@@@
a = np.array([[1, 2, 3], [4, 5, 6]])

a.shape      # (2, 3)   two rows, three columns
a.size       # 6        total elements
a.ndim       # 2        number of dimensions
a.dtype      # int64
@@@

Shape is always a tuple. A 1-D array of three elements has shape (3,) with the trailing comma, because it is a one-element tuple.

@@@
a.reshape(3, 2)      # same data, new shape
a.reshape(-1)        # flatten to 1-D; -1 means "work it out"
a.T                  # transpose
@@@

dtype matters more than it looks:

@@@
ints = np.array([1, 2, 3])
ints[0] = 3.7
print(ints)          # [3 2 3] — silently truncated, because dtype is int64
@@@

An integer array will not hold floats. Create it as float if you need decimals:

@@@
vals = np.array([1, 2, 3], dtype=float)
@@@

## 5. Indexing, slicing, and the view trap

Indexing and slicing work as they do on lists:

@@@
a = np.array([10, 20, 30, 40, 50])
a[0]        # 10
a[-1]       # 50
a[1:4]      # [20 30 40]
@@@

Two dimensions use one bracket with a comma:

@@@
m = np.array([[1, 2, 3], [4, 5, 6]])
m[0, 1]       # 2      row 0, column 1
m[0]          # [1 2 3]   whole row
m[:, 1]       # [2 5]     whole column
m[0:2, 1:3]   # sub-block
@@@

!! A NumPy slice is a VIEW, not a copy. Changing the slice changes the original. This is the opposite of list slicing and it catches everyone once.

@@@
a = np.array([1, 2, 3, 4])
part = a[1:3]
part[0] = 99
print(a)          # [ 1 99  3  4] — the original changed

# A list behaves differently
b = [1, 2, 3, 4]
part = b[1:3]
part[0] = 99
print(b)          # [1, 2, 3, 4] — unchanged
@@@

Views exist for speed: slicing a hundred-million-element array costs nothing because no data is copied. When you want a real copy, ask:

@@@
part = a[1:3].copy()
@@@

## 6. Broadcasting

Arrays of different shapes can combine when the shapes are compatible.

@@@
a = np.array([1, 2, 3])
a + 10                    # [11 12 13]   the scalar is broadcast
a * 2                     # [2 4 6]

m = np.array([[1, 2, 3], [4, 5, 6]])
m + np.array([10, 20, 30])    # each ROW gets the same vector added
@@@

The rule is that dimensions must either match or be 1. When they do not:

@@@
np.array([1,2,3]) + np.array([1,2])
@@@

@@@
ValueError: operands could not be broadcast together with shapes (3,) (2,)
@@@

That error message tells you the shapes directly, which usually identifies the bug immediately.

## 7. Universal functions

@@@
np.sqrt(a)      np.abs(a)       np.round(a, 2)
np.sin(x)       np.cos(x)       np.tan(x)
np.exp(x)       np.log(x)       np.log10(x)
@@@

These operate on whole arrays at once. np.sin(x) where x has 200 values gives 200 sines with no loop.

Note np.log is the natural log and np.log10 is base 10. Mixing them up produces plausible-looking wrong numbers, which is the worst kind.

## 8. Aggregation

@@@
np.sum(a)      np.mean(a)      np.std(a)      np.var(a)
np.min(a)      np.max(a)       np.median(a)
np.argmin(a)   np.argmax(a)    # the INDEX, not the value
np.cumsum(a)                   # running total
@@@

Most also exist as methods: a.mean(), a.max(). Either is fine; be consistent.

**argmax is how you find WHERE something happened:**

@@@
peak_index = np.argmax(voltage)
peak_time = time[peak_index]
print(f"Peak of {voltage[peak_index]:.2f} V at t = {peak_time:.4f} s")
@@@

### The axis argument

On a 2-D array, axis decides the direction:

@@@
m = np.array([[1, 2, 3], [4, 5, 6]])

m.sum()            # 21    everything
m.sum(axis=0)      # [5 7 9]     down the COLUMNS
m.sum(axis=1)      # [6 15]      across the ROWS
@@@

Remember it as "axis is the dimension that disappears." Summing a (2,3) array along axis 0 removes the 2, leaving shape (3,).

## 9. Boolean masking

The single most useful NumPy idea after vectorization.

@@@
readings = np.array([3.1, 5.4, 2.2, 6.8])

readings > 4.0                  # [False  True False  True]
readings[readings > 4.0]        # [5.4 6.8]
np.sum(readings > 4.0)          # 2      True counts as 1
np.mean(readings > 4.0)         # 0.5    fraction over the limit
@@@

That replaces an entire filter loop. Combine conditions with & and |, and parenthesize them:

@@@
readings[(readings > 3) & (readings < 6)]     # AND
readings[(readings < 3) | (readings > 6)]     # OR
@@@

!! Use & and | on arrays, not the words and and or. The words operate on whole objects and raise:

@@@
ValueError: The truth value of an array with more than one element is ambiguous
@@@

And the parentheses are mandatory, because & binds tighter than the comparison operators.

Assignment through a mask works too:

@@@
readings[readings < 0] = 0        # clamp negatives to zero
@@@

np.where handles the if-else form:

@@@
np.where(readings > 5, "high", "low")
np.where(readings > 5, readings, 0)      # keep if over 5, else 0
@@@

## 10. Loading data

@@@
data = np.loadtxt("readings.csv", delimiter=",", skiprows=1)
time = data[:, 0]
voltage = data[:, 1]
@@@

loadtxt is fast but strict: any non-numeric field raises. genfromtxt is more forgiving and can fill missing values:

@@@
data = np.genfromtxt("readings.csv", delimiter=",", skip_header=1, filling_values=np.nan)
@@@

Then drop the bad rows:

@@@
clean = data[~np.isnan(data).any(axis=1)]
@@@

The tilde is elementwise NOT. Read that as "keep rows where not any value is nan."

For genuinely messy files, the hand-written reader from Unit 6 is still the right tool. Use loadtxt when the file is clean.

## 11. Plotting

@@@
plt.plot(t, v)
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.title("RC discharge")
plt.grid(True)
plt.show()
@@@

!! A plot with no axis labels is worthless in a lab report, and labels without units are nearly as bad. Label both axes with units, every single time. This is the easiest mark to lose and the easiest to keep.

### The calls worth knowing

@@@
plt.plot(x, y)                        # line
plt.plot(x, y, label="run 1")         # with a legend entry
plt.plot(x, y, "r--")                 # red dashed
plt.plot(x, y, "ko", markersize=3)    # black circles
plt.scatter(x, y)                     # points
plt.bar(names, values)                # bars
plt.hist(values, bins=20)             # histogram
plt.errorbar(x, y, yerr=err)          # points with error bars

plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.title("RC discharge")
plt.legend()
plt.grid(True, alpha=0.3)
plt.xlim(0, 0.005)
plt.yscale("log")

plt.savefig("discharge.png", dpi=150, bbox_inches="tight")
plt.show()
@@@

Format string shorthand: a colour letter, a marker, and a line style, in any order. "r--" is a red dashed line, "ko" is black circles with no line, "g-." is a green dash-dot.

### Two ordering rules

!! legend() shows only series you gave a label to. Calling it with no labels anywhere produces a warning and an empty box.

!! Call savefig BEFORE show. In many backends show() clears the figure, so saving afterwards writes a blank image. Build, save, then show.

### Several series

@@@
for r in [500, 1000, 2000]:
    tau = r * C
    plt.plot(t, V0 * np.exp(-t / tau), label=f"R = {r} ohm")

plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.legend()
plt.show()
@@@

### Subplots

@@@
fig, axes = plt.subplots(2, 1, figsize=(7, 6), sharex=True)

axes[0].plot(t, v)
axes[0].set_ylabel("Voltage (V)")
axes[0].grid(True, alpha=0.3)

axes[1].plot(t, v / R)
axes[1].set_ylabel("Current (A)")
axes[1].set_xlabel("Time (s)")

plt.tight_layout()
plt.savefig("rc.png", dpi=150)
plt.show()
@@@

!! On an axes object the methods are set_xlabel, set_ylabel, and set_title, not xlabel and title. That naming inconsistency trips everyone exactly once. plt.something works on "the current figure"; axes.set_something works on one specific panel.

## 12. A complete worked program

@@@
# RC discharge analysis
# Models a capacitor discharging, adds realistic noise, recovers the time
# constant from the noisy data, and plots both against the ideal curve.

import numpy as np
import matplotlib.pyplot as plt

R = 1000.0            # ohms
C = 1e-6              # farads
V0 = 5.0              # volts
TAU = R * C
NOISE_SD = 0.05       # volts

def ideal_discharge(t, v0, tau):
    """Return the ideal capacitor voltage at times t."""
    return v0 * np.exp(-t / tau)

def estimate_tau(t, v, v0):
    """Recover tau from noisy data by fitting a line to ln(v/v0)."""
    usable = v > 0.05 * v0                 # ignore the tail, where noise dominates
    slope, _ = np.polyfit(t[usable], np.log(v[usable] / v0), 1)
    return -1.0 / slope

def main():
    t = np.linspace(0, 5 * TAU, 200)
    ideal = ideal_discharge(t, V0, TAU)

    rng = np.random.default_rng(seed=0)    # seeded, so results are reproducible
    measured = ideal + rng.normal(0, NOISE_SD, t.size)

    tau_est = estimate_tau(t, measured, V0)
    error = abs(tau_est - TAU) / TAU

    print(f"True tau:      {TAU * 1e6:.2f} us")
    print(f"Estimated tau: {tau_est * 1e6:.2f} us")
    print(f"Error:         {error:.2%}")
    print(f"Peak noise:    {np.max(np.abs(measured - ideal)):.3f} V")

    plt.figure(figsize=(8, 5))
    plt.plot(t * 1e3, measured, "o", markersize=2, alpha=0.5, label="measured")
    plt.plot(t * 1e3, ideal, "-", linewidth=2, label="ideal")
    plt.axvline(TAU * 1e3, color="grey", linestyle="--", alpha=0.7)
    plt.text(TAU * 1e3, V0 * 0.9, " one tau", color="grey")

    plt.xlabel("Time (ms)")
    plt.ylabel("Voltage (V)")
    plt.title("RC discharge, R = 1 kohm, C = 1 uF")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig("rc_discharge.png", dpi=150, bbox_inches="tight")
    plt.show()

if __name__ == "__main__":
    main()
@@@

Notice what is happening. No loop performs arithmetic anywhere: linspace builds the time axis, exp evaluates 200 points at once, and the noise is generated as a whole array. A boolean mask selects the usable region for the fit. The random generator is seeded so the numbers are reproducible, which matters when you show results to someone. And the figure is saved before it is shown.

## 13. Common mistakes

- Using arange with a float step when linspace was correct
- Forgetting a slice is a view, and modifying the original by accident
- Using "and" instead of "&" in a mask
- Omitting parentheses around mask conditions
- Calling show() before savefig and saving a blank image
- Calling legend() with no labels
- Mixing lists and arrays, quietly getting concatenation instead of addition
- Confusing max with argmax
- Assigning a float into an integer array and losing the decimals
- Plotting without axis labels or units

## 14. Practice

1. Create 100 values from 0 to 2 pi, compute the sine, and plot it with labelled axes.
2. Generate 1000 samples from a normal distribution, plot a histogram, and print the mean and standard deviation.
3. Plot RC charging curves for three capacitor values on one axes with a legend.
4. Given an array of readings, count how many exceed 5.0 using a mask rather than a loop.
5. Find the index and value of the maximum in an array and print both.
6. Rewrite a loop-based average as a single NumPy call and confirm both agree.
7. Make a two-panel subplot, voltage above and current below, sharing a time axis, saved as PNG at 150 dpi.
8. Load a CSV with loadtxt, drop rows containing nan, and report how many were dropped.
9. Given a 2-D array of shape (5, 3), compute the mean of each column, then of each row.
10. Predict the output before running:

@@@
a = np.array([1, 2, 3])
print(a * 2)
print(a + np.array([10, 20, 30]))

b = np.array([1, 2, 3, 4])
c = b[1:3]
c[0] = 99
print(b)

d = np.array([1, 2, 3])
d[0] = 3.9
print(d)

print(np.arange(0, 1, 0.3))
print(np.linspace(0, 1, 3))

m = np.array([[1, 2], [3, 4]])
print(m.sum(axis=0))
print(m.sum(axis=1))
@@@

## 15. Answers to the tricky ones

Problem 4:

@@@
count = np.sum(readings > 5.0)
@@@

Problem 6:

@@@
total = 0
for r in readings:
    total += r
loop_mean = total / len(readings)

numpy_mean = np.mean(readings)
print(abs(loop_mean - numpy_mean) < 1e-9)      # compare floats with a tolerance
@@@

Problem 8:

@@@
data = np.genfromtxt(path, delimiter=",", skip_header=1)
mask = ~np.isnan(data).any(axis=1)
clean = data[mask]
print(f"Dropped {len(data) - len(clean)} of {len(data)} rows")
@@@

Problem 10 answers: [2 4 6]; [11 22 33]; [ 1 99  3  4] because the slice was a view; [3 2 3] because the array dtype is int and 3.9 was truncated; [0.  0.3 0.6 0.9] which is four values not three, and the last one is 0.8999999999999999 internally; [0.  0.5 1. ]; [4 6] down the columns; [3 7] across the rows.

The view result and the arange float result are the two that catch people. Both are in sections 5 and 3 respectively.

## 16. Before moving on

[] I can write both conventional import lines from memory
[] I can explain vectorization in one sentence and say why it is faster
[] I know the difference between arange and linspace and which to use for plotting
[] I know a NumPy slice is a view, and how to get a real copy
[] I can filter an array with a boolean mask using & and | correctly
[] I know the difference between max and argmax
[] I can explain what axis=0 and axis=1 do on a 2-D array
[] I know to call savefig before show, and that legend needs labels
[] I never produce a plot without labelled axes and units
[] I got all eight predictions in problem 10 right
[] I have drilled the "Python 8" deck at least once


---

## Unit 9 — Errors & Debugging

## 0. Overview

!! FULL LESSON. Covers traceback anatomy, every common exception with cause and fix, a systematic debugging method, silent logic bugs, and a full worked debugging session. Pairs with the "Python 9" deck. Budget about 2 hours.

!! Most debugging is READING, not running. Recognizing an error in two seconds instead of ninety is worth more than most of the syntax in the earlier units, and this is the unit that makes every project faster.

## 1. Anatomy of a traceback

@@@
Traceback (most recent call last):
  File "analyse.py", line 42, in <module>
    summary = summarise(readings)
              ^^^^^^^^^^^^^^^^^^^
  File "analyse.py", line 28, in summarise
    return total / len(values)
           ~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
@@@

Read it from the BOTTOM.

1. **Last line** — the exception type and message. This tells you WHAT went wrong.
2. **Frame above it** — where it actually broke: line 28, inside summarise.
3. **Frames above that** — how you got there: line 42 called summarise.

!! "Most recent call last" means the TOP is the outermost call and the BOTTOM is the actual failure. People instinctively read the top and end up debugging the wrong line.

Modern Python underlines the exact sub-expression that failed, which narrows a long line to the guilty part.

The frames are a map. If the failing line looks correct, the bug is usually in what an earlier frame PASSED to it. Here, summarise did not cause an empty list; line 42 handed it one.

### Reading through library frames

Sometimes the bottom frames are inside a library you did not write:

@@@
  File ".../numpy/lib/npyio.py", line 1338, in loadtxt
@@@

Find the LOWEST frame that is in YOUR file. That is where your bug is. The library is almost never wrong; it was given something it could not handle.

## 2. Three categories of error

**Syntax error** — Python could not parse the file, so NOTHING ran. No output appears at all, not even lines before the error.

**Runtime error** — the program started and failed partway. Some output appeared first, then a traceback.

**Logic error** — the program runs cleanly and gives the wrong answer. No traceback, no message, no clue.

That first distinction is diagnostic. If you see none of your own output, it is a syntax error and the reported line number is roughly right. If you see some output, it is a runtime error and everything before it worked.

Logic errors are the hardest, which is exactly why you test against inputs whose answer you already know.

## 3. The exceptions, with cause and fix

### SyntaxError

@@@
SyntaxError: expected ':'
SyntaxError: '(' was never closed
SyntaxError: invalid syntax
@@@

Missing colon, unbalanced bracket, or a stray keyword. A classic is one `=` where `==` was meant, as in `if x = 5:`: `=` assigns and `==` compares, and Python refuses an assignment written as a condition.

!! Check the line ABOVE the one reported. An unclosed bracket is only noticed when the parser reaches the next line, so the reported number is often one late.

### IndentationError and TabError

@@@
IndentationError: expected an indented block after 'if' statement on line 4
IndentationError: unindent does not match any outer indentation level
TabError: inconsistent use of tabs and spaces in indentation
@@@

The last one is invisible on screen. Set your editor to insert spaces for Tab and to show whitespace.

### NameError

@@@
NameError: name 'resistance' is not defined
@@@

A typo, a variable used before assignment, or a missing import. Also happens when you use a variable from inside a function outside it.

### TypeError

@@@
TypeError: can only concatenate str (not "int") to str
TypeError: unsupported operand type(s) for +: 'int' and 'str'
TypeError: 'int' object is not callable
TypeError: object of type 'int' has no len()
TypeError: f() missing 1 required positional argument: 'b'
@@@

An operation applied to the wrong type, or a function called wrongly. The most common single cause is a forgotten int() or float() around input().

"'int' object is not callable" usually means you shadowed a function name with a number, or wrote a variable immediately followed by parentheses.

### ValueError

@@@
ValueError: invalid literal for int() with base 10: 'abc'
ValueError: could not convert string to float: ''
ValueError: not enough values to unpack (expected 3, got 2)
ValueError: list.remove(x): x not in list
@@@

The TYPE is right but the VALUE is unusable.

The distinction from TypeError is worth stating: int("abc") is a ValueError because a string is a legitimate thing to convert, that particular string just is not. int([1, 2]) is a TypeError because a list is not convertible at all.

### IndexError

@@@
IndexError: list index out of range
IndexError: string index out of range
@@@

Usually an off-by-one from using len(items) instead of len(items) - 1 as the last index, or a row that had fewer columns than assumed.

### KeyError

@@@
KeyError: 'power'
@@@

A dict key that is not there. Use .get(key, default) when absence is acceptable. Note the message gives you the exact missing key, which is often enough to solve it instantly.

### ZeroDivisionError

@@@
ZeroDivisionError: division by zero
@@@

Guard the denominator rather than catching this afterwards. Very often it means an empty list reached a len() in a denominator.

### AttributeError

@@@
AttributeError: 'list' object has no attribute 'push'
AttributeError: 'NoneType' object has no attribute 'append'
AttributeError: 'Sensor' object has no attribute 'reading'
@@@

The object has no such attribute or method. Usually it means the variable holds a different TYPE than you assumed.

!! "'NoneType' object has no attribute ..." almost always means a function returned None and you used the result anyway. The usual culprits are methods that modify in place:

@@@
readings = readings.sort()      # readings is now None
readings.append(5)              # AttributeError here, but the bug was the line above
@@@

The traceback points at the append. The mistake was the sort. This is the classic case where the reported line is not the guilty line.

### UnboundLocalError

@@@
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
@@@

You read a local before assigning it. Assigning to a name anywhere in a function makes it local for that entire function, including lines before the assignment. Unit 4 section 8 covers it.

### ModuleNotFoundError and ImportError

@@@
ModuleNotFoundError: No module named 'numpy'
@@@

Not installed, or misspelled, or installed for a different Python than the one running.

### RecursionError

@@@
RecursionError: maximum recursion depth exceeded
@@@

A recursive function with no base case, or one whose base case is never reached.

## 4. Debugging without a debugger

### Print the intermediate values

Not the input and the output, the STEPS between them.

@@@
def summarise(values):
    print(f"DEBUG got {len(values)} values: {values[:5]}")
    total = sum(values)
    print(f"DEBUG total = {total}")
    return total / len(values)
@@@

Prefix them so you can find and strip them later. Even better, use the equals shorthand from Unit 2:

@@@
print(f"{total=} {len(values)=}")
@@@

### Print the TYPE, not just the value

Half of all bugs are a type you did not expect. A value that prints as 5 could be the int 5 or the string "5", and they behave completely differently.

@@@
print(f"{value=} {type(value)=}")
@@@

### Bisect the program

Put a print halfway through. If the value is already wrong there, the bug is in the first half; if it is right, the bug is in the second. Repeat.

Six bisections narrow sixty lines to one. That is far faster than reading top to bottom, and it works even in code you did not write.

### Check the boundaries first

Empty list, single item, zero, negative, the first element, the last element. Most bugs live at the edges rather than in the middle. If a function works on [1,2,3] but you have not tried [] or [5], you have not tested it.

### Use assert for assumptions

@@@
def average(values):
    assert len(values) > 0, "average() needs at least one value"
    return sum(values) / len(values)
@@@

An assert fails loudly at the point the assumption breaks, rather than producing a confusing error three functions later. Use it for things that should never happen, not for validating user input, which deserves a real error message.

### Read the code out loud

Say what each line DOES, not what you meant it to do. Stating the assumption is usually enough to notice it is wrong. This is rubber duck debugging, and it works because explaining forces you to check rather than skim.

### Change one thing at a time

Fixing three suspects at once means you learn nothing when it works, and nothing when it does not.

## 5. Bugs with no error message

### Off-by-one

A loop runs once too many or too few, or the last item is skipped. Check range bounds and whether an index should be len(x) or len(x) - 1.

### The loop that never ends

@@@
while count < 10:
    print(count)       # count never changes, so the condition is never False
@@@

A while loop runs until its condition is False. If nothing inside the loop changes the variable the condition tests, it runs forever: no error, just a program that never finishes. Stop it with Ctrl+C, then look for the missing update step.

### The accumulator reset

@@@
for value in values:
    total = 0          # inside the loop, resets every pass
    total += value
@@@

Initialize outside the loop.

### Integer versus float division

Using // where / was meant silently truncates and the program keeps running with wrong numbers.

### Aliasing

b = a does not copy a list. Changing b changes a. No error, just wrong data later. Unit 5 section 5.

### Mutating while iterating

Removing items from a list you are looping over silently skips elements. Loop over a copy or build a new list.

### Wrong comparison order in a threshold chain

@@@
if score >= 70:
    grade = "C"
elif score >= 90:
    grade = "A"      # unreachable
@@@

Every passing score comes out as C. No error at all.

### Shadowed built-ins

@@@
list = [1, 2, 3]
other = list(range(5))     # TypeError: 'list' object is not callable
@@@

The error appears far from the assignment that caused it.

### Float comparison

@@@
if 0.1 + 0.2 == 0.3:       # never true
@@@

Compare against a tolerance.

## 6. A worked debugging session

Here is a program that runs and gives the wrong answer.

@@@
def average_above(values, threshold):
    total = 0
    count = 0
    for v in values:
        if v > threshold:
            total += v
        count += 1
    return total / count

readings = [1.0, 6.0, 2.0, 8.0]
print(average_above(readings, 5.0))
@@@

It prints 3.5. The expected answer is 7.0, the mean of 6.0 and 8.0.

**Step 1. Is there a traceback?** No. So this is a logic error, and no line number will be handed to us.

**Step 2. What do we expect at each stage?** Two values should pass the filter, giving total 14 and count 2.

**Step 3. Print the intermediates.**

@@@
for v in values:
    if v > threshold:
        total += v
    count += 1
    print(f"DEBUG {v=} {total=} {count=}")
@@@

@@@
DEBUG v=1.0 total=0 count=1
DEBUG v=6.0 total=6.0 count=2
DEBUG v=2.0 total=6.0 count=3
DEBUG v=8.0 total=14.0 count=4
@@@

**Step 4. Compare against expectation.** total is correct at 14.0. count is 4 when it should be 2.

**Step 5. Look at where count changes.** The increment sits outside the if, so it counts every value rather than only the ones that passed the filter. The indentation is wrong by one level.

@@@
for v in values:
    if v > threshold:
        total += v
        count += 1        # now inside the if
@@@

**Step 6. Check the boundaries.** What if nothing passes the filter? count stays 0 and we get ZeroDivisionError. Guard it:

@@@
if count == 0:
    return None
return total / count
@@@

Notice the shape of that session. We never guessed. We stated what we expected, printed what actually happened, found the first place they diverged, and only then looked for a cause.

## 7. A method that works

1. Read the exception type and message. Say out loud what it means.
2. Find the bottom-most frame in YOUR code. That is the failing line.
3. Print the values AND types of everything on that line.
4. If those look right, move one frame up and ask what was passed in.
5. If there is no exception, state what you expect at each stage and print until expectation and reality diverge.
6. Fix ONE thing. Rerun. Repeat.

## 8. Before adding new code

Get the current piece working and verified first. Debugging two unknowns at once multiplies the search space rather than adding to it.

The same applies while writing: run your program every few lines rather than writing a hundred and then running. When it breaks, you know the bug is in the last three lines, not somewhere in a hundred.

## 9. Practice

For each snippet, name the exception BEFORE running it. Then run it and check whether you were right.

1. Name the exception:

@@@
values = [1, 2, 3]
print(values[3])
@@@

1. Name the exception:

@@@
age = input("Age: ")
print(age + 1)
@@@

1. Name the exception:

@@@
d = {"a": 1}
print(d["b"])
@@@

1. Name the exception, and say which line actually caused it:

@@@
nums = [3, 1, 2]
nums = nums.sort()
print(nums[0])
@@@

1. Name the exception:

@@@
def count_up():
    for i in range(3):
        total += i
    return total
count_up()
@@@

1. Name the exception:

@@@
import math
print(math.sqrt(-1))
@@@

1. This runs and prints the wrong answer. Find the bug without running it:

@@@
def largest(values):
    biggest = 0
    for v in values:
        if v > biggest:
            biggest = v
    return biggest

print(largest([-5, -2, -9]))
@@@

1. This runs and prints the wrong answer. Find the bug:

@@@
def count_words(text):
    words = text.split()
    count = 0
    for word in words:
        count = 1
    return count
@@@

1. Write a program with a deliberate off-by-one, then find it using only print statements.
2. Take any earlier unit's practice problem, break it in three different ways, and name each resulting error without running it.

## 10. Answers

1. IndexError. Valid indices are 0 to 2.
2. TypeError. input returns a string, and str plus int is not defined.
3. KeyError, naming 'b'.
4. AttributeError on line 3, saying NoneType has no attribute. The GUILTY line is line 2: sort returns None, so nums was replaced with None. Actually the error is a TypeError about subscripting None, but the principle holds: the reported line is not the guilty one.
5. UnboundLocalError. total is assigned inside the function, making it local, and it is read before being given a value.
6. ValueError. math.sqrt rejects negative input. Note that numpy would give nan and a warning instead, which is a different failure mode.
7. Seeding biggest at 0 breaks when every value is negative, so it returns 0, which is not even in the list. Seed from values[0].
8. count = 1 should be count += 1. It returns 1 for any non-empty text.

## 11. Before moving on

[] I read tracebacks from the bottom and can find the failing line instantly
[] I know to look for the lowest frame in my own code
[] I can name the cause of all twelve common exceptions on sight
[] I know the difference between TypeError and ValueError and can give an example of each
[] I know what a NoneType AttributeError usually means and which methods cause it
[] I can tell a syntax error from a runtime error from a logic error by the output alone
[] I debug by printing types as well as values
[] I can bisect a program to locate a bug
[] I test the empty case, the single-item case, and the negative case
[] I change one thing at a time
[] I got all six exception predictions and both logic bugs right
[] I have drilled the "Python 9" deck at least once


---

## Electricity 1 — Fundamentals

## 0. Overview

!! FULL LESSON. Covers charge and current, Ohm's law, power, series and parallel networks, Kirchhoff's laws, dividers, the passive components, RC transients, and how to measure any of it. Pairs with the "Electricity Fundamentals" deck. Budget about 3 hours. Every worked example shows the setup, not just the answer.

## 1. The four quantities

Everything in this unit is built from four ideas.

**Charge (Q)**, in coulombs. The stuff that moves. One coulomb is about 6.24 x 10^18 electrons.

**Current (I)**, in amperes. The RATE of charge flow past a point.

@@@ math
I = Q / t          one amp = one coulomb per second
@@@

**Voltage (V)**, in volts. Energy per unit charge. It is a DIFFERENCE between two points, which is why you always measure it ACROSS something.

@@@ math
V = E / Q          one volt = one joule per coulomb
@@@

**Resistance (R)**, in ohms. Opposition to current, converting electrical energy into heat.

!! Conventional current flows from positive to negative, which is the opposite direction to the electrons. Franklin guessed the sign before anyone knew electrons existed and the convention stuck. Every textbook, schematic, and exam uses conventional current. Use it and do not fight it.

## 2. The water analogy, and its limit

Voltage is pressure, current is flow rate, resistance is a narrow pipe. Three things it gets right: pressure drives flow, a narrower pipe means less flow, flow is conserved at a junction.

One thing it gets badly wrong. Water can leave a broken pipe and go nowhere. Current cannot. **Current only flows in a complete loop.** No return path means no current, regardless of voltage.

That is why a bird on a power line is unharmed: both feet are at nearly the same potential, so there is no loop through the bird.

## 3. Ohm's Law

@@@ math
V = I x R
I = V / R
R = V / I
@@@

Any two give the third.

### Worked example 1

A 220 ohm resistor has 5 V across it. Find the current.

@@@ math
I = V / R = 5 / 220 = 0.02273 A = 22.7 mA
@@@

### Worked example 2

A component draws 150 mA from 12 V. What is its resistance?

@@@ math
R = V / I = 12 / 0.150 = 80 ohms
@@@

Note the conversion. 150 mA is 0.150 A. Getting milli wrong by a factor of 1000 is the most common arithmetic error in this whole subject.

### The prefixes you must know cold

@@@
p  pico    10^-12
n  nano    10^-9
u  micro   10^-6
m  milli   10^-3
k  kilo    10^3
M  mega    10^6
G  giga    10^9
@@@

Note the case: m is milli, M is mega. They differ by a factor of a billion.

## 4. Power

@@@ math
P = V x I
@@@

Substituting Ohm's law gives two more forms, and knowing all three saves you a step constantly.

@@@ math
P = V x I
P = (I x R) x I   =  I^2 x R      when you know current and resistance
P = V x (V / R)   =  V^2 / R      when you know voltage and resistance
@@@

Power is in watts, one joule per second.

### Worked example 3

That same 220 ohm resistor at 5 V.

@@@ math
P = V^2 / R = 25 / 220 = 0.114 W
@@@

A standard quarter-watt resistor handles 0.114 W comfortably.

### Worked example 4

What happens if you put 12 V across it instead?

@@@ math
P = V^2 / R = 144 / 220 = 0.655 W
@@@

That is 2.6 times a quarter-watt rating. The resistor will get very hot, discolour, and eventually fail open. Doubling the voltage QUADRUPLES the power, because power goes as V squared. That relationship catches people.

### Worked example 5

What is the maximum voltage a quarter-watt 220 ohm resistor can take?

@@@ math
P = V^2 / R      so     V = sqrt(P x R)
V = sqrt(0.25 x 220) = sqrt(55) = 7.4 V
@@@

## 5. Series circuits

One path. The same current flows through every component.

@@@ math
R_total = R1 + R2 + R3
@@@

- Current is identical everywhere
- Voltage divides in proportion to resistance
- The voltage drops sum to the supply voltage

### Worked example 6

100, 220, and 470 ohms in series across 9 V. Find the total resistance, the current, and each voltage drop.

@@@ math
R_total = 100 + 220 + 470 = 790 ohms
I = 9 / 790 = 0.01139 A = 11.4 mA

V1 = I x R1 = 0.01139 x 100 = 1.14 V
V2 = 0.01139 x 220 = 2.51 V
V3 = 0.01139 x 470 = 5.35 V

Check: 1.14 + 2.51 + 5.35 = 9.00 V   correct
@@@

Always do that last check. If the drops do not sum to the supply, you made an arithmetic error, and finding it now is cheaper than finding it later.

## 6. Parallel circuits

Several paths sharing the same two nodes.

@@@ math
1 / R_total = 1/R1 + 1/R2 + 1/R3

For exactly two:   R_total = (R1 x R2) / (R1 + R2)
@@@

- Voltage is identical across every branch
- Current divides, most going through the lowest resistance
- Total resistance is always LESS than the smallest branch

!! That last point catches everyone. Adding a parallel path LOWERS total resistance, because you gave current another route. Two 100 ohm resistors in parallel give 50 ohms, not 200.

Two shortcuts worth memorizing:

- Two EQUAL resistors in parallel give half the value.
- N equal resistors in parallel give R divided by N.

### Worked example 7

100, 220, and 470 ohms in parallel across 9 V.

@@@ math
1/R = 1/100 + 1/220 + 1/470
    = 0.01000 + 0.004545 + 0.002128
    = 0.016673
R = 1 / 0.016673 = 59.98 ohms
@@@

Sanity check: 60 ohms is less than 100, the smallest branch. Correct.

@@@ math
I_total = 9 / 59.98 = 0.1500 A = 150 mA

I1 = 9 / 100 = 90 mA
I2 = 9 / 220 = 40.9 mA
I3 = 9 / 470 = 19.1 mA
Check: 90 + 40.9 + 19.1 = 150 mA   correct
@@@

Notice the branch currents are inversely proportional to resistance. The 100 ohm path takes nearly five times the current of the 470 ohm path.

## 7. Series-parallel combinations

Real circuits mix both. The method is always the same: **collapse the innermost group first, then work outward.**

### Worked example 8

A 100 ohm resistor in series with a parallel pair of 220 and 470, all across 9 V.

Step 1, collapse the parallel pair:

@@@ math
R_par = (220 x 470) / (220 + 470) = 103400 / 690 = 149.9 ohms
@@@

Step 2, add the series resistor:

@@@ math
R_total = 100 + 149.9 = 249.9 ohms
@@@

Step 3, find the total current:

@@@ math
I = 9 / 249.9 = 0.03601 A = 36.0 mA
@@@

Step 4, find the voltage across each section:

@@@ math
V across the 100 ohm = 0.03601 x 100 = 3.60 V
V across the pair    = 0.03601 x 149.9 = 5.40 V
Check: 3.60 + 5.40 = 9.00 V   correct
@@@

Step 5, split the current in the pair:

@@@ math
I through 220 = 5.40 / 220 = 24.5 mA
I through 470 = 5.40 / 470 = 11.5 mA
Check: 24.5 + 11.5 = 36.0 mA   correct
@@@

That five-step shape solves most resistive networks you will meet in your own circuits.

## 8. Kirchhoff's laws

These handle circuits that Ohm's law alone cannot.

**Current law (KCL):** current into a node equals current out. Charge does not accumulate at a junction.

@@@ math
At a node with 3 A in and 1 A out on one branch:
3 A = 1 A + I_x, so I_x = 2 A
@@@

**Voltage law (KVL):** around any closed loop, the rises and drops sum to zero.

@@@ math
Round a loop with a 9 V source and two resistors:
+9 V − V1 − V2 = 0, so V1 + V2 = 9 V
@@@

Both are conservation statements: KCL conserves charge, KVL conserves energy. Everything you did in examples 6 and 7 was really an application of these two.

### Worked example 9

A node has three wires. 500 mA flows in. One branch carries 120 mA out, another carries 200 mA out. What does the third carry?

@@@ math
500 = 120 + 200 + x
x = 180 mA out
@@@

If the answer came out negative, that would simply mean the current flows the other way from how you drew the arrow. That is normal and not an error.

## 9. The voltage divider

The single most useful small circuit there is. Two resistors in series, output taken between them.

### Deriving it

@@@ math
I = V_in / (R1 + R2)
V_out = I x R2 = V_in x R2 / (R1 + R2)
@@@

Derive it once and you will never need to memorize it.

### Worked example 10

9 V in, R1 = 10k, R2 = 5k.

@@@ math
V_out = 9 x 5000 / 15000 = 3.00 V
@@@

### Worked example 11, design direction

You need 3.3 V from 5 V, and you have chosen R2 = 10k. Find R1.

@@@ math
V_out = V_in x R2 / (R1 + R2)
3.3 = 5 x 10000 / (R1 + 10000)
R1 + 10000 = 50000 / 3.3 = 15151
R1 = 5151 ohms
@@@

The nearest standard value is 5.1k, giving:

@@@ math
V_out = 5 x 10000 / 15100 = 3.31 V     0.3% off, fine
@@@

### The loading effect

!! A divider only gives its calculated output when nothing is drawing current from the tap. Connect a load and the load sits in PARALLEL with R2, lowering the effective resistance and pulling the output down.

Continuing example 10, connect a 5k load across the output:

@@@ math
R2 effective = (5000 x 5000) / 10000 = 2500 ohms
V_out = 9 x 2500 / 12500 = 1.80 V     not 3.00 V
@@@

The output collapsed by 40%. This is why dividers are used for SIGNALS, which draw almost nothing, and not to power things. Rule of thumb: make the divider resistors at least ten times smaller than the load, or use a buffer.

## 10. The current divider

The parallel counterpart.

@@@ math
I1 = I_total x R2 / (R1 + R2)
@@@

Note the resistors are swapped relative to the voltage divider: more current takes the path of LESS resistance, so the OTHER resistor appears on top.

## 11. Resistors in practice

### Reading the colour code

@@@
Black 0   Brown 1   Red 2    Orange 3   Yellow 4
Green 5   Blue 6    Violet 7 Grey 8     White 9
@@@

Four-band: digit, digit, multiplier, tolerance. Brown-black-red-gold is 1, 0, x100, 5% = 1000 ohms, 5%.

Five-band adds a third digit: brown-black-black-brown-brown is 1, 0, 0, x10, 1% = 1000 ohms, 1%.

Gold multiplier is x0.1, silver is x0.01. Gold tolerance is 5%, silver 10%, brown 1%, red 2%.

### E-series values

Resistors come in standard values, not arbitrary ones. E12, the 10% series, has twelve values per decade:

@@@
10 12 15 18 22 27 33 39 47 56 68 82
@@@

Each is roughly 20% above the last. E24 (5%) has twenty-four, E96 (1%) has ninety-six.

!! When you calculate 5151 ohms, no such part exists. Round to the nearest standard value and recheck the result. Design questions expect that step.

### Tolerance

A 1000 ohm 5% resistor is somewhere in 950 to 1050 ohms. It is not 1000. When precision matters, either buy 1% parts or measure the ones you have.

## 12. Capacitors

Two conductive plates separated by an insulator. Stores energy in an ELECTRIC field. **Opposes changes in VOLTAGE.**

@@@ math
C = Q / V         capacitance in farads
Q = C x V
E = 0.5 x C x V^2   joules of stored energy
@@@

A farad is enormous. Real parts are microfarads (uF), nanofarads (nF), or picofarads (pF).

!! Capacitors combine the OPPOSITE way to resistors. In parallel they ADD; in series they combine reciprocally.

@@@ math
Parallel:  C_total = C1 + C2
Series:    1/C_total = 1/C1 + 1/C2
@@@

That makes physical sense: parallel plates in parallel are effectively one bigger plate.

### Worked example 12

Two 100 uF capacitors. In parallel, 200 uF. In series, 50 uF.

Energy stored in a 470 uF capacitor charged to 12 V:

@@@ math
E = 0.5 x 0.000470 x 144 = 0.0338 J
@@@

Small, but a large capacitor bank at high voltage stores enough to be dangerous, and it stays charged after the power is off.

## 13. Inductors

Usually a coil. Stores energy in a MAGNETIC field. **Opposes changes in CURRENT.**

@@@ math
V = L x (dI/dt)         volts across it depend on how fast current changes
E = 0.5 x L x I^2       stored energy
@@@

Measured in henries (H), usually millihenries in practice. Inductors combine like resistors: series adds, parallel is reciprocal.

!! The symmetry is worth memorizing as one sentence: a capacitor resists a change in VOLTAGE, an inductor resists a change in CURRENT. Almost everything else about them follows.

That is also why switching off an inductive load produces a voltage spike: the current tries to keep flowing, and $dI/dt$ is enormous. A flyback diode across a relay coil exists to give that current somewhere to go.

## 14. What they do at DC steady state

Once everything has settled and nothing is changing:

- A capacitor is an **open circuit**. Fully charged, no current through it.
- An inductor is a **short circuit**. Steady current, nothing to oppose.

This turns many circuits into pure resistor problems. Redraw with capacitors removed and inductors replaced by wire, then solve.

## 15. RC transients

Put a resistor and capacitor in series and the capacitor charges on a curve, not instantly.

@@@ math
tau = R x C          seconds, when R is in ohms and C in farads

Charging:     V(t) = V_final x (1 - e^(-t/tau))
Discharging:  V(t) = V_start x e^(-t/tau)
@@@

The milestones:

@@@
1 tau   63.2%  charged      36.8% remaining when discharging
2 tau   86.5%
3 tau   95.0%
5 tau   99.3%  treated as complete
@@@

### Worked example 13

R = 10k, C = 100 uF, charging toward 5 V.

@@@ math
tau = 10000 x 0.0001 = 1.0 s
After 1 s:  5 x 0.632 = 3.16 V
After 3 s:  5 x 0.950 = 4.75 V
Fully charged after about 5 s
@@@

### Worked example 14

How long for a 470 uF capacitor through 2.2k to reach 90% of its final voltage?

@@@ math
tau = 2200 x 0.000470 = 1.034 s
0.90 = 1 - e^(-t/tau)
e^(-t/tau) = 0.10
-t/tau = ln(0.10) = -2.303
t = 2.303 x 1.034 = 2.38 s
@@@

That ln step is worth practising. It is the same algebra you will use to extract a time constant from measured data.

## 16. Diodes and LEDs

A diode conducts from anode to cathode only. Forward drops:

@@@
Silicon signal diode    about 0.7 V
Schottky                about 0.2 to 0.3 V
LED, red                about 1.8 to 2.2 V
LED, blue or white      about 3.0 to 3.3 V
@@@

An LED is a current-driven device. Without a series resistor it draws whatever the supply allows and destroys itself.

### Worked example 15

Run a red LED at 20 mA from 5 V. It drops 2.0 V.

@@@ math
Voltage across the resistor = 5.0 - 2.0 = 3.0 V
R = V / I = 3.0 / 0.020 = 150 ohms
P = V x I = 3.0 x 0.020 = 0.06 W      a quarter-watt part is plenty
@@@

### Worked example 16

Same LED from 12 V.

@@@ math
R = (12 - 2.0) / 0.020 = 500 ohms      nearest E12 is 470
P = 10 x 0.020 = 0.2 W                 uncomfortably close to 0.25 W, use a half-watt
@@@

The power check is the step people skip. At higher supply voltages the resistor dissipates most of the power.

## 17. The transistor as a switch

A small base current or gate voltage controls a much larger current between the other two terminals. That is the whole idea. Semiconductors 1 shows what happens inside one, and Electricity 4 sizes one to drive a real load.

For now: a microcontroller pin can source perhaps 20 mA, and a motor needs amps. A transistor bridges that gap. The pin controls the transistor, the transistor carries the load current.

## 18. Circuit vocabulary

- **Ground** — the common 0 V reference every other voltage is measured against. A choice of reference, not necessarily the earth.
- **Short circuit** — an unintended low-resistance path bypassing the load. Current spikes, which is what fuses exist to interrupt.
- **Open circuit** — a break, so no current flows. Voltage can still be present across the gap, which is why a dead-looking circuit can still shock you.
- **Load** — whatever consumes the power. The reason the circuit exists.
- **Conductor** — loosely bound electrons, passes current easily.
- **Insulator** — tightly bound electrons, resists current.
- **DC and AC** — direct current flows one way at a steady value, like a battery's; alternating current reverses direction many times a second, like wall power. Electricity 2 covers AC.
- **Frequency** — how many complete cycles a repeating signal makes each second, measured in hertz (Hz). Mains power is 60 Hz in the US and 50 Hz in much of the world.

## 19. Measuring things

!! Get this wrong and you destroy the meter or the circuit.

**Voltage** is measured ACROSS a component. Put the meter in PARALLEL, circuit powered. A voltmeter has very high internal resistance so it draws almost nothing.

**Current** is measured THROUGH a component. You must BREAK the circuit and put the meter IN SERIES. An ammeter has near-zero resistance.

**Connecting an ammeter in parallel across a supply creates a short circuit** through the meter. That is how meter fuses die.

**Resistance** is measured with the power OFF and ideally with the component out of circuit, because parallel paths in the circuit read alongside it.

## 20. A complete worked design

Design an indicator LED plus a voltage divider that reports the 12 V rail to a 3.3 V microcontroller input.

**Part 1, the LED.** Green LED, 2.1 V drop, target 15 mA.

@@@ math
R = (12 - 2.1) / 0.015 = 660 ohms      nearest E12: 680
Actual current = (12 - 2.1) / 680 = 14.6 mA     fine
P = 9.9 x 0.0146 = 0.144 W                       quarter-watt is fine
@@@

**Part 2, the divider.** Scale 12 V down to at most 3.3 V.

@@@ math
Need: V_out / V_in = 3.3 / 12 = 0.275
Choose: R2 = 10k
0.275 = 10000 / (R1 + 10000)
R1 + 10000 = 36364
R1 = 26364 ohms       nearest E12: 27k
@@@

Recheck with the real value:

@@@ math
V_out = 12 x 10000 / 37000 = 3.24 V      safely under 3.3 V
@@@

**Part 3, check the loading.** The microcontroller input draws well under a microamp, so the divider is unloaded. Good.

**Part 4, check divider power.**

@@@ math
I = 12 / 37000 = 0.324 mA
P_total = 12 x 0.000324 = 0.0039 W        negligible
@@@

That is a complete design: chosen values, standard parts, rechecked results, and power verified at every stage.

## 21. Common misconceptions

- "Current gets used up going around the circuit." It does not. The same current returns to the source. ENERGY is consumed; charge is not.
- "Voltage flows." Voltage is a difference between two points, so it is measured across something, never through it.
- "Adding a parallel path adds resistance." It lowers it.
- "Higher voltage is always more dangerous." Current through the body causes harm, and that depends on voltage and resistance together.
- "A capacitor stores charge." It stores ENERGY. The net charge is zero; one plate gains what the other loses.
- "Doubling the voltage doubles the power." It quadruples it.

## 22. Practice

Draw each circuit before solving. Answers follow.

1. A 1k resistor has 12 V across it. Find current and power.
2. Three resistors, 100, 220, and 470, in series across 9 V. Find total resistance, current, and each voltage drop.
3. The same three in parallel across 9 V. Find total resistance and each branch current.
4. A 330 ohm resistor in series with a parallel pair of 1k and 1k, across 5 V. Find the total current.
5. Design a divider giving 3.3 V from 5 V. State a valid E12 pair and the actual output.
6. A blue LED drops 3.2 V and needs 20 mA. Find the series resistor from 5 V and check the power.
7. A 470 uF capacitor charges through 2.2k. Find tau and the time to reach 99%.
8. Find the maximum voltage a half-watt 1k resistor can withstand.
9. A node has 800 mA in, and two branches carrying 250 mA and 300 mA out. Find the third branch current.
10. Two 100 uF capacitors in series, then in parallel. Give both totals.
11. A divider of two 10k resistors from 9 V is loaded with 10k. Find the loaded output.
12. Explain in one sentence why parallel resistance is always less than the smallest branch.

## 23. Answers

1. I = 12 mA, P = 0.144 W
2. 790 ohms, 11.4 mA; drops 1.14 V, 2.51 V, 5.35 V
3. 59.98 ohms; branches 90 mA, 40.9 mA, 19.1 mA
4. Parallel pair is 500 ohms, total 830 ohms, I = 6.02 mA
5. R1 = 5.1k, R2 = 10k gives 3.31 V. Many other pairs work; check the ratio is 0.66.
6. R = (5 - 3.2) / 0.020 = 90 ohms, nearest E12 82 ohms giving 22 mA, or 100 ohms giving 18 mA. P is about 0.036 W, so a quarter-watt is fine.
7. tau = 1.034 s; 99% takes about 4.6 tau = 4.76 s
8. $V = sqrt(0.5 x 1000) = 22.4 V$
9. 250 mA
10. Series 50 uF, parallel 200 uF
11. $R2$ effective = 5k, so $V_out = 9 x 5000 / 15000 = 3.0 V$, down from 4.5 V unloaded
12. Because each added branch gives current another route, and more routes means less total opposition.

## 24. Before moving on

[] I can state Ohm's law and rearrange it both ways without hesitating
[] I know all three power formulas and can derive the last two from the first
[] I know doubling voltage quadruples power
[] I can compute series, parallel, and series-parallel networks and check my answer
[] I can state KCL and KVL and say which conservation law each expresses
[] I can derive the voltage divider rather than memorizing it
[] I understand the loading effect and why dividers are for signals
[] I know capacitors combine the opposite way to resistors
[] I know a capacitor resists voltage change and an inductor resists current change
[] I can compute an RC time constant and solve for time using ln
[] I can size an LED resistor and check its power rating
[] I know a voltmeter goes in parallel and an ammeter in series, and why the reverse is dangerous
[] I have drilled the "Electricity Fundamentals" deck at least once


---

## Electricity 2 — AC, Reactance & Power

## 0. Overview

!! FULL LESSON. Covers the AC you meet in your own projects: sine waves and RMS, phase, reactance and impedance, RC filters and cutoff, decibels, transformers and rectification for a DC supply, PWM for motors and LEDs, and bench instruments. Pairs with the "Electricity II" deck. Budget about 2.5 hours. Do Electricity 1 first.

## 1. Why AC needs its own unit

Under DC, resistance is the whole story and every component behaves in one fixed way.

Under AC, two new things happen:

1. Capacitors and inductors oppose current by an amount that DEPENDS ON FREQUENCY.
2. They shift the TIMING between voltage and current, so the two no longer peak together.

Every idea in this unit follows from those two facts. Keep coming back to them.

## 2. Describing a sine wave

@@@ math
v(t) = V_peak x sin(2 x pi x f x t)
@@@

- **Amplitude**, or peak, $V_p$ — maximum displacement from zero
- **Peak-to-peak**, $V_pp$ — lowest to highest, exactly $2 V_p$ for a symmetric wave
- **Period**, $T$ — seconds for one complete cycle
- **Frequency**, $f$ — cycles per second, in hertz: $f = 1/T$
- **Angular frequency**, $ω$ — radians per second: $ω = 2πf$

### Worked example 1

US mains is 60 Hz.

@@@ math
T = 1 / 60 = 0.01667 s = 16.67 ms
omega = 2 x 3.1416 x 60 = 377 rad/s
@@@

That 377 shows up constantly in US power work. In Europe at 50 Hz it is 314.

## 3. RMS, the only honest average

The plain average of a sine wave over a full cycle is ZERO, because it spends equal time positive and negative. That number is useless.

RMS (root mean square) is the DC voltage that would deliver the same HEATING POWER. Square the waveform (which makes everything positive and matches how power depends on V squared), take the mean, then take the square root. For a sine wave the result is:

@@@ math
V_rms = V_peak / sqrt(2) = 0.7071 x V_peak
V_peak = V_rms x sqrt(2) = 1.414 x V_rms
V_pp   = 2 x V_peak = 2.828 x V_rms
@@@

!! Any quoted AC voltage is RMS unless stated otherwise. US mains at "120 V" is 120 V RMS, which is 170 V peak and 340 V peak-to-peak. That is a safety fact, not a technicality: insulation and component ratings must survive the PEAK.

### Worked example 2

A signal generator shows 10 V peak-to-peak.

@@@ math
V_peak = 10 / 2 = 5 V
V_rms = 5 / 1.414 = 3.54 V
@@@

### Worked example 3

A 120 V RMS supply drives a 60 ohm heater. Find the power.

@@@ math
P = V_rms^2 / R = 14400 / 60 = 240 W
@@@

Using the peak voltage here would give 480 W, which is wrong by a factor of two. RMS exists precisely so that the DC power formulas keep working.

Note the 0.707 factor is specific to sine waves. A square wave has V_rms equal to V_peak; a triangle wave is V_peak divided by sqrt(3).

## 4. Phase

Where a waveform sits in its cycle relative to a reference, in degrees or radians. Two signals "out of phase" reach their peaks at different moments.

**In a capacitor, current LEADS voltage by 90 degrees.** The capacitor draws most current when the voltage is CHANGING fastest, which is at the zero crossing, not at the peak.

**In an inductor, voltage LEADS current by 90 degrees.** The inductor opposes any change in current, so current lags behind.

The standard mnemonic is **ELI the ICE man**: in an inductor (L), voltage E leads current I; in a capacitor (C), current I leads voltage E.

That phase shift is not a curiosity. It is the reason power splits into three kinds in section 10.

## 5. Reactance

Opposition to AC from a capacitor or inductor. Measured in ohms like resistance, with two differences: it depends on frequency, and it STORES energy rather than dissipating it as heat.

@@@ math
X_C = 1 / (2 x pi x f x C)          capacitive reactance
X_L = 2 x pi x f x L                inductive reactance
@@@

Read the frequency dependence directly off the formulas:

- X_C falls as f rises. A capacitor BLOCKS DC and passes high frequencies.
- X_L rises as f rises. An inductor PASSES DC and blocks high frequencies.

At DC, f is zero, so X_C is infinite (open circuit) and X_L is zero (short circuit). That matches Electricity 1 exactly, which is a good sign the model is consistent.

### Worked example 4

A 1 uF capacitor at three frequencies.

@@@ math
At 100 Hz:   X_C = 1 / (2 x 3.1416 x 100 x 1e-6)   = 1592 ohms
At 1 kHz:    X_C = 1 / (2 x 3.1416 x 1000 x 1e-6)  = 159 ohms
At 10 kHz:   X_C = 1 / (2 x 3.1416 x 10000 x 1e-6) = 15.9 ohms
@@@

Ten times the frequency, one tenth the reactance. Strictly inverse.

### Worked example 5

A 100 mH inductor at 1 kHz.

@@@ math
X_L = 2 x 3.1416 x 1000 x 0.100 = 628 ohms
@@@

At 60 Hz the same inductor is only 37.7 ohms.

## 6. Impedance

Total opposition to AC, combining resistance and reactance. Because the resistive and reactive parts are 90 degrees apart, they add as vectors rather than as plain numbers.

@@@ math
|Z| = sqrt(R^2 + X^2)
phase angle = arctan(X / R)
@@@

### Worked example 6

R = 300 ohms in series with X_C = 400 ohms.

@@@ math
|Z| = sqrt(300^2 + 400^2) = sqrt(90000 + 160000) = sqrt(250000) = 500 ohms
phase = arctan(400 / 300) = 53.1 degrees, current leading
@@@

The 3-4-5 triangle shows up constantly in these problems because textbook authors like round answers.

### Worked example 7

A 1k resistor in series with a 0.1 uF capacitor at 1 kHz, driven by 10 V RMS. Find the current.

@@@ math
X_C = 1 / (2 x pi x 1000 x 1e-7) = 1592 ohms
|Z| = sqrt(1000^2 + 1592^2) = sqrt(1000000 + 2534464) = 1880 ohms
I = 10 / 1880 = 5.32 mA
@@@

Note that the current is NOT $10/1000$ and NOT $10/1592$. You must combine them properly.

## 7. RC filters

A resistor and capacitor in series form a filter. Which output you take decides the type.

**Low-pass** — output taken across the CAPACITOR. At high frequency X_C is small, so little voltage appears across it. Low frequencies pass.

**High-pass** — output taken across the RESISTOR. At low frequency X_C is large, so most voltage drops across the capacitor and little reaches the output. High frequencies pass.

### Cutoff frequency

The frequency where output voltage has fallen to 70.7% of input, which is HALF the power, or -3 dB. It happens exactly where X_C equals R:

@@@ math
R = X_C = 1 / (2 x pi x f_c x C)
f_c = 1 / (2 x pi x R x C)
@@@

Deriving it that way is worth doing once. It also explains the odd 0.707: when the two are equal, |Z| is R x sqrt(2), so the output is 1/sqrt(2) of the input.

### Worked example 8

R = 1k, C = 0.1 uF.

@@@ math
f_c = 1 / (2 x 3.1416 x 1000 x 1e-7) = 1592 Hz
@@@

Below about 1.6 kHz the signal passes; above it, attenuation grows.

### Worked example 9, design direction

Design a low-pass filter with a 1 kHz cutoff using a 10k resistor.

@@@ math
f_c = 1 / (2 x pi x R x C)
C = 1 / (2 x pi x R x f_c) = 1 / (2 x 3.1416 x 10000 x 1000)
C = 1.59e-8 F = 15.9 nF
@@@

Nearest standard value is 15 nF, giving:

@@@ math
f_c = 1 / (2 x pi x 10000 x 1.5e-8) = 1061 Hz     close enough
@@@

### Roll-off

Past the cutoff, a single-stage RC filter attenuates at 20 dB per decade, meaning the output falls by a factor of ten for every ten times the frequency. Cascading stages steepens that, at the cost of complexity.

## 8. Resonance

At one frequency, inductive and capacitive reactance cancel exactly, leaving only resistance.

@@@ math
X_L = X_C
2 x pi x f x L = 1 / (2 x pi x f x C)
f_r = 1 / (2 x pi x sqrt(L x C))
@@@

In a SERIES LC circuit, impedance hits a MINIMUM at resonance and current peaks. In a PARALLEL LC circuit, impedance hits a maximum and current is minimal.

This is how a radio selects one station out of everything arriving at the antenna.

### Worked example 10

L = 100 mH, C = 1 uF.

@@@ math
f_r = 1 / (2 x 3.1416 x sqrt(0.1 x 1e-6))
    = 1 / (2 x 3.1416 x sqrt(1e-7))
    = 1 / (2 x 3.1416 x 3.162e-4)
    = 503 Hz
@@@

Check by computing both reactances at 503 Hz: $X_L = 316 Ω$ and $X_C = 316 Ω$. They match, which confirms the answer.

### Resistance sets the height of the peak

Every real resonant circuit contains resistance, and the resistance decides how sharp the peak is. That sharpness is called **Q**, the quality factor:

@@@ math
Series RLC: Q = (1 / R) x sqrt(L / C)     a smaller series resistance gives a taller peak
Parallel RLC: Q = R x sqrt(C / L)     a larger parallel resistance gives a taller peak
@@@

The $√(L/C)$ in both is the reactance of either part at resonance, 316 Ω in worked example 10. At resonance a circuit with a high Q multiplies the signal by about Q, over a band about $f_r / Q$ wide. A Q near 1 gives a gentle bump, and below about 0.7 the peak disappears altogether.

### Worked example: the same circuit with resistance

L = 100 mH and C = 1 µF again, now with a resistor in series.

@@@ math
sqrt(L / C) = sqrt(0.1 / 1e-6) = 316 Ω
With 10 Ω: Q = 316 / 10 = 31.6     a tall, narrow peak about 16 Hz wide
With 100 Ω: Q = 316 / 100 = 3.2     a gentle bump about 160 Hz wide
@@@

Resonance matters in your own projects wherever a coil meets a capacitance. A bass or guitar pickup is a coil, the cable is a capacitor, and the volume control and amplifier input are the parallel resistance: together they put a resonant peak a few kilohertz up, and the load resistance sets how tall it is. Bass 1 works through it.

## 9. Decibels and bandwidth

@@@ math
Voltage ratio: dB = 20 x log10(V_out / V_in)
Power ratio: dB = 10 x log10(P_out / P_in)
@@@

The factor of 20 versus 10 exists because power goes as voltage squared, and squaring inside a log becomes a factor of two outside it.

Landmarks worth memorizing:

@@@
   0 dB   ratio 1        unchanged
  -3 dB   ratio 0.707    half POWER
  -6 dB   ratio 0.5      half voltage
 -20 dB   ratio 0.1
 +20 dB   ratio 10
 +40 dB   ratio 100
@@@

**Bandwidth** is the span of frequencies a circuit passes without significant attenuation, measured between its -3 dB points.

**Signal-to-noise ratio** is how far the wanted signal sits above the background, in dB. Higher is better.

### Worked example 11

An amplifier turns 20 mV into 2 V.

@@@ math
gain = 2 / 0.020 = 100
dB = 20 x log10(100) = 40 dB
@@@

## 10. Three kinds of power

Because voltage and current can be out of phase, power splits into three quantities.

**Real power (P)**, in watts. Actually converted into work or heat.

@@@ math
P = V_rms x I_rms x cos(phi)
@@@

**Reactive power (Q)**, in VAR. Sloshes back and forth between source and reactive components, doing no work.

@@@ math
Q = V_rms x I_rms x sin(phi)
@@@

**Apparent power (S)**, in VA. Simply V_rms x I_rms, ignoring phase. This is what the wiring and transformers must physically carry.

@@@ math
S = V_rms x I_rms
S = sqrt(P^2 + Q^2)
@@@

They form the **power triangle**, with P along the base, Q vertical, and S as the hypotenuse. Same geometry as the impedance triangle, which is not a coincidence.

**Power factor** is the ratio of real to apparent power:

@@@ math
PF = P / S = cos(phi)
@@@

A power factor of 1 means voltage and current are in phase and nothing circulates uselessly.

### Worked example 12

A motor draws 5 A at 120 V RMS with a power factor of 0.8.

@@@ math
S = 120 x 5 = 600 VA
P = 600 x 0.8 = 480 W
phi = arccos(0.8) = 36.9 degrees
Q = 600 x sin(36.9) = 600 x 0.6 = 360 VAR
Check: sqrt(480^2 + 360^2) = sqrt(230400 + 129600) = sqrt(360000) = 600 VA   correct
@@@

!! Why this matters practically: the motor does 480 W of work, but the wiring carries 600 VA. Size the conductor for 5 A, not for 4 A. Industrial customers are billed on power factor because a poor one makes the utility carry current that performs no work.

## 11. Transformers

Two coils on a shared magnetic core. Changing current in the primary induces voltage in the secondary.

@@@ math
V_s / V_p = N_s / N_p
I_s / I_p = N_p / N_s        current goes the OTHER way
P_s = P_p     ideally, with no losses
@@@

Step voltage up and current steps down proportionally, because power is roughly conserved.

Transformers do nothing on DC: a steady current produces no changing flux, so nothing is induced. Connecting one to DC usually just burns the primary.

### Worked example 13

500 primary turns, 50 secondary turns, fed from 120 V RMS, with a 2 A load on the secondary.

@@@ math
V_s = 120 x 50 / 500 = 12 V
I_p = 2 x 50 / 500 = 0.2 A
Check power: 120 x 0.2 = 24 W, and 12 x 2 = 24 W   consistent
@@@

## 12. Turning AC into DC

The chain inside every wall adapter, in order.

**1. Transformer** steps the voltage down.

**2. Rectifier** converts AC to pulsing DC. A full-wave bridge uses four diodes so BOTH halves of the cycle contribute, instead of discarding half. Output frequency is twice the input, 120 Hz from 60 Hz mains.

**3. Smoothing capacitor** charges on the peaks and discharges between them, flattening the pulses. What remains is called **ripple**.

**4. Regulator** holds the output steady despite input and load changes.

### Ripple, worked

@@@ math
V_ripple = I_load / (f_ripple x C)
@@@

### Worked example 14

A 12 V supply delivering 500 mA, full-wave rectified from 60 Hz so f_ripple is 120 Hz, with a 1000 uF smoothing capacitor.

@@@ math
V_ripple = 0.5 / (120 x 0.001) = 4.17 V
@@@

That is far too much for a 12 V rail. Increase the capacitor:

@@@ math
For 0.5 V ripple:  C = 0.5 / (120 x 0.5) = 8333 uF
@@@

Which is why power supplies contain physically large capacitors. Note also that a full-wave rectifier halves the ripple compared with half-wave, because it charges twice as often.

### The diode drops

A bridge rectifier puts TWO diodes in the conducting path at any moment, so it costs about 1.4 V.

@@@ math
V_{DC peak} = 1.414 x V_{rms} - 1.4     V_rms of the secondary, less two diode drops
@@@

From a 12 V RMS secondary: 12 x 1.414 - 1.4 = 15.6 V peak. That is well above 12 V, which is exactly what a regulator needs to work with.

## 13. PWM

Pulse width modulation controls average delivered power by switching fully on and off rapidly and varying the **duty cycle**, the fraction of each period spent high.

@@@ math
duty cycle = t_on / T
V_average = V_supply x duty cycle
@@@

### Worked example 15

A 12 V supply driving a motor at 30% duty cycle.

@@@ math
V_average = 12 x 0.30 = 3.6 V
@@@

!! PWM is efficient because the switch is never PARTLY on. A transistor fully on drops almost no voltage, and one fully off carries almost no current, so in both states P = V x I is nearly zero. A variable resistor doing the same job dissipates the difference as heat.

Compare: dropping 12 V to 3.6 V for a 1 A load with a resistor wastes 8.4 W as heat. PWM wastes a fraction of a watt.

## 14. Bench instruments

**Multimeter** — voltage, current, resistance, continuity. Gives one averaged number. Cannot show a waveform, so it cannot tell you about noise, ringing, or a glitch. Remember from Electricity 1: voltage in parallel, current in series.

**Oscilloscope** — plots voltage against time. Shows shape, frequency, amplitude, and the glitches a multimeter averages away. When something behaves strangely and the multimeter says everything is fine, this is the instrument that tells you why.

Key controls: volts per division sets the vertical scale, time per division sets the horizontal, and the trigger decides what event starts the sweep. An untriggered trace looks like a smear.

**Function generator** — produces sine, square, or triangle waves at a chosen frequency and amplitude, to drive a circuit under test. Note that many have a 50 ohm output impedance, so the voltage into a high-impedance load reads double the setting.

**Breadboard** — solderless prototyping with internally connected rows. Poor above a few MHz because of stray capacitance between adjacent strips, typically a few pF, plus lead inductance.

## 15. A complete worked design

Design a 5 V supply delivering 300 mA from 120 V mains, and check every stage.

**Stage 1, transformer.** For a 5 V regulator we want roughly 9 to 12 V DC in. Choose a 9 V RMS secondary.

@@@ math
Peak = 9 x 1.414 = 12.7 V
After two bridge diodes: 12.7 - 1.4 = 11.3 V peak
@@@

**Stage 2, smoothing.** Target 1 V ripple, full-wave so f_ripple is 120 Hz.

@@@ math
C = I / (f x V_ripple) = 0.3 / (120 x 1.0) = 2500 uF
Nearest standard: 3300 uF
Actual ripple: 0.3 / (120 x 0.0033) = 0.76 V
@@@

**Stage 3, check the regulator input.** A 7805 needs at least about 7 V in.

@@@ math
Minimum input = 11.3 - 0.76 = 10.5 V     comfortably above 7 V
@@@

**Stage 4, check regulator dissipation.** This is the step people forget.

@@@ math
Voltage across the regulator = 10.9 - 5 = 5.9 V     using the 10.9 V average
P = 5.9 x 0.3 = 1.77 W
@@@

Nearly 2 W of heat. A 7805 in a TO-220 package without a heatsink handles roughly 1 W before it overheats, so **this design needs a heatsink**, or a lower secondary voltage, or a switching regulator instead.

Finding that at the design stage rather than after the part melts is the entire reason for working the numbers.

## 16. Common misconceptions

- "120 V AC means the peak is 120 V." It is the RMS. The peak is 170 V.
- "Reactance dissipates power." It does not. Energy is stored and returned, which is why reactive power does no work.
- "A capacitor blocks AC." It blocks DC and passes AC, more easily as frequency rises.
- "A bigger capacitor always makes a better supply." It reduces ripple but increases inrush current at switch-on, which stresses the rectifier.
- "PWM gives the motor 3.6 V." It gives 12 V in pulses whose AVERAGE is 3.6 V. The distinction matters for anything that responds faster than the switching frequency.

## 17. Practice

1. A sine wave has a 10 V peak. Find RMS and peak-to-peak.
2. Mains is 120 V RMS. Find peak and peak-to-peak.
3. Find X_C for a 10 uF capacitor at 60 Hz.
4. Find X_L for a 100 mH inductor at 1 kHz.
5. R = 300 ohms in series with X_C = 400 ohms. Find impedance magnitude and phase angle.
6. Find the cutoff frequency of an RC low-pass with R = 4.7k and C = 0.01 uF.
7. Design a high-pass filter with a 100 Hz cutoff using a 0.1 uF capacitor. Give the resistor.
8. A transformer has 500 primary and 50 secondary turns, fed from 120 V, with a 3 A secondary load. Find secondary voltage and primary current.
11. A full-wave supply delivers 200 mA with a 2200 uF capacitor from 60 Hz mains. Find the ripple voltage.
12. An amplifier turns 5 mV into 1 V. Express the gain in dB.
13. A 24 V supply drives a heater through PWM at 25% duty. Find the average voltage, and the power into a 12 ohm heater.
14. Explain in one sentence why PWM beats a series resistor for motor control.

## 18. Answers

1. 7.07 V RMS, 20 V peak-to-peak
2. 170 V peak, 340 V peak-to-peak
3. $X_C = 1 / (2 x pi x 60 x 1e-5) = 265 ohms$
4. X_L = 2 x pi x 1000 x 0.1 = 628 ohms
5. |Z| = 500 ohms, phase = 53.1 degrees with current leading
6. $f_c = 1 / (2 x pi x 4700 x 1e-8) = 3386 Hz$
7. $R = 1 / (2 x pi x 100 x 1e-7) = 15915 ohms$, nearest E12 15k
8. V_s = 12 V, I_p = 0.3 A
11. $V_ripple = 0.2 / (120 x 0.0022) = 0.76 V$
12. gain 200, dB = 20 x log10(200) = 46 dB
13. V_avg = 6 V. Power is trickier: the heater sees 24 V for 25% of the time, so $P = (24^2 / 12) x 0.25 = 12 W$. Using 6 V in $V^2/R$ would give 3 W and is WRONG, because power depends on the square of the instantaneous voltage, not the square of the average.
14. Because the switch is never partly on, so it dissipates almost no power, whereas a resistor turns the unwanted voltage difference into heat.

Problem 11 is the one worth rereading. Averaging voltage and then squaring is not the same as squaring and then averaging.

## 19. Before moving on

[] I can convert between peak, peak-to-peak, and RMS in both directions
[] I know why the average of a sine wave is useless and what RMS actually measures
[] I can write both reactance formulas and read the frequency dependence off them
[] I can explain why a capacitor blocks DC but passes AC, in terms of X_C
[] I can compute impedance magnitude and phase for a series RC circuit
[] I can derive the cutoff frequency from the condition R = X_C
[] I can compute ripple voltage and size a smoothing capacitor
[] I can explain PWM efficiency and know why average voltage does not give average power
[] I know which instrument to reach for when a circuit misbehaves
[] I have drilled the "Electricity II" deck at least once


---

## Digital Logic — Gates, Numbers & Sequential Circuits

## 0. Overview

!! FULL LESSON. Covers what microcontroller projects need: number systems, hex and two's complement for reading registers and sensor data, every gate with its truth table, latches and flip-flops, state machines for structuring your code, and digital circuits on a real bench. Pairs with the "Digital Logic Vocabulary" deck. Budget about 2.5 hours.

## 1. Why binary

A transistor is excellent at exactly one thing: being fully on or fully off. It is fast, cheap, and reliable at that, and poor at holding a precise intermediate voltage that stays put.

So we encode everything in two states. The cost is that numbers need more digits. The payoff is enormous **noise immunity**: a signal only has to be recognisably high or recognisably low, so a hundred millivolts of interference changes nothing. An analog signal carrying the same information would be corrupted.

A typical 3.3 V logic family treats anything above about 2.0 V as high and anything below about 0.8 V as low. The gap between is the noise margin, and it is why digital won.

## 2. Binary to decimal

Each position is worth twice the one to its right.

@@@
  1  0  1  1  0  1
 32 16  8  4  2  1

= 32 + 0 + 8 + 4 + 0 + 1 = 45
@@@

### Worked example 1

Convert 1100 1010 to decimal.

@@@
128 64 32 16  8  4  2  1
  1  1  0  0  1  0  1  0

= 128 + 64 + 8 + 2 = 202
@@@

## 3. Decimal to binary

Two methods. Use whichever you find faster, but be able to do one without a calculator.

**Method A, repeated division by 2.** Read the remainders bottom to top.

@@@
202 / 2 = 101 r 0
101 / 2 =  50 r 1
 50 / 2 =  25 r 0
 25 / 2 =  12 r 1
 12 / 2 =   6 r 0
  6 / 2 =   3 r 0
  3 / 2 =   1 r 1
  1 / 2 =   0 r 1

Reading up: 1100 1010
@@@

**Method B, subtract powers of two.** Faster once you know the powers by heart.

@@@
202 - 128 = 74     so bit 128 is 1
 74 -  64 = 10     bit 64 is 1
 10 -  32 no       bit 32 is 0
 10 -  16 no       bit 16 is 0
 10 -   8 = 2      bit 8 is 1
  2 -   4 no       bit 4 is 0
  2 -   2 = 0      bit 2 is 1
                   bit 1 is 0
= 1100 1010
@@@

Know these cold: 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096.

## 4. Bits, bytes, and hex

- **Bit** — one binary digit
- **Nibble** — 4 bits
- **Byte** — 8 bits, values 0 to 255 unsigned
- **MSB** — most significant bit, leftmost, worth the most
- **LSB** — least significant bit, rightmost, worth 1

An n-bit number holds 2^n distinct values, from 0 to 2^n minus 1.

**Hexadecimal** is base 16, using 0-9 then A-F. It exists because one hex digit maps to exactly four bits.

@@@
0000 0   0100 4   1000 8   1100 C
0001 1   0101 5   1001 9   1101 D
0010 2   0110 6   1010 A   1110 E
0011 3   0111 7   1011 B   1111 F
@@@

### Worked example 2

Convert 1100 1010 to hex, then to decimal from the hex.

@@@
1100 = C
1010 = A
So the value is CA

Check: C x 16 + A = 12 x 16 + 10 = 192 + 10 = 202   agrees with example 1
@@@

To convert binary to hex, group into fours FROM THE RIGHT and translate each group. Pad the leftmost group with zeros if needed. That is the whole method, and it never requires arithmetic.

## 5. Binary addition

Four rules:

@@@
0 + 0 = 0
0 + 1 = 1
1 + 0 = 1
1 + 1 = 10      that is, 0 with a carry of 1
@@@

### Worked example 3

Add 1011 and 0110.

@@@
   carry  1 1 1
          1 0 1 1     (11)
        + 0 1 1 0     (6)
        ---------
        1 0 0 0 1     (17)
@@@

Five bits from two four-bit inputs. If the register is only four bits wide, that top bit is lost and the result reads 0001, which is 1. That is **overflow**, and detecting it is a job the hardware must do explicitly.

## 6. Two's complement

How signed integers are actually stored. To negate: **invert every bit, then add 1.**

### Worked example 4

Represent -5 in eight bits.

@@@
  5 = 0000 0101
invert 1111 1010
add 1  1111 1011   = -5
@@@

Check by negating again:

@@@
1111 1011
invert  0000 0100
add 1   0000 0101 = 5    correct
@@@

The MSB acts as a sign bit: 0 for positive, 1 for negative. An eight-bit two's complement byte spans **-128 to +127**, which is asymmetric because zero occupies one of the positive slots.

In general, n bits span -(2^(n-1)) to +(2^(n-1) - 1).

!! Two's complement won for a practical reason, not an aesthetic one. Subtraction becomes addition of the negative, so ONE adder circuit handles both operations. Sign-magnitude and one's complement both need extra hardware and both have two representations of zero.

### Worked example 5

Compute 7 minus 5 in four-bit two's complement.

@@@
 7 = 0111
 5 = 0101, so -5 = 1010 + 1 = 1011

  0111
+ 1011
------
 10010     the fifth bit is discarded
= 0010 = 2     correct
@@@

The carry out of the top bit is simply thrown away, and the answer is right. That is the whole trick.

### Detecting overflow

Overflow in two's complement happens when adding two numbers of the SAME sign gives a result of the opposite sign.

@@@
 0111 (7)
+0001 (1)
-----
 1000 (-8 in four-bit two's complement)
@@@

Two positives gave a negative. That is overflow. Adding a positive and a negative can never overflow.

## 7. The gates

Learn each in plain language, then the table.

@@@
A B | AND  OR  XOR  NAND  NOR  XNOR
0 0 |  0    0    0    1     1     1
0 1 |  0    1    1    1     0     0
1 0 |  0    1    1    1     0     0
1 1 |  1    1    0    0     0     1
@@@

- **AND** — all inputs are 1. "All of these must be true."
- **OR** — at least one input is 1.
- **NOT** — single input, output inverted.
- **NAND** — AND then NOT. Output is 0 ONLY when all inputs are 1.
- **NOR** — OR then NOT. Output is 1 ONLY when all inputs are 0.
- **XOR** — the inputs DIFFER. This is one-bit addition, and it is a parity detector.
- **XNOR** — the inputs are the SAME. An equality detector.

Build these by hand until you no longer need to. Reading a truth table teaches nothing; filling one in teaches the gate.

With n inputs a truth table has 2^n rows. Three inputs is 8 rows, four inputs is 16.

## 8. Functional completeness

NAND alone can build any logic function. So can NOR alone.

### Worked derivations

@@@
NOT A  = A NAND A
         both inputs the same: 1 NAND 1 = 0, 0 NAND 0 = 1   correct

A AND B = NOT (A NAND B) = (A NAND B) NAND (A NAND B)

A OR B  = (NOT A) NAND (NOT B) = (A NAND A) NAND (B NAND B)
@@@

Verify the OR one with a table:

@@@
A B | A NAND A | B NAND B | result NAND
0 0 |    1     |    1     |     0
0 1 |    1     |    0     |     1
1 0 |    0     |    1     |     1
1 1 |    0     |    0     |     1     = OR   correct
@@@

!! This is why fabs optimize so heavily for NAND. If one cell type expresses everything, you can characterize and manufacture that one cell extremely well rather than many cells adequately. NAND is also physically simpler in CMOS than AND, because AND is literally NAND followed by an inverter.

## 9. Boolean algebra

The algebra of true and false. The point is to reduce a circuit before you build it: fewer gates means less area, less power, and less delay.

@@@
Identity:      A + 0 = A          A x 1 = A
Null:          A + 1 = 1          A x 0 = 0
Idempotent:    A + A = A          A x A = A
Complement:    A + A' = 1         A x A' = 0
Double neg:    (A')' = A
Commutative:   A + B = B + A      A x B = B x A
Associative:   A + (B + C) = (A + B) + C
Distributive:  A(B + C) = AB + AC
Absorption:    A + AB = A         A(A + B) = A
@@@

Here + means OR, x means AND, and an apostrophe means NOT.

### De Morgan's laws

@@@
(A x B)' = A' + B'
(A + B)' = A' x B'
@@@

In words: breaking a bar over a group flips the operator. These let you convert between gate types and push inversions to wherever they are cheapest.

### Worked example 6

Simplify F = AB + AB' + A'B.

@@@
AB + AB'         factor A:  A(B + B') = A(1) = A
So F = A + A'B
Absorption variant: A + A'B = A + B
F = A + B
@@@

Three gates plus inverters reduced to one OR gate. Confirm with a truth table:

@@@
A B | AB  AB'  A'B | sum | A+B
0 0 |  0   0    0  |  0  |  0
0 1 |  0   0    1  |  1  |  1
1 0 |  0   1    0  |  1  |  1
1 1 |  1   0    0  |  1  |  1     identical   correct
@@@

Always verify a simplification with a table. It takes a minute and catches algebra slips.

## 10. Karnaugh maps

A grid arrangement of a truth table where ADJACENT CELLS DIFFER BY ONE BIT. Group the 1s into rectangles of 1, 2, 4, or 8, and each doubling of group size cancels one variable.

### Worked example 7

F is 1 for the minterms A'B'C', A'B'C, AB'C', AB'C.

@@@
        BC
      00  01  11  10
A 0 [  1   1   0   0 ]
  1 [  1   1   0   0 ]
@@@

Note the column order 00, 01, 11, 10, which is Gray code so neighbours differ by one bit. That ordering is the whole point.

All four 1s form one rectangle. Inside it, A changes and C changes, so both cancel. B is 0 throughout.

@@@
F = B'
@@@

Four minterms collapse to a single inverter. Rules: bigger groups are better, groups must be powers of two, they may wrap around the edges, and they may overlap.

## 11. Sum of products

Expressing a function as ORed AND terms, such as AB + CD. It maps directly onto a two-level structure: a layer of AND gates feeding one OR gate.

Read it straight off a truth table: for each row where the output is 1, write the AND term that makes that row true, then OR them all.

Two levels means predictable depth and therefore predictable delay, which is why the form matters.

## 12. Combinational vs sequential

**Combinational** — output depends only on the inputs RIGHT NOW. No memory, no clock. Adders, multiplexers, decoders.

**Sequential** — output depends on inputs AND stored past state. Needs memory elements and usually a clock. Counters, registers, state machines.

!! Ask this question first about every circuit you meet. It sorts all of digital logic into two halves, and the analysis methods are completely different.

## 13. Adders

### Half adder

Adds two bits, giving sum and carry.

@@@
A B | Sum  Carry
0 0 |  0     0
0 1 |  1     0
1 0 |  1     0
1 1 |  0     1

Sum = A XOR B
Carry = A AND B
@@@

It cannot accept a carry IN, so it only works for the lowest bit.

### Full adder

Adds two bits plus a carry-in.

@@@
A B Cin | Sum  Cout
0 0  0  |  0     0
0 0  1  |  1     0
0 1  0  |  1     0
0 1  1  |  0     1
1 0  0  |  1     0
1 0  1  |  0     1
1 1  0  |  0     1
1 1  1  |  1     1

Sum  = A XOR B XOR Cin
Cout = AB + Cin(A XOR B)
@@@

Read the pattern: Sum is 1 when an ODD number of inputs are 1. Cout is 1 when at least TWO inputs are 1. Stating it that way makes the table memorable.

### Ripple-carry delay

Chain n full adders so each carry-out feeds the next carry-in. Simple, and slow: the top bit cannot settle until the carry has propagated all the way through.

### Worked example 8

An 8-bit ripple-carry adder where each full adder has 3 ns carry delay.

@@@
Total worst-case delay = 8 x 3 = 24 ns
Maximum clock frequency = 1 / 24 ns = 41.7 MHz
@@@

A 32-bit version would be 96 ns, so under 11 MHz. That is why real processors use carry-lookahead adders, which compute the carries in parallel at the cost of many more gates.

## 14. Multiplexers, decoders, encoders

**Multiplexer (MUX)** — selects one of several inputs to pass through, chosen by select lines. A hardware switch. An n-bit select chooses among 2^n inputs, so 3 select lines means an 8-to-1 MUX.

@@@
2-to-1 MUX:  Y = (S' x A) + (S x B)
@@@

**Demultiplexer** — the reverse: routes one input to one of several outputs.

**Decoder** — converts an n-bit input into ONE active line out of 2^n. A 3-to-8 decoder has 3 inputs and 8 outputs, exactly one of which is high. Used for memory address decoding and driving displays.

**Encoder** — the reverse: turns one active line into a binary code.

## 15. Latches and flip-flops

**Latch** — LEVEL-sensitive. It follows its input the whole time the enable is asserted, so it is transparent during that window.

**Flip-flop** — EDGE-sensitive. It captures its input only at a clock edge and holds it until the next one.

!! That distinction matters enormously. A latch is transparent while enabled, so a glitch during that window propagates straight through. A flip-flop samples at one instant, which is what makes large synchronous designs predictable and analysable.

**D flip-flop** — on each clock edge it stores whatever is on D. The building block of everything.

@@@
D  Clk    | Q next
0  rising | 0
1  rising | 1
X  other  | Q held
@@@

**Register** — a group of D flip-flops storing a multi-bit value together, all clocked from the same signal.

**Counter** — advances through a numeric sequence on each clock edge. An n-bit counter counts 0 to 2^n minus 1, then wraps.

**Shift register** — a chain of flip-flops moving data one position per clock. Used for serial-to-parallel conversion, which is how a UART receives bytes.

## 16. Timing

**Clock** — the periodic signal synchronising when sequential elements update.

**Clock edge** — rising is low to high, falling is high to low. A flip-flop triggers on one or the other.

**Setup time (t_su)** — how long data must be stable BEFORE the clock edge.

**Hold time (t_h)** — how long it must remain stable AFTER the edge.

Violate either and the flip-flop may capture an indeterminate value, a condition called **metastability**. The output sits between valid levels for an unpredictable time before settling randomly. It cannot be eliminated, only made unlikely, which is why crossing between clock domains uses two chained flip-flops as a synchroniser.

**Propagation delay (t_pd)** — time from an input changing to the output settling. It accumulates through chained gates.

**Critical path** — the SLOWEST path through a combinational block. It sets the maximum clock frequency.

### The fundamental timing equation

@@@
T_clock  >=  t_clk-to-Q  +  t_logic  +  t_setup
@@@

The clock period must cover the time for the launching flip-flop to produce its output, plus the combinational delay, plus the setup requirement of the capturing flip-flop.

### Worked example 9

A design has t_clk-to-Q = 0.8 ns, worst-case combinational delay 6.4 ns, and t_setup = 0.5 ns. Find the maximum clock frequency.

@@@
T_min = 0.8 + 6.4 + 0.5 = 7.7 ns
f_max = 1 / 7.7 ns = 130 MHz
@@@

### Worked example 10

You want 200 MHz from the same flip-flops. What combinational delay is allowed?

@@@
T = 1 / 200 MHz = 5.0 ns
t_logic <= 5.0 - 0.8 - 0.5 = 3.7 ns
@@@

The logic must shrink from 6.4 ns to 3.7 ns, which usually means pipelining: split the combinational block in half and put a register in the middle. Throughput doubles; latency in clock cycles goes up by one.

!! Speeding up anything OTHER than the critical path buys you nothing at all. That single fact drives most of physical design, and it is why Semiconductors Unit 3 spends so long on timing closure.

## 17. State machines

A finite state machine occupies one of a fixed set of states and moves between them based on inputs.

### Worked example 11

A turnstile with two states, Locked and Unlocked, and two inputs, coin and push.

@@@
Current   Input | Next      Output
Locked    coin  | Unlocked  unlock
Locked    push  | Locked    stay locked
Unlocked  coin  | Unlocked  nothing
Unlocked  push  | Locked    lock behind them
@@@

Two states need one bit of storage, so one flip-flop. With Locked encoded as 0 and Unlocked as 1:

@@@
Next state = (coin) OR (state AND NOT push)
@@@

**Moore machine** — output depends only on the current state. **Mealy machine** — output depends on state AND input. Mealy needs fewer states; Moore has cleaner timing because outputs change only at clock edges.

Traffic controllers, communication protocols, vending machines, and most of the control logic inside a processor are all FSMs.

## 18. Practical odds and ends

**Tri-state buffer** — an output that can be driven high, driven low, or DISCONNECTED into a high-impedance state. It lets several devices share one bus line without fighting. Two devices driving opposite values onto one wire is a short circuit through both output stages.

**Fan-out** — how many gate inputs one output can drive while holding valid logic levels. Exceed it and edges slow down and levels degrade. Fix it with a buffer.

**Glitch (hazard)** — a brief wrong output from unequal path delays converging on a gate. Harmless in synchronous logic if it settles before the clock edge; dangerous in asynchronous logic, where it may be latched.

## 19. A complete worked design

Design a 2-bit magnitude comparator that outputs 1 when A is greater than B, where A is A1A0 and B is B1B0.

**Step 1, the truth table.** Four inputs means 16 rows. A greater than B in these cases:

@@@
A=01 (1) > B=00 (0)
A=10 (2) > B=00, 01
A=11 (3) > B=00, 01, 10
@@@

Six rows out of sixteen produce a 1.

**Step 2, reason it out rather than expand all sixteen terms.** A is greater when either:

- The high bits differ and A1 is the 1: A1 AND NOT B1
- The high bits are EQUAL and the low bits decide: (A1 XNOR B1) AND A0 AND NOT B0

@@@
GT = A1 x B1' + (A1 XNOR B1) x A0 x B0'
@@@

**Step 3, verify a few rows.**

@@@
A=10, B=01:  A1=1 B1=0, so first term is 1. GT = 1   correct
A=01, B=10:  A1=0 so first term 0. A1 XNOR B1 = 0 XNOR 1 = 0, second term 0. GT = 0   correct
A=11, B=10:  A1=1 B1=1, first term 0. XNOR = 1, A0=1, B0'=1, second term 1. GT = 1   correct
A=10, B=10:  first term 0. XNOR=1, A0=0, so second term 0. GT = 0   correct, they are equal
@@@

**Step 4, count the gates and estimate delay.** One inverter for B1, one AND, one XNOR, one inverter for B0, one three-input AND, one OR. Longest path is roughly XNOR then AND then OR, so about three gate delays.

Notice the method: reason about the structure of the problem rather than mechanically expanding every minterm. That scales to four bits; expanding 256 rows does not.

## 20. Common misconceptions

- "A latch and a flip-flop are the same." One is transparent while enabled, the other samples at an instant.
- "Overflow means the answer is too big for the computer." It means too big for that REGISTER WIDTH.
- "The MSB being 1 means the number is negative." Only if the value is being INTERPRETED as signed. The same bits are 251 unsigned or -5 signed; the bits carry no interpretation.
- "Two's complement is just flipping the bits." That is ONE'S complement. Two's complement adds 1 afterwards.

## 21. Practice

1. Convert 1101 0110 to decimal and to hex.
2. Convert 173 to binary and to hex.
3. Write the 8-bit two's complement representation of -37.
4. Compute 12 minus 9 using four-bit two's complement addition, showing the discarded carry.
5. What range does a 12-bit two's complement number cover?
6. Build the full truth table for a three-input XOR. How many rows?
7. Show with a truth table that A NAND A equals NOT A.
13. For each, say combinational or sequential: a 4-bit adder, a shift register, a decoder, a counter, a multiplexer, a tri-state buffer.
14. Explain in one sentence why a latch and a flip-flop are not interchangeable.
15. An 8-bit counter is clocked at 1 MHz. How long until it wraps around?

## 22. Answers

1. 214, and D6
2. 1010 1101, and AD
3. 37 = 0010 0101; invert = 1101 1010; add 1 = 1101 1011
4. 9 = 01001 so -9 = 0111 in four bits (1001 inverted is 0110, plus 1 is 0111). 1100 + 0111 = 1 0011, discard the carry, giving 0011 = 3. Correct.
5. -2048 to +2047
6. 8 rows. Output is 1 when an ODD number of inputs are 1: rows 001, 010, 100, 111.
7. A=0 gives 0 NAND 0 = 1. A=1 gives 1 NAND 1 = 0. That is NOT A.
13. Combinational: adder, decoder, multiplexer, tri-state buffer. Sequential: shift register, counter.
14. A latch is transparent while enabled so glitches pass through, whereas a flip-flop samples only at the clock edge.
15. 256 counts at 1 microsecond each = 256 microseconds.

## 23. Before moving on

[] I can convert between binary, decimal, and hex without a calculator
[] I can negate a number in two's complement and state the range for n bits
[] I can explain why two's complement won on hardware cost
[] I can detect overflow by the sign rule
[] I can write every gate truth table from memory
[] I can derive NOT, AND, and OR from NAND alone
[] I can classify any circuit as combinational or sequential immediately
[] I have drilled the "Digital Logic Vocabulary" deck at least once


---

## Semiconductors 1 — Materials & Devices

## 0. Overview

!! FULL LESSON. Covers the semiconductors you wire into your own builds: the PN junction and diodes, how transistors and MOSFETs switch, reading a MOSFET's I-V curve, and how NMOS and PMOS combine in CMOS logic. Pairs with the "Semiconductor Vocabulary I" deck. Budget about 1.5 hours.

## 1. The one idea

A conductor always conducts. An insulator never does. A semiconductor conducts **when you tell it to**, and the entire electronics industry is built on that controllability.

## 2. Bands, with numbers

Electrons in a solid occupy allowed energy ranges called bands.

- **Valence band** — electrons bound to atoms. Cannot move, carry no current.
- **Conduction band** — electrons free to move and carry current.
- **Band gap (Eg)** — the energy needed to jump from one to the other.

@@@
Copper        no gap, bands overlap     conductor
Germanium     Eg = 0.67 eV              semiconductor
Silicon       Eg = 1.12 eV              semiconductor
Gallium arsenide  Eg = 1.42 eV          semiconductor
Silicon dioxide   Eg = 9 eV             insulator
Diamond       Eg = 5.5 eV               insulator
@@@

At room temperature, thermal energy is about 0.026 eV. Compare that to the gaps and the picture becomes clear: silicon's 1.12 eV means only a tiny fraction of electrons get across from heat alone, but the number is not zero and it can be manipulated.

Note that the gap falls slightly as temperature rises, which is why leakage current worsens when a chip gets hot, which generates more heat. That feedback is a real design constraint.

## 3. Why silicon specifically

Germanium was used first and has a smaller gap, meaning easier conduction. Silicon won anyway, for practical reasons:

- Abundant and cheap, being most of ordinary sand.
- The larger gap means it tolerates higher temperatures before leakage swamps the signal. Germanium devices become unreliable above about 70 C; silicon works past 150 C.
- **It forms a stable native oxide.** Heat silicon in oxygen and SiO2 grows directly on the surface, and that oxide is an excellent insulator with a 9 eV gap.

!! That last point decided the industry. A MOSFET needs a very thin, very good insulator between gate and channel. Silicon grows its own, cleanly, at a controllable rate. Germanium's oxide is water-soluble and useless. Silicon beat a material with better raw electrical properties because of a manufacturing accident of chemistry.

## 4. Intrinsic and extrinsic

**Intrinsic** silicon is pure. Carriers come only from thermal excitation, and the concentration is:

@@@ math
n_i = 1.0 x 10^10 carriers per cubic cm at 300 K
@@@

Compare with silicon's atom density of 5 x 10^22 per cubic cm. So about one atom in five trillion contributes a carrier. That is why pure silicon conducts poorly, and why its conductivity depends violently on temperature. Not useful on its own.

**Extrinsic** silicon has been doped. Conductivity is now set by dopant concentration rather than temperature, which makes it predictable and therefore usable.

## 5. Doping

Silicon has 4 valence electrons and bonds to 4 neighbours, forming a complete lattice with nothing spare.

**N-type** — add an atom with 5 valence electrons, such as phosphorus or arsenic. Four bond into the lattice; the fifth is loosely held and free to move. That atom is a **donor**. Mobile carriers are negative electrons, hence N.

**P-type** — add an atom with 3 valence electrons, such as boron. It leaves one bond unfilled, creating a **hole**. That atom is an **acceptor**. Mobile carriers behave positively, hence P.

### Worked example 1

Silicon doped with 10^16 phosphorus atoms per cubic cm. How much does conductivity change?

@@@
Intrinsic carriers:  1.0 x 10^10 per cm3
Doped carriers:      1.0 x 10^16 per cm3
Ratio: one million times more carriers
@@@

And the dopant is still only 10^16 in 5 x 10^22 atoms, which is about two parts per ten million. A trace impurity changes conductivity by six orders of magnitude. That extreme sensitivity is exactly why fabs are obsessive about contamination: an unintended impurity at the same concentration would be equally effective.

### The mass action law

@@@ math
n x p = n_i^2
@@@

Electron and hole concentrations multiply to a constant. Dope for more electrons and the hole population falls proportionally. The abundant carrier is called the **majority** carrier and the scarce one the **minority** carrier.

## 6. Holes and mobility

A hole is the ABSENCE of an electron. When a neighbouring electron moves in to fill it, the hole appears where that electron came from, so the hole appears to travel the other way.

It is not a particle. It is a bookkeeping device, and an extremely effective one: treating the absence as a positive carrier lets the same equations serve both material types.

### Mobility

@@@
Electron mobility in silicon:  about 1400 cm2/(V s)
Hole mobility in silicon:      about 450 cm2/(V s)
@@@

Electrons move roughly **three times faster** than holes. That single asymmetry propagates all the way up: it is why NMOS transistors are faster than PMOS, and why a PMOS device is typically made two to three times WIDER than its NMOS partner to match drive strength in a CMOS gate.

## 7. The PN junction

Put p-type against n-type. Free electrons from the n-side diffuse across and recombine with holes on the p-side.

That leaves a zone at the boundary with no free carriers, the **depletion region**. The atoms left behind are ionised and therefore charged, so an internal electric field builds up that eventually stops further diffusion. Equilibrium.

The resulting **built-in potential** is roughly 0.6 to 0.7 V for silicon, and that is where the familiar diode drop comes from. It is not arbitrary; it is the height of the barrier the junction builds for itself.

!! This one structure is the building block of diodes, transistors, solar cells, and LEDs. Everything downstream is a variation on it.

## 8. Biasing

**Forward bias** — positive to the p-side. The applied field opposes the internal one, the depletion region NARROWS, the barrier drops, and current flows once you exceed roughly 0.7 V.

**Reverse bias** — the other way. The depletion region WIDENS, the barrier grows, and essentially no current flows except a small leakage.

That asymmetry is exactly what a diode is.

### The diode equation

@@@ math
I = I_s x (e^(V / (n x V_T)) - 1)

V_T = kT / q ≈ 0.026 V     at room temperature
@@@

The exponential explains why the "0.7 V drop" is an approximation rather than a fixed property. Current rises so steeply with voltage that the drop barely moves across a wide current range, so treating it as constant is a good engineering shortcut.

### Worked example 2

At room temperature, how much extra voltage increases diode current tenfold?

@@@ math
For ten times the current: e^(VV / 0.026) = 10
ΔV = 0.026 x ln(10) = 0.026 x 2.303 = 0.060 V
@@@

Sixty millivolts per decade of current. So a diode at 1 mA and the same diode at 10 mA differ by only 60 mV, which is why the 0.7 V approximation survives.

## 9. Transistors

Three terminals, where a signal at one controls a much larger current between the other two. That definition covers both switching and amplification.

**BJT** — base, collector, emitter. Controlled by base CURRENT. Uses both electrons and holes, hence bipolar. Excellent for analog amplification, but it draws continuous base current, which makes it unsuitable for packing billions onto a chip.

**MOSFET** — gate, source, drain. Controlled by gate VOLTAGE across a thin oxide. The gate is insulated, so it draws essentially no steady current.

!! That is why every digital chip is MOSFET-based. A gate drawing no steady current costs almost nothing to hold in a state. Multiply by ten billion transistors and it is the difference between a warm chip and a physically impossible one.

## 10. How a MOSFET works

Take an n-channel MOSFET: a p-type substrate, two n-type regions forming source and drain, and a gate over the gap on a thin insulating oxide.

1. **No gate voltage.** Source and drain are separated by p-type material. Between them sit two back-to-back PN junctions, one of which is always reverse biased. No conducting path. The transistor is OFF.

1. **Raise the gate voltage.** The field across the oxide repels holes from the surface region and attracts electrons toward it.

1. **Past the threshold voltage (Vth).** Enough electrons gather that the thin surface layer INVERTS to n-type, forming a conducting **channel** between source and drain.

1. **Current flows.** Raise the gate further and the channel gets stronger, carrying more current.

The gate never touches the channel. It works purely through the field across the oxide, which is the "field effect" in the name.

### Operating regions

@@@
Cutoff:      V_GS < Vth               no channel, off
Triode:      V_GS > Vth, V_DS small   acts like a voltage-controlled resistor
Saturation:  V_GS > Vth, V_DS large   channel pinches off at the drain, current
                                      becomes roughly independent of V_DS
@@@

Digital logic uses cutoff and triode: a switch that is off or is a low resistance. Analog amplification uses saturation, where the device acts as a current source controlled by gate voltage.

Confusingly, "saturation" means the opposite thing in a BJT, where it means fully on. Know which device you are discussing.

## 11. NMOS, PMOS, CMOS

**NMOS** — on p-type substrate, conducts when the gate goes HIGH. Electrons carry the current, so it is faster.

**PMOS** — on n-type substrate, conducts when the gate goes LOW. Holes carry the current, so it is slower and must be made wider.

**CMOS** — complementary MOS, using both, wired so that in either steady state ONE IS OFF.

### The CMOS inverter, worked

One PMOS on top connected to the supply, one NMOS below connected to ground, gates tied together as the input, drains tied together as the output.

@@@
Input LOW (0 V):
  PMOS: V_GS is negative, so it is ON
  NMOS: V_GS is 0, below Vth, so it is OFF
  Output pulled HIGH through the PMOS

Input HIGH (V_dd):
  PMOS: V_GS is 0, so it is OFF
  NMOS: V_GS is V_dd, above Vth, so it is ON
  Output pulled LOW through the NMOS
@@@

In BOTH stable states, exactly one device is off, so no path exists from supply to ground. Current flows only during the brief moment of switching when both are partly on.

!! That property is why a CMOS chip draws almost nothing while it holds a value: current flows only while it switches.

## 12. Power, quantified

@@@ math
P_dynamic = alpha x C x V^2 x f

alpha = activity factor, the fraction of cycles a node switches
C     = switched capacitance
V     = supply voltage
f     = clock frequency
@@@

Three consequences fall straight out of that equation:

- Power scales **linearly** with frequency. Doubling the clock doubles dynamic power.
- Power scales with the **SQUARE** of voltage. Cutting voltage 30% cuts power roughly in half.
- Power scales with **activity**. Stop a block switching and its dynamic power goes to zero, which is exactly what clock gating exploits.

### Worked example 3

A block has 2 nF of switched capacitance, runs at 1 GHz on 1.0 V, with an activity factor of 0.15.

@@@ math
P = 0.15 x 2e-9 x 1.0^2 x 1e9 = 0.30 W
@@@

Now drop the voltage to 0.8 V and the clock to 800 MHz:

@@@ math
P = 0.15 x 2e-9 x 0.64 x 0.8e9 = 0.154 W
@@@

A 20% voltage reduction and 20% frequency reduction cut power by nearly half, at a 20% performance cost. That trade is the whole basis of dynamic voltage and frequency scaling.

### Static power

@@@ math
P_static = I_leakage x V
@@@

Leakage flows continuously even when nothing switches. It comes from sub-threshold conduction (the device is never perfectly off) and gate tunnelling through an oxide only a few atoms thick.

Leakage worsens as transistors shrink and as temperature rises. In older processes it was negligible; at modern nodes it can be a substantial share of total power, and it is the reason a phone still drains its battery while idle.

## 13. What limits a transistor

**Threshold voltage.** Lower it and the device switches faster at lower supply voltage. But sub-threshold leakage rises exponentially as Vth falls, so you cannot simply keep lowering it. That tension sits at the heart of modern process design.

**Oxide thickness.** Thinner oxide gives the gate stronger control over the channel. Below about 2 nm, electrons tunnel straight through it. High-k dielectrics exist to break that deadlock: a physically thicker layer of higher-permittivity material gives the same electrical coupling without the tunnelling.

**Short-channel effects.** As the channel shortens, the drain's field starts influencing the channel directly, weakening the gate's control. FinFET and gate-all-around structures exist to restore it by wrapping the gate around more of the channel.

## 14. From device to chip

- **Wafer** — a thin disc of single-crystal silicon, typically 300 mm, on which many chips are made at once.
- **Die** — one individual chip cut from a finished wafer.
- **Integrated circuit** — many transistors and their connections fabricated together on one piece of semiconductor.
- **VLSI** — very large scale integration, hundreds of thousands to billions of transistors on one chip. The term is historical, following SSI, MSI, and LSI, but it still names the discipline.
- **Process node** — the label for a manufacturing generation, such as 5 nm. Once it meant physical gate length; today it is a generation name, and the numbers are NOT comparable between foundries.
- **Moore's Law** — Gordon Moore's 1965 observation that transistor count per chip roughly doubles every two years. An economic trend the industry organised itself to meet, not a law of physics, and it has been slowing.

## 15. Common misconceptions

- "Gate current controls a MOSFET." It is voltage controlled and its gate current is essentially zero. That is BJT thinking.
- "CMOS uses no power." It uses none STATICALLY, in the ideal case. Switching power and leakage are both real.
- "A diode drops exactly 0.7 V." It drops roughly that over a wide current range because the relationship is exponential.

## 16. Practice

5. Describe what physically happens at a PN junction the instant the materials are joined.
6. A diode carries 1 mA at 0.65 V. Roughly what voltage gives 10 mA?
7. Walk through what happens inside an NMOS transistor as gate voltage rises from 0 past threshold.
8. Name the three MOSFET operating regions and say which digital logic uses.
9. Explain in one sentence why CMOS consumes almost no static power.

## 17. Answers

5. Electrons diffuse from n to p and recombine with holes, leaving a carrier-free depletion region of ionised atoms whose field eventually halts further diffusion.
6. About 0.71 V, since 60 mV per decade.
7. See "How a MOSFET works" in the Transistors module.
8. Cutoff, triode, saturation. Digital logic uses cutoff and triode.
9. Because in either stable state one of the complementary devices is off, so no path exists from supply to ground.

## 18. Before moving on

[] I can describe a depletion region and what forward and reverse bias do to it
[] I can walk through MOSFET operation from gate voltage to channel formation
[] I can name the three operating regions and say which digital logic uses
[] I can trace the CMOS inverter in both input states and explain why neither draws static current
[] I have drilled the "Semiconductor Vocabulary I" deck at least once


---

## Semiconductors 2 — Fabrication & Process

## 0. Overview

!! FULL LESSON. Covers crystal growth, the patterning loop, lithography with its resolution limit, doping, deposition, interconnect, and the yield economics that drive the whole industry. Pairs with the "Semiconductor Vocabulary II" deck. Budget about 2.5 hours. Do Unit 1 first.

## 1. The shape of the whole process

A chip is not carved. It is built up in layers, and the same short loop repeats dozens of times:

@@@
1. DEPOSIT or GROW a layer of material
2. PATTERN it, using light through a mask
3. ETCH away what the pattern exposed
4. DOPE or FILL where needed
@@@

Hold that loop in your head and every individual step below becomes a variation on one of four moves. A modern process runs this loop 60 to 100 times, using 40 to 80 masks, over about three months per wafer.

## 2. From sand to wafer

**Czochralski process** — a seed crystal is dipped into molten silicon and slowly withdrawn while rotating, drawing up a single continuous crystal.

It matters that it is ONE crystal. Grain boundaries in a polycrystalline material scatter carriers and trap charge, which would ruin device behaviour and make every transistor different from its neighbours.

**Ingot** — the resulting cylinder, up to two metres long and 300 mm across.

**Slicing and polishing** — sawn into thin discs, then lapped and polished to a mirror finish.

!! Wafer flatness is not cosmetic. Lithography has almost no depth of focus, on the order of a hundred nanometres, so a wafer that is not extremely flat simply will not image sharply across its whole surface.

**Epitaxy** — growing a fresh crystalline layer on top that continues the underlying crystal structure. Gives a cleaner, more precisely doped surface layer than the bulk wafer beneath.

### Worked example 1, dies per wafer

A 300 mm wafer, dies 10 mm x 10 mm.

@@@
Wafer area = pi x 150^2 = 70686 mm2
Die area = 100 mm2
Ideal count = 70686 / 100 = 707
@@@

Real count is lower, because square dies cannot tile a circle perfectly and the edge is unusable. A rough correction subtracts a term proportional to the circumference:

@@@
Usable is typically 85 to 90% of ideal, so about 620 dies
@@@

Now try 20 mm x 20 mm dies:

@@@
Die area = 400 mm2
Ideal = 70686 / 400 = 177, usable about 145
@@@

Four times the area gives about a quarter the dies, as expected. Section 11 shows why the cost penalty is worse than that.

## 3. Oxidation

Heating the wafer in oxygen or steam grows a silicon dioxide layer. It serves three roles: the MOSFET gate insulator, a mask against doping, and insulation between layers.

Gate oxide in a modern process is only a few atomic layers thick, which is why growth rate must be controlled to within fractions of a nanometre.

## 4. Photolithography

The patterning step, and the one that gates the entire industry.

@@@
1. COAT the wafer with photoresist, a light-sensitive polymer
2. EXPOSE it through a mask carrying the pattern for that layer
3. DEVELOP it, dissolving the soluble regions, leaving a stencil
@@@

**Positive resist** — exposed regions wash away. **Negative resist** — exposed regions harden and the rest washes away.

**Mask (reticle)** — the patterned plate for one layer. A modern chip needs dozens, and a full mask set costs millions of dollars. That cost is exactly why a respin hurts, and why verification gets the effort it does.

### The resolution limit

@@@
Resolution = k1 x lambda / NA

lambda = wavelength of the light
NA     = numerical aperture of the lens
k1     = a process factor, around 0.25 to 0.4
@@@

Only three levers. You can shorten the wavelength, increase the aperture, or improve the process factor.

### Worked example 2

Deep-ultraviolet lithography at 193 nm with NA of 1.35 and k1 of 0.3:

@@@
Resolution = 0.3 x 193 / 1.35 = 43 nm
@@@

Now EUV at 13.5 nm with NA of 0.33:

@@@
Resolution = 0.3 x 13.5 / 0.33 = 12 nm
@@@

That is the entire argument for EUV. The wavelength dropped by a factor of 14, and the achievable feature size dropped with it despite a worse aperture.

EUV machines cost hundreds of millions each, weigh as much as a bus, and only ASML makes them. That is why EUV access became a matter of national policy rather than procurement.

Before EUV, the industry squeezed sub-wavelength features out of 193 nm light using multi-patterning: exposing the same layer two, three, or four times with offset masks. It works, and it multiplies cost and cycle time.

## 5. Etching

Removing material through the openings in the resist.

- **Wet etching** uses liquid chemicals. It cuts sideways as well as down, undercutting the mask. **Isotropic.**
- **Dry or plasma etching** uses ionised gas accelerated at the surface, cutting straight down. **Anisotropic.**

Small features require anisotropic etching. Undercut of even twenty nanometres destroys a feature that is only forty nanometres wide, so wet etching is confined to bulk removal and cleaning.

## 6. Doping, precisely

**Ion implantation** — dopant ions are accelerated to high energy and fired into the wafer. Beam ENERGY sets the depth and beam CURRENT sets the dose, so both are directly and independently controllable.

**Annealing** — heating afterwards to repair the crystal damage the bombardment caused and to move dopant atoms onto proper lattice sites, where they become electrically active. An implanted but unannealed dopant does nothing useful.

Modern processes use rapid thermal annealing, seconds rather than hours, because every moment at high temperature lets dopants diffuse sideways and blur the junctions you carefully defined.

**Diffusion** — the older thermal method. Simpler, but the dopant spreads laterally as well as vertically, which is unacceptable at small dimensions.

## 7. Deposition

- **CVD (chemical vapour deposition)** — reactive gases flow over the heated wafer and a solid product forms on the surface. The workhorse.
- **PVD and sputtering** — atoms knocked off a solid target by plasma land on the wafer. Common for metals.
- **ALD (atomic layer deposition)** — one atomic layer at a time via self-limiting surface reactions. Slow, but gives near-perfect thickness control, which is exactly what a two-nanometre high-k gate dielectric requires.

The tradeoff is throughput against control. ALD is used where a single atomic layer matters and nowhere else, because it is far slower.

## 8. CMP

**Chemical mechanical planarization** polishes the wafer flat between layers using a chemical slurry and a rotating pad.

It is unavoidable because every added layer introduces topography, and lithography cannot focus on an uneven surface. Without CMP, stacking a dozen metal layers would be impossible. It is one of the enabling inventions that made modern multi-layer chips practical, and it is conceptually crude next to everything around it.

## 9. Interconnect

**Metallization** — depositing and patterning the metal that connects transistors. Aluminium historically, copper in modern processes for its lower resistance.

**Via** — a vertical metal-filled hole connecting one wiring layer to the next. Horizontal connections are traces; vertical ones are vias.

**Damascene process** — etch trenches FIRST, fill with copper, then polish the excess away with CMP. The process was inverted because copper is very difficult to etch directly. Named after the metal inlay technique from Damascus.

**FEOL and BEOL** — front-end-of-line builds the transistors in and on the silicon. Back-end-of-line builds the metal stack above them. Modern chips have a dozen or more metal layers, and at advanced nodes interconnect delay can exceed transistor delay, which inverts the old intuition that gates are the slow part.

## 10. The cleanroom

Air filtered to an extreme particle limit, with staff in full coveralls because human skin sheds constantly.

A single dust particle landing in the wrong place kills a die, and features are far smaller than a typical airborne particle. A 10 micron speck is enormous next to a 5 nm feature: roughly the ratio of a boulder to a grain of sand.

## 11. Yield, and why it is everything

**Defect density (D)** — defects per square centimetre.

**Yield (Y)** — the fraction of dies that work. A common model:

@@@
Y = e^(-D x A)         where A is die area
@@@

### Worked example 3

Defect density 0.1 per cm2.

@@@
Die of 1 cm2:   Y = e^(-0.1 x 1)  = 0.905  =  90.5%
Die of 2 cm2:   Y = e^(-0.1 x 2)  = 0.819  =  81.9%
Die of 4 cm2:   Y = e^(-0.1 x 4)  = 0.670  =  67.0%
Die of 8 cm2:   Y = e^(-0.1 x 8)  = 0.449  =  44.9%
@@@

Doubling die area does not double the cost per working die. It compounds, because you get both fewer dies AND a lower fraction of them working.

### Worked example 4, the chiplet argument

Compare one 600 mm2 die against four 150 mm2 chiplets, at D = 0.1 per cm2.

@@@
Monolithic: A = 6 cm2, Y = e^(-0.6) = 0.549
Chiplet:    A = 1.5 cm2, Y = e^(-0.15) = 0.861 per chiplet
@@@

From one wafer you get roughly 110 large dies, of which about 60 work. Or roughly 440 small dies, of which about 379 work, yielding about 94 complete four-chiplet sets.

!! That is the entire chiplet argument in one calculation: more working product from the same wafer. The cost is advanced packaging to connect them, plus the power and latency of signals crossing between dies. The economics won.

Yield drives cost more than anything else, because a wafer costs roughly the same whether the dies on it work or not.

## 12. Precision and variation

**Critical dimension** — the smallest feature the process must reproduce accurately, and how tightly it is held across the wafer is a core quality measure.

**Overlay** — how accurately each new mask layer aligns to those already present. Perfect individual layers still fail if they do not line up, and overlay budgets are a fraction of the critical dimension.

**Process variation** — unavoidable differences from manufacturing tolerances. Two identical-by-design transistors will not switch at exactly the same voltage or speed. Designs must work across the full spread, which is why timing analysis checks fast, typical, and slow corners.

At small nodes, **random dopant fluctuation** becomes significant: a channel may contain only tens of dopant atoms, so the exact number is statistical and the threshold voltage varies from device to device.

## 13. Test, cut, package

**Wafer sort (probe test)** — electrically testing every die while still on the wafer using fine probes, so bad dies are marked and never packaged. Packaging a dead die is pure waste.

**Dicing** — sawing or laser-cutting the wafer into individual dies along the scribe lines.

**Packaging** — enclosing the die in a housing that protects it, carries heat away, and provides pins or balls connecting to a board.

**Wire bonding** — fine gold or aluminium wires from die pads to package leads. Cheap and simple, limited in pin count, and adds inductance.

**Flip chip** — the die is mounted face down and connected through solder bumps directly to the package. Far more connections and much shorter paths, which matters at high frequency and high pin count.

**Binning** — testing finished chips and sorting by the speed or feature set they actually achieved.

!! Binning exists because of process variation. The spread is unavoidable, so rather than discard everything below the top grade, you sell the spread as a product range. The same design ships as several SKUs at different prices, and sometimes a working block is disabled purely for market segmentation.

## 14. Advanced transistor structures

- **FinFET** — the channel is a raised fin with the gate wrapped around three sides. Much better gate control than a planar device, which cuts leakage at small sizes. Introduced around 22 nm.
- **Gate-all-around / nanosheet** — the gate fully surrounds stacked horizontal channels on all four sides. Tighter control still, and what makes 3 nm and below workable.
- **High-k dielectric** — a gate insulator of higher permittivity than SiO2, such as hafnium oxide. It stays physically thicker so electrons cannot tunnel through, while still coupling strongly to the channel.
- **Strained silicon** — deliberately stretching or compressing the lattice so carriers move faster, improving speed without shrinking anything.

Each of these is a response to a specific physical wall, not a general improvement. That pattern is worth noticing: progress at this scale comes from identifying exactly which effect broke and engineering around that one thing.

## 15. Common misconceptions

- "Chips are carved out of silicon." They are built up, layer by layer.
- "Smaller node numbers are comparable across foundries." They are marketing generation names.
- "A fab makes one chip at a time." Hundreds to thousands of dies per wafer, processed simultaneously.
- "Yield is a manufacturing detail." It is the central economic fact of the industry.
- "EUV is just a smaller wavelength." It also required a whole new optical approach, since no material transmits 13.5 nm light, so the entire system uses mirrors in vacuum.

## 16. Practice

1. List the four repeating moves in the layer loop and name one real step for each.
2. Explain why single-crystal silicon is required rather than polycrystalline.
3. Why must the wafer be extremely flat before lithography?
4. Explain the difference between positive and negative photoresist.
5. Compute the resolution for 193 nm light with NA 1.35 and k1 0.35.
6. Compute it for 13.5 nm light with NA 0.33 and the same k1.
7. Why did ion implantation replace thermal diffusion?
8. Explain why CMP is unavoidable with a dozen metal layers.
9. At D = 0.15 per cm2, find the yield for a 2 cm2 die and for a 0.5 cm2 die.
10. A wafer holds 200 large dies at 60% yield, or 800 small dies at 90%. Which gives more working dies, and what does that suggest?
11. Explain in one sentence why binning exists.
12. What did FinFET change relative to a planar transistor, and which problem did it solve?
13. Why is a 10 micron dust particle catastrophic on a chip with 5 nm features?

## 17. Answers

1. Deposit (CVD), pattern (photolithography), etch (plasma etch), dope (ion implantation).
2. Grain boundaries scatter carriers and trap charge, ruining device behaviour and making transistors inconsistent.
3. Lithography has almost no depth of focus, so an uneven surface cannot be imaged sharply across the wafer.
4. Positive resist washes away where exposed; negative resist hardens where exposed and washes away elsewhere.
5. 0.35 x 193 / 1.35 = 50 nm
6. 0.35 x 13.5 / 0.33 = 14.3 nm
7. Implantation controls depth and dose independently and precisely, whereas diffusion spreads laterally and is hard to control.
8. Each layer adds topography, and lithography cannot focus on an uneven surface, so the wafer must be re-flattened between layers.
9. 2 cm2: e^(-0.3) = 0.741, so 74.1%. 0.5 cm2: e^(-0.075) = 0.928, so 92.8%.
10. 120 versus 720 working dies. Smaller dies yield far better, which is the economic argument for chiplets.
11. Because process variation produces a spread of achievable speeds, and selling the spread as a product range beats discarding everything below the top grade.
12. It wrapped the gate around three sides of the channel, restoring the gate control that short-channel effects had eroded, which cut leakage.
13. The particle is roughly two thousand times larger than the feature, so it obliterates whatever it lands on.

## 18. Before moving on

[] I can describe the deposit, pattern, etch, dope loop and name a real step for each
[] I can explain photolithography end to end in my own words
[] I can use the resolution formula and explain the entire argument for EUV
[] I know why anisotropic etching is required at small dimensions
[] I can explain what ion implantation and annealing each do, and why both are needed
[] I can compute yield from defect density and die area
[] I can make the chiplet argument with numbers rather than assertion
[] I know why die size drives cost more than proportionally
[] I know the difference between FEOL and BEOL
[] I can explain binning as a consequence of process variation
[] I can say what FinFET, gate-all-around, and high-k each fixed
[] I have drilled the "Semiconductor Vocabulary II" deck at least once


---

## Semiconductors 3 — Chip Design Flow

## 0. Overview

!! FULL LESSON. Covers RTL and HDLs, verification, synthesis, physical design, timing closure with worked numbers, tape-out economics, ASIC versus FPGA, and the power and architecture constraints shaping modern chips. Pairs with the "Semiconductor Vocabulary III" deck. Budget about 3 hours. Do Units 1 and 2 first.

!! This is the unit closest to what you said you want to do. Read it once now for orientation, then again when the courses start supplying the mathematics.

## 1. The flow, end to end

@@@
Specification
  -> Architecture and microarchitecture
  -> RTL design (Verilog / SystemVerilog / VHDL)
  -> Simulation and verification
  -> Logic synthesis          -> gate-level netlist
  -> Floorplanning
  -> Place and route          -> physical layout
  -> Static timing analysis, DRC, LVS
  -> Signoff
  -> Tape-out                 -> masks made, wafers run
  -> Bring-up and test
  -> Volume production
@@@

Each stage lowers the level of abstraction. You describe behaviour at the top and hand a manufacturable geometry to the fab at the bottom. A large chip takes 18 to 36 months through this pipeline with hundreds of engineers.

## 2. RTL and HDLs

**RTL (register transfer level)** describes a design in terms of registers and the logic that moves data between them. It is high enough to be readable and low enough to be synthesizable, which is why it is the level chips are actually designed at.

**HDL (hardware description language)** is how you write it. Verilog and its successor SystemVerilog dominate US industry; VHDL is more common in Europe and defense work.

!! An HDL is NOT a programming language, and treating it like one is the single biggest mistake people bring from software. HDL describes hardware that ALL EXISTS SIMULTANEOUSLY. Lines are not executed in order. Writing two assignments does not mean one happens then the other; it means two pieces of circuitry both exist and both operate continuously.

The concrete consequence, in Verilog:

@@@
always @(posedge clk) begin
    b <= a;      // non-blocking: all right-hand sides evaluated first
    c <= b;      // c gets the OLD b, so this is a two-stage shift register
end

always @(posedge clk) begin
    b = a;       // blocking: executes in order
    c = b;       // c gets the NEW b, so this is a single register
end
@@@

Same three lines, two completely different circuits. Use non-blocking for sequential logic and blocking for combinational, and the reason is exactly this: real flip-flops all sample at the same instant.

**Behavioural vs structural** — behavioural says what the logic should do and lets tools infer gates. Structural spells out components and wiring. Most design is behavioural.

## 3. Simulation and verification

**Testbench** — HDL written to exercise the design under simulation. Never fabricated; it exists only to drive stimulus and check outputs.

**Simulation** — running the design in software with defined inputs.

**Verification** — proving the design does what the specification says. On large projects, verification engineers outnumber designers, often two or three to one.

**Coverage** — how much of the design your tests actually exercised. High coverage does not guarantee correctness, but low coverage guarantees you have not looked.

**Constrained random verification** — generating enormous numbers of legal random stimuli rather than hand-writing every case, then checking results automatically. It finds corner cases humans would not think to write.

**Formal verification** — mathematically proving a property holds for ALL possible inputs rather than testing cases. Exhaustive where it applies, but it does not scale to a whole large design.

**Emulation** — running the design on specialized hardware, often FPGA-based, far faster than software simulation. Fast enough to boot an operating system against the design before silicon exists.

!! The reason verification dominates is arithmetic, not perfectionism. A bug caught in simulation costs an engineer's afternoon. The same bug caught after tape-out costs a mask set and several months. Section 8 puts numbers on that.

## 4. Synthesis

**Logic synthesis** translates RTL into a gate-level netlist using cells from the target process. This is where an abstract description becomes real gates.

**Netlist** — the list of specific cells and their connections. Output of synthesis, input to physical design.

**Standard cell library** — a pre-designed, pre-characterized collection of small blocks supplied by the foundry: gates, flip-flops, buffers, each in several drive strengths. Synthesis picks from this menu; you do not design individual gates.

**PDK (process design kit)** — the models, rules, and libraries a foundry provides so designers can target that specific process. Without one you cannot design for a fab at all, which is why PDK access is itself a controlled commodity.

Synthesis is directed by CONSTRAINTS: target clock period, input and output delays, area and power targets. Give it a loose constraint and it produces a small slow design; give it a tight one and it uses larger, faster cells and more of them.

## 5. Physical design

**Floorplanning** — deciding where major blocks, memories, and I/O sit on the die before detailed placement. Bad floorplanning cannot be recovered later, because it determines how far signals must travel.

**Place and route** — placing every cell at a physical location, then routing metal connections between them. Timing, area, and power are actually decided here rather than estimated.

**Clock tree synthesis** — building the network that distributes the clock to every flip-flop with minimal **skew**, the difference in arrival time between endpoints. The clock tree often consumes a large share of total chip power, since it switches every single cycle by definition.

## 6. Timing

**Static timing analysis (STA)** — checking that every path meets its constraints under all conditions, without simulation. Exhaustive over paths and far faster than simulating cases.

**Setup check:**

@@@
T_clk  >=  t_clk-to-Q + t_logic + t_setup - t_skew
@@@

**Slack** — the margin between required and actual arrival time.

@@@
Slack = T_clk - (t_clk-to-Q + t_logic + t_setup)
@@@

Positive slack passes. Negative slack means that path is too slow and the chip will not run at the target frequency.

### Worked example 1

Target 2 GHz, so a 500 ps period. A path has t_clk-to-Q of 40 ps, logic delay of 420 ps, and setup of 30 ps.

@@@
Slack = 500 - (40 + 420 + 30) = 10 ps      passes, but barely
@@@

### Worked example 2

Another path on the same chip has 480 ps of logic.

@@@
Slack = 500 - (40 + 480 + 30) = -50 ps     FAILS
@@@

Options: use faster (larger, more power-hungry) cells on that path; restructure the logic; or insert a pipeline register and split the path in two. The third gives the most timing relief and costs one cycle of latency.

**Timing closure** — the iterative grind of fixing every negative-slack path. Frequently the longest phase of a project, because a fix on one path often breaks another by adding area or congestion nearby.

**Hold violations** are the other failure mode, and they are worse: a hold violation cannot be fixed by slowing the clock, because it means data arrived too EARLY. The fix is inserting delay buffers.

This connects straight back to Digital Logic section 16: the slowest path sets the clock, and everything else is optimization around it.

## 7. Physical verification

**DRC (design rule check)** — verifying the layout obeys the foundry's geometric manufacturing rules: minimum spacing, minimum width, density requirements. Violations mean the fab will not build it. Advanced nodes have thousands of rules.

**LVS (layout versus schematic)** — verifying the physical layout matches the intended netlist. Catches wiring mistakes introduced during physical design.

**Signoff** — the final gate where timing, power, DRC, and LVS all pass and the design is declared ready.

## 8. Tape-out and the economics

**Tape-out** — sending the finished design to the foundry for mask making. The name is a holdover from when layouts shipped on magnetic tape. Every schedule is organised around this date.

**Bring-up** — powering on first silicon and confirming it works. Where anything verification missed finally surfaces.

**Respin** — fixing bugs found in silicon and manufacturing a new revision.

### Worked example 3, why verification wins

Rough figures for an advanced-node design:

@@@
Mask set:                 5 to 20 million dollars
Respin schedule cost:     3 to 6 months
Engineering per month:    hundreds of engineers
An extra verification engineer for a year: a few hundred thousand
@@@

Spending an extra two million on verification to avoid a fifty percent chance of a respin is obviously correct arithmetic. That is the entire justification for verification headcount, and it explains why the industry looks over-cautious from outside.

Note the asymmetry with software. Software ships a patch. Silicon cannot be patched; a hardware bug is either worked around in firmware or it is permanent. Spectre and Meltdown are the famous cases.

## 9. ASIC, FPGA, SoC

**ASIC** — application-specific integrated circuit, designed for one purpose. Fast, efficient, and fixed forever once fabricated.

**FPGA** — field-programmable gate array, configurable logic blocks you reprogram after manufacture. Roughly 3 to 10 times slower and 10 times less power efficient than an equivalent ASIC, but changeable in minutes.

**SoC** — CPU, memory controllers, accelerators, and I/O integrated onto one die. Your phone processor is an SoC.

### Worked example 4, the decision

You need a custom signal processor.

@@@
Scenario A: 500 units, requirements still changing
  FPGA. Non-recurring cost is near zero, and the design can change.
  Per-unit cost of maybe 200 dollars is irrelevant at that volume.

Scenario B: 5 million units, requirements frozen, power critical
  ASIC. Non-recurring cost of maybe 30 million amortizes to 6 dollars per unit,
  the per-unit silicon cost is a few dollars, and power is far lower.
@@@

The crossover depends on volume, on how settled the requirements are, and on whether power or performance is a hard constraint. Many products prototype on FPGA and then convert to ASIC once volume justifies it.

## 10. How the industry is arranged

**IP core** — a pre-designed reusable block licensed from someone else, such as an ARM CPU core, a USB controller, or a memory interface. Almost no chip is designed entirely from scratch; a modern SoC may contain fifty licensed blocks.

**Hard vs soft IP** — soft IP arrives as synthesizable RTL you can retarget to any process. Hard IP arrives as fixed layout for one process, giving better performance and zero flexibility.

**EDA (electronic design automation)** — the software used to design chips. Cadence, Synopsys, and Siemens EDA dominate, and licences run into millions per year for a large team.

**Fabless** — designs chips, pays a foundry to build them. Nvidia, AMD, Qualcomm, Apple.

**Foundry** — manufactures chips designed by others. TSMC, Samsung, GlobalFoundries.

**IDM** — designs and fabricates its own. Intel and Samsung are the main remaining examples.

That structure exists because a leading-edge fab now costs 20 billion dollars or more. Only a handful of companies can justify one, so design and manufacturing separated.

## 11. Power, performance, area

**PPA** is the three-way tradeoff every decision is measured against. Improving one usually costs another.

@@@
P_dynamic = alpha x C x V^2 x f
P_static  = I_leakage x V
@@@

### Worked example 5

A design uses 40 W dynamic and 8 W static at 1.0 V and 3 GHz. Drop to 0.85 V and 2.4 GHz.

@@@
Dynamic scales with V^2 and f:
  40 x (0.85/1.0)^2 x (2.4/3.0) = 40 x 0.7225 x 0.8 = 23.1 W
Static scales with V, roughly:
  8 x 0.85 = 6.8 W
New total: 29.9 W, down from 48 W
@@@

A 38% power reduction for a 20% frequency reduction. That non-linear trade is why **dynamic voltage and frequency scaling** exists in every modern processor, and why a phone throttles rather than running flat out.

**Clock gating** — shutting the clock off to idle blocks so they stop switching. Since dynamic power scales with activity, gating an idle block takes its dynamic power to nearly zero. One of the most effective savings available, and a direct consequence of the CMOS property from Unit 1.

**Power gating** — cutting the supply entirely to a block, which also removes leakage, at the cost of a slow wake-up.

## 12. Dark silicon and specialization

As transistors shrank, their power did not fall proportionally. The result is that a modern chip cannot power all of itself at once without exceeding its thermal budget. The unpowered fraction is called **dark silicon**.

The response is specialization. If you cannot power everything, make each block extremely good at one task and power only what is needed right now.

**Accelerator** — a block doing one class of work far more efficiently than a general-purpose CPU. A GPU for parallel arithmetic, a video codec block, a neural processing unit for matrix multiply. A dedicated block can be ten to a hundred times more energy-efficient at its task, because it spends no energy on instruction fetch, decode, or speculation.

That is why your phone contains dozens of specialized blocks rather than one very fast CPU, and it is the central architectural fact of the current era.

## 13. Chiplets and packaging

**Chiplet** — a smaller die combined with others in one package rather than one large monolithic die. Unit 2 gave the yield arithmetic. Two further advantages: different chiplets can use different process nodes, so analog and I/O stay on a cheaper mature node while logic uses the expensive leading edge; and a chiplet can be reused across several products.

**Advanced packaging** — 2.5D interposers and 3D stacking to connect multiple dies. Increasingly where performance gains come from as transistor scaling slows.

The cost is that a signal crossing between dies is slower and burns more energy than one staying on-die, so partitioning must follow the natural low-bandwidth boundaries of the design.

## 14. The memory wall

Processor speed grew far faster than memory speed for decades. The gap is the **memory wall**.

@@@
Rough energy cost per 32-bit operation at an advanced node:
  Arithmetic operation        about 1 unit
  Read from on-chip SRAM      about 10 units
  Read from external DRAM     about 1000 units
@@@

Moving data costs vastly more than computing with it. That single fact explains cache hierarchies, and it is arguably the central problem in AI chip design, where the arithmetic is simple and enormous but the weights must come from somewhere.

**Arithmetic intensity** is the ratio of operations performed to bytes moved. A workload with low arithmetic intensity is memory-bound: adding more arithmetic units does nothing because they sit waiting. High-bandwidth memory, larger on-chip buffers, and dataflow architectures that reuse each loaded value many times are all attacks on this problem.

!! If you take one thing from this unit toward AI chip design, take this. The hard problem is usually not the multiply. It is feeding the multiplier.

## 15. How this maps onto your degree

- **EECE2322 / 2323** — digital logic and HDL, so you can write RTL.
- **EECE3324** — computer architecture: what to build out of that logic.
- **EECE4604 / 3392** — device physics and electronic materials, underneath Unit 1.
- **EECE4534** — microprocessor-based design, where architecture meets real hardware.
- **EECE2412 / 2413** — electronics, the analog layer beneath all of it.
- The capstone sequence is where a full design flow becomes plausible at student scale.

Nothing here requires waiting. Learning Verilog, reading open-source RTL, and building on a cheap FPGA board are all available now, and doing any of them before the courses arrive means you spend those courses going deeper rather than catching up.

## 16. Common misconceptions

- "HDL is programming with different syntax." It describes parallel hardware.
- "Synthesis optimizes everything automatically." It optimizes within the constraints you give it. Bad constraints give bad results.
- "A faster clock always means better performance." Not if it forces deeper pipelines with more stalls, or exceeds the power budget.
- "FPGAs are just slow ASICs." They are a different tradeoff, and for low volume they are the correct choice.
- "Chips are designed then manufactured." Design is constrained by the process throughout; you cannot design without a PDK.

## 17. Practice

1. List the stages from specification to bring-up, in order, from memory.
2. Explain in two sentences why an HDL is not a programming language.
3. Explain the difference between blocking and non-blocking assignment and which to use for sequential logic.
4. What does synthesis take as input and produce as output?
5. A path has t_clk-to-Q of 50 ps, logic 380 ps, setup 25 ps, at a 1.6 GHz target. Find the slack.
6. That path fails. Give three ways to fix it, with the tradeoff of each.
7. Explain why a hold violation cannot be fixed by slowing the clock.
8. What is the difference between DRC and LVS?
9. A startup needs 800 units of a design that changes every few months. ASIC or FPGA, and why?
10. A design uses 60 W dynamic at 1.1 V and 2.5 GHz. Find dynamic power at 0.9 V and 2.0 GHz.
11. Explain why dark silicon pushes designs toward specialized accelerators.
12. Explain the yield argument for chiplets in two sentences.
13. Why is the memory wall particularly serious for AI accelerators?
14. Explain in one sentence why verification headcount exceeds design headcount.

## 18. Answers

1. See section 1.
2. It describes hardware that all exists and operates simultaneously, so statements are not executed in sequence. Two assignments describe two circuits that both run continuously, not two steps.
3. Blocking executes in order within a block; non-blocking evaluates all right-hand sides first, then assigns. Use non-blocking for sequential logic, because real flip-flops all sample at the same instant.
4. Input is RTL plus constraints and a standard cell library; output is a gate-level netlist.
5. T = 625 ps. Slack = 625 - (50 + 380 + 25) = 170 ps, so it passes comfortably.
6. Faster cells (more area and power), logic restructuring (engineering effort, may not be possible), or pipelining (one extra cycle of latency, and every path through that block must be re-verified).
7. A hold violation means data arrived too early relative to the clock edge. Lengthening the period does not delay the data, so the only fix is adding delay to the data path.
8. DRC checks the layout against the foundry's geometric manufacturing rules. LVS checks that the layout matches the intended netlist.
9. FPGA. Non-recurring cost is near zero, the design can still change, and at 800 units the higher per-unit cost is irrelevant.
10. 60 x (0.9/1.1)^2 x (2.0/2.5) = 60 x 0.669 x 0.8 = 32.1 W
11. Because you cannot power the whole chip at once, so the efficient move is many specialized blocks, each far more efficient at its own task, with only the needed ones powered.
12. Yield falls exponentially with die area, so four small dies yield far better than one die of the same total area. More working product comes off the same wafer, which outweighs the packaging cost.
13. Because moving data costs roughly a thousand times more energy than the arithmetic, and AI workloads move enormous numbers of weights for relatively simple operations, so the multipliers sit waiting on memory.
14. Because a bug caught in simulation costs an afternoon and the same bug caught after tape-out costs a mask set and several months.

## 19. Before moving on

[] I can recite the design flow from specification to bring-up
[] I can explain why HDL describes parallel hardware rather than sequential steps
[] I know the difference between blocking and non-blocking assignment and why it matters
[] I know what synthesis, place and route, and STA each do
[] I can compute slack and say what negative slack means
[] I can name three ways to fix a failing timing path and the cost of each
[] I know why hold violations cannot be fixed by slowing the clock
[] I can argue ASIC versus FPGA for a stated scenario
[] I can compute the effect of voltage and frequency scaling on dynamic power
[] I can explain dark silicon and why it drives specialization
[] I can state the energy cost ratio of arithmetic to DRAM access
[] I can explain arithmetic intensity and why it matters for AI hardware
[] I have drilled the "Semiconductor Vocabulary III" deck at least once


---

# PART 2 — FLASHCARDS


---

## Deck: Python 1 — Variables, Types & Operators

Core types, arithmetic operators, conversions, and PEP 8 naming style.

*26 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Operator for exponentiation | ** |  | Arithmetic |
| 2 | Operator for floor division | // |  | Arithmetic |
| 3 | Operator for the remainder after division | % |  | Arithmetic |
| 4 | Write the expression that converts the string "7" into an integer | int("7") |  | Getting input in |
| 5 | Write the expression that converts the number 7 into a string | str(7) |  | Getting input in |
| 6 | Write the expression that reports the data type of x | type(x) |  | The core types |
| 7 | What does 7 // 2 evaluate to? | 3 |  | Arithmetic |
| 8 | What does 7 % 2 evaluate to? | 1 |  | Arithmetic |
| 9 | What does 7 / 2 evaluate to? | 3.5 |  | Arithmetic |
| 10 | What type does input() always return? (one word) | str | string | Getting input in |
| 11 | Python keyword for boolean true (exact capitalization) | True |  | The core types |
| 12 | Python keyword for boolean false (exact capitalization) | False |  | The core types |
| 13 | Python keyword representing no value at all (exact capitalization) | None |  | The core types |
| 14 | PEP 8: casing convention for variable names (one word) | snake_case |  | Naming |
| 15 | PEP 8: casing convention for constants (one word) | UPPER_CASE | UPPER_SNAKE_CASE, SCREAMING_SNAKE_CASE | Naming |
| 16 | Character that begins a single-line comment | # |  | Printing it back out |
| 17 | Write the expression that converts "3.5" into a float | float("3.5") |  | Getting input in |
| 18 | Operator that tests whether two values are equal | == |  | Assignment and comparison |
| 19 | Operator that tests whether two values are NOT equal | != |  | Assignment and comparison |
| 20 | Write the shorthand statement that adds 5 to x in place | x += 5 |  | Assignment and comparison |
| 21 | What does int(7.9) evaluate to? | 7 |  | Getting input in |
| 22 | What does 2 ** 3 evaluate to? | 8 |  | Arithmetic |
| 23 | Write the expression that rounds x to 2 decimal places | round(x, 2) |  | Arithmetic |
| 24 | Write the expression that gives the absolute value of x | abs(x) |  | The core types |
| 25 | Write the expression that gives the larger of a and b | max(a, b) |  | Arithmetic |
| 26 | Symbol used to assign a value to a variable | = |  | Assignment and comparison |


---

## Deck: Python 2 — Strings & f-strings

Indexing, slicing, string methods, and f-string formatting.

*23 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Write the expression that gives the number of characters in string s | len(s) |  | Strings as sequences |
| 2 | Write the f-string that produces: Hello, <value of name> | f"Hello, {name}" |  | Formatting |
| 3 | Write the expression for the first character of s | s[0] |  | Strings as sequences |
| 4 | Write the expression for the last character of s | s[-1] |  | Strings as sequences |
| 5 | Write the slice that gives the first three characters of s | s[0:3] | s[:3] | Strings as sequences |
| 6 | Write the call that returns s in all uppercase | s.upper() |  | The methods |
| 7 | Write the call that returns s in all lowercase | s.lower() |  | The methods |
| 8 | Write the call that removes whitespace from both ends of s | s.strip() |  | The methods |
| 9 | Write the call that splits s on commas | s.split(",") |  | The methods |
| 10 | Write the expression that joins list words into one string separated by single spaces | " ".join(words) |  | The methods |
| 11 | Operator that concatenates two strings | + |  | Immutability |
| 12 | Write the expression that repeats string s three times | s * 3 |  | Immutability |
| 13 | Write the call that replaces every "a" in s with "b" | s.replace("a", "b") |  | The methods |
| 14 | Write the boolean expression testing whether "cat" appears in s | "cat" in s |  | The methods |
| 15 | Write the f-string that formats x to exactly 2 decimal places | f"{x:.2f}" |  | Formatting |
| 16 | Escape sequence for a newline | \n |  | Escapes and raw strings |
| 17 | Escape sequence for a tab | \t |  | Escapes and raw strings |
| 18 | Write the call that counts how many times "a" appears in s | s.count("a") |  | The methods |
| 19 | Write the expression that turns string s into a list of its characters | list(s) |  | Strings as sequences |
| 20 | Write the call that returns the index of the first "x" in s | s.find("x") |  | The methods |
| 21 | Write the call that tests whether s starts with "ab" | s.startswith("ab") |  | The methods |
| 22 | Write the slice that reverses string s | s[::-1] |  | Strings as sequences |
| 23 | Prefix letter that marks a string as an f-string | f |  | Formatting |


---

## Deck: Python 3 — Conditionals & Loops

if/elif/else, for and while headers, range(), break and continue.

*23 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Keyword that exits a loop immediately | break |  | While loops and control flow |
| 2 | Keyword that skips to the next iteration of a loop | continue |  | While loops and control flow |
| 3 | Python keyword meaning "else if" | elif |  | Indentation and branching |
| 4 | Character that ends every if / for / while header line | : | colon | Indentation and branching |
| 5 | Logical AND operator in Python (one word) | and |  | Conditions and truthiness |
| 6 | Logical OR operator in Python (one word) | or |  | Conditions and truthiness |
| 7 | Logical NOT operator in Python (one word) | not |  | Conditions and truthiness |
| 8 | Write the complete for-loop header that runs i from 0 through 9 | for i in range(10): |  | The for loop |
| 9 | Write the range() call that produces 2, 5, 8 | range(2, 10, 3) |  | The for loop |
| 10 | Write the complete for-loop header that iterates over list nums using variable num | for num in nums: |  | The for loop |
| 11 | Write the complete for-loop header that gives both index i and value num from nums | for i, num in enumerate(nums): |  | Looping tools |
| 12 | Write the complete while-loop header that runs while count is less than 5 | while count < 5: |  | While loops and control flow |
| 13 | Keyword that acts as a do-nothing placeholder body | pass |  | Indentation and branching |
| 14 | How many numbers does range(1, 11) produce? | 10 |  | The for loop |
| 15 | Write the statement that increases count by 1 | count += 1 |  | While loops and control flow |
| 16 | Write the single condition that tests whether x is between 1 and 10 inclusive | 1 <= x <= 10 |  | Conditions and truthiness |
| 17 | Error name raised when an indented block is missing or misaligned | IndentationError |  | Indentation and branching |
| 18 | Write the range() call that counts down from 10 to 1 | range(10, 0, -1) |  | The for loop |
| 19 | Which loop type when the number of iterations is known ahead of time? (one word) | for |  | The for loop |
| 20 | Which loop type when you repeat until a condition changes? (one word) | while |  | While loops and control flow |
| 21 | Write the boolean expression that is True when x is even | x % 2 == 0 |  | Conditions and truthiness |
| 22 | Write the complete header for a branch that runs when no earlier condition matched | else: |  | Indentation and branching |
| 23 | Error name raised by adding a string to an integer | TypeError |  |


---

## Deck: Python 4 — Functions & Scope

def headers, return values, parameters vs arguments, local vs global scope.

*23 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Keyword that begins a function definition | def |  | Defining and calling |
| 2 | Write the complete header for a function named add that takes a and b | def add(a, b): |  | Defining and calling |
| 3 | Keyword that sends a value back out of a function | return |  | return versus print |
| 4 | What does a function return if it has no return statement? | None |  | return versus print |
| 5 | Write the complete header for greet with parameter name defaulting to "World" | def greet(name="World"): |  | Arguments |
| 6 | Term for a variable created inside a function and invisible outside it | local variable | local | Scope |
| 7 | Term for a variable created outside every function | global variable | global | Scope |
| 8 | Keyword that lets a function reassign a variable defined outside it | global |  | Scope |
| 9 | Write the call to add with the arguments 3 and 5 | add(3, 5) |  | Defining and calling |
| 10 | Term for the names listed in the def header | parameters |  | Arguments |
| 11 | Term for the actual values handed over when the function is called | arguments |  | Arguments |
| 12 | Write the call to greet passing name by keyword as "Rehan" | greet(name="Rehan") |  | Arguments |
| 13 | Syntax in a def header that accepts any number of positional arguments | *args |  | Arguments |
| 14 | Syntax in a def header that accepts any number of keyword arguments | **kwargs |  | Arguments |
| 15 | Name for the string literal placed directly under a def header to document it | docstring |  | Documenting and small forms |
| 16 | Write the statement that returns both x and y from a function | return x, y |  | Arguments |
| 17 | What single type comes back when a function returns two values? | tuple |  | Arguments |
| 18 | Write the guard line that runs main() only when the file is executed directly | if __name__ == "__main__": |  | Structuring a script |
| 19 | Keyword that creates a small anonymous inline function | lambda |  | Documenting and small forms |
| 20 | Write a lambda that squares x | lambda x: x ** 2 |  | Documenting and small forms |
| 21 | Error name raised by calling a function with the wrong number of arguments | TypeError |  | Putting it together |
| 22 | Good style: what should a function name describe? | The action it performs, written as a verb phrase: calculate_average, not avg or data. |  | Structuring a script |
| 23 | Why should one function do only one thing? | It can be tested, reused, and debugged on its own. A function doing three jobs has to be rewritten whenever any one of them changes. |  | Structuring a script |


---

## Deck: Python 5 — Lists, Tuples, Dicts & Sets

The four core collections, their methods, and when each one is the right choice.

*26 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Brackets that create a list | [] |  | Lists |
| 2 | Brackets that create a dictionary | {} |  | Nesting and sets |
| 3 | Write the expression for the third item of list nums | nums[2] |  | Lists |
| 4 | Write the call that adds 5 onto the end of list nums | nums.append(5) |  | Lists |
| 5 | Write the call that removes and returns the last item of nums | nums.pop() |  | Lists |
| 6 | Write the call that inserts 5 at the front of nums | nums.insert(0, 5) |  | Lists |
| 7 | Write the call that deletes the first occurrence of 5 from nums | nums.remove(5) |  | Lists |
| 8 | Write the expression for how many items are in nums | len(nums) |  | Lists |
| 9 | Write the call that sorts nums in place | nums.sort() |  | Lists |
| 10 | Write the expression that returns a sorted copy of nums, leaving nums alone | sorted(nums) |  | Lists |
| 11 | Write the expression that adds up every item in nums | sum(nums) |  | Lists |
| 12 | Write the slice giving items at index 1, 2, and 3 of nums | nums[1:4] |  | Lists |
| 13 | Write the list comprehension producing the square of every x in nums | [x ** 2 for x in nums] |  | Comprehensions |
| 14 | Which of list and tuple cannot be changed after creation? | tuple |  | Tuples and dicts |
| 15 | Write the expression for the value stored under key "a" in dictionary d | d["a"] |  | Tuples and dicts |
| 16 | Write the statement that sets key "a" to 1 in dictionary d | d["a"] = 1 |  | Tuples and dicts |
| 17 | Write the complete for-loop header giving both key and value from dictionary d | for key, value in d.items(): |  | Tuples and dicts |
| 18 | Write the call that gets "a" from d but returns 0 if the key is missing | d.get("a", 0) |  | Tuples and dicts |
| 19 | Write the boolean expression testing whether key "a" exists in dictionary d | "a" in d |  | Tuples and dicts |
| 20 | Which collection type holds only unique items with no order? | set |  | Choosing well |
| 21 | Write the expression that strips duplicates out of list nums | set(nums) |  | Nesting and sets |
| 22 | Error name raised by indexing past the end of a list | IndexError |  | Choosing well |
| 23 | Error name raised by looking up a key that is not in a dictionary | KeyError |  | Tuples and dicts |
| 24 | Write the expression that makes an independent copy of list nums | nums.copy() | nums[:], list(nums) | References and copies |
| 25 | Why does nums2 = nums NOT make a copy? | Both names point at the same list object. Changing one changes the other, because you copied the reference, not the data. |  | References and copies |
| 26 | When is a dictionary the right choice over a list? | When you look things up by a meaningful key rather than by position. Key lookup stays fast no matter how big the dictionary gets. |  | Choosing well |


---

## Deck: Python 6 — Files & Exceptions

Reading and writing files with open(), and handling errors with try/except.

*23 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Write the complete with-statement header that opens "data.txt" for reading as f | with open("data.txt", "r") as f: |  | Opening files |
| 2 | Mode string that opens a file for reading | "r" |  | Opening files |
| 3 | Mode string that opens a file for writing, erasing whatever was there | "w" |  | Opening files |
| 4 | Mode string that opens a file for appending to the end | "a" |  | Opening files |
| 5 | Why use with open(...) instead of calling open() and close() yourself? | It closes the file automatically when the block ends, even if an exception is raised partway through. Manual close() gets skipped when something goes wrong. |  | Opening files |
| 6 | Write the call that reads the entire contents of open file f into one string | f.read() |  | Reading |
| 7 | Write the call that reads every line of f into a list | f.readlines() |  | Reading |
| 8 | Write the complete for-loop header that iterates over the lines of open file f | for line in f: |  | Reading |
| 9 | Write the call that writes "hello" into open file f | f.write("hello") |  | Reading |
| 10 | Does f.write() add a newline for you? | No. You have to include \n yourself, unlike print(). |  | Reading |
| 11 | Write the call that strips the trailing newline off the string line | line.strip() |  | Reading |
| 12 | Keyword that begins a block where an error might occur | try |  | try and except |
| 13 | Keyword that begins the block handling an error | except |  | try and except |
| 14 | Keyword for the block that runs only when no exception was raised | else |  | try and except |
| 15 | Keyword for the block that runs whether or not an exception was raised | finally |  | try and except |
| 16 | Write the complete except header that catches a ValueError and names it e | except ValueError as e: |  | try and except |
| 17 | Error name raised by opening a file that does not exist | FileNotFoundError |  | Opening files |
| 18 | Error name raised by int("abc") | ValueError |  | Using exceptions well |
| 19 | Error name raised by dividing by zero | ZeroDivisionError |  | try and except |
| 20 | Keyword that deliberately triggers an exception | raise |  | Using exceptions well |
| 21 | Write the statement that raises a ValueError carrying the message "bad input" | raise ValueError("bad input") |  | Using exceptions well |
| 22 | Why is a bare except: considered bad practice? | It swallows every error, including typos in your own code and Ctrl+C. You end up hiding bugs instead of handling one specific failure. |  | try and except |
| 23 | Standard library module for reading and writing CSV files | csv |  | Paths and parsing |


---

## Deck: Python 7 — Classes & Objects

Defining classes, __init__, self, attributes vs methods, and basic inheritance.

*22 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Keyword that begins a class definition | class |  | Classes and instances |
| 2 | Write the complete header for a class named Sensor | class Sensor: |  | Classes and instances |
| 3 | PEP 8: casing convention for class names (one word) | PascalCase | CapWords, UpperCamelCase | Classes and instances |
| 4 | Name of the method that runs automatically when an object is created | __init__ | __init__(), constructor | Classes and instances |
| 5 | Write the complete header for __init__ taking a pin parameter | def __init__(self, pin): |  | Classes and instances |
| 6 | What does self refer to inside a method? | The particular object the method was called on. It is how one object tells its own data apart from every other object of the same class. |  | Classes and instances |
| 7 | Write the line inside __init__ that stores pin as an attribute | self.pin = pin |  | Classes and instances |
| 8 | Write the statement that creates a Sensor object with pin 4, named s | s = Sensor(4) |  | Classes and instances |
| 9 | Write the expression that reads the pin attribute of object s | s.pin |  | Boundaries |
| 10 | Term for a variable that belongs to an object | attribute |  | Attributes |
| 11 | Term for a function that belongs to a class | method |  | Attributes |
| 12 | Do you pass self explicitly when calling a method? | No. Python passes it for you, so s.read() calls read(self) with s as self. You only write self in the def header. |  | Classes and instances |
| 13 | Write the complete header for a method read that takes no extra arguments | def read(self): |  | Classes and instances |
| 14 | Write the class header for Thermistor inheriting from Sensor | class Thermistor(Sensor): |  | Inheritance and composition |
| 15 | Term for a class that inherits from another class | subclass | child class, derived class | Inheritance and composition |
| 16 | Term for the class being inherited from | superclass | parent class, base class | Inheritance and composition |
| 17 | Write the call inside a subclass __init__ that runs the parent __init__ with pin | super().__init__(pin) |  | Inheritance and composition |
| 18 | Term for a subclass redefining a method it inherited | overriding | override, method overriding | Inheritance and composition |
| 19 | Method name that controls what print(obj) displays | __str__ | __str__() | Dunder methods |
| 20 | Method name that controls what len(obj) returns | __len__ | __len__() | Dunder methods |
| 21 | Error name raised by accessing an attribute an object does not have | AttributeError |  | Putting it together |
| 22 | When is a class worth writing instead of a plain function? | When data and the operations on it belong together and you need many independent copies. One Sensor class beats parallel lists of pins, readings, and calibration values. |  | Boundaries |


---

## Deck: Python 8 — NumPy & Matplotlib

Arrays, vectorized math, and basic plotting. The tools engineering coursework actually runs on.

*26 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Write the conventional import line for NumPy | import numpy as np |  | Why arrays |
| 2 | Write the conventional import line for pyplot | import matplotlib.pyplot as plt |  | Why arrays |
| 3 | Write the expression that turns list nums into a NumPy array | np.array(nums) |  | Why arrays |
| 4 | Write the call that creates an array of 100 evenly spaced values from 0 to 10 | np.linspace(0, 10, 100) |  | Why arrays |
| 5 | Write the call that creates an array from 0 up to but not including 10, stepping by 2 | np.arange(0, 10, 2) |  | Why arrays |
| 6 | Write the call that creates a length-5 array of zeros | np.zeros(5) |  | Why arrays |
| 7 | Write the expression for the shape of array a | a.shape |  | Array anatomy |
| 8 | Write the expression for the number of elements in array a | a.size |  | Array anatomy |
| 9 | What is the main practical difference between a NumPy array and a Python list? | Arrays hold one fixed type and support elementwise math directly. a * 2 doubles every value; on a list it duplicates the list instead. |  | Why arrays |
| 10 | Write the expression that doubles every element of array a | a * 2 |  | Why arrays |
| 11 | Term for applying an operation to a whole array at once instead of looping | vectorization |  | Vectorised maths |
| 12 | Write the expression for the mean of array a | np.mean(a) | a.mean() | Vectorised maths |
| 13 | Write the expression for the standard deviation of array a | np.std(a) | a.std() | Vectorised maths |
| 14 | Write the expression for the largest value in array a | np.max(a) | a.max() | Vectorised maths |
| 15 | Write the expression that gives the index of the largest value in array a | np.argmax(a) | a.argmax() | Vectorised maths |
| 16 | Write the expression selecting every element of a greater than 5 | a[a > 5] |  | Masking and loading |
| 17 | Term for indexing an array with a boolean condition | boolean masking | boolean indexing, masking | Masking and loading |
| 18 | Write the expression for the sine of every element of array x | np.sin(x) |  | Vectorised maths |
| 19 | Write the call that plots y against x | plt.plot(x, y) |  | Plotting |
| 20 | Write the call that actually displays the figure | plt.show() |  | Plotting |
| 21 | Write the call that labels the x-axis "Time (s)" | plt.xlabel("Time (s)") |  | Plotting |
| 22 | Write the call that titles the plot "Response" | plt.title("Response") |  | Plotting |
| 23 | Write the call that draws a scatter plot of y against x | plt.scatter(x, y) |  | Plotting |
| 24 | Write the call that saves the current figure as "plot.png" | plt.savefig("plot.png") |  | Plotting |
| 25 | Write the call that adds a legend to the plot | plt.legend() |  | Plotting |
| 26 | What must you do for plt.legend() to show anything? | Give each plotted series a label, as in plt.plot(x, y, label="run 1"). Without labels the legend has nothing to list. |  | Plotting |


---

## Deck: Python 9 — Errors & Debugging

Reading tracebacks and recognizing what each error actually means. Speed here saves real debugging time.

*21 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Where in a traceback is the line that actually failed? | At the bottom. Python prints the call chain from outermost to innermost, so the last entry is where it broke and the ones above show how you got there. |  | Reading a traceback |
| 2 | SyntaxError | Python could not parse the code at all, so nothing ran. Usually a missing colon, unbalanced bracket, or a stray keyword. Check the line above the one reported, since the parser often notices one line late. |  | The exceptions themselves |
| 3 | IndentationError | A block is missing its indented body, or indentation is inconsistent. Mixing tabs and spaces is the classic cause. |  | The exceptions themselves |
| 4 | NameError | You used a name that does not exist yet. Almost always a typo, a variable used before assignment, or a missing import. |  | The exceptions themselves |
| 5 | TypeError | You applied an operation to the wrong type, like "5" + 5 or calling something that is not a function. Very often a forgotten int() around input(). |  | The exceptions themselves |
| 6 | ValueError | The type is right but the value is not usable, like int("abc") or math.sqrt(-1). |  | The exceptions themselves |
| 7 | IndexError | You asked for a list position that does not exist. Usually an off-by-one from using len(nums) instead of len(nums) - 1 as the last index. |  | The exceptions themselves |
| 8 | KeyError | You looked up a dictionary key that is not there. Use d.get(key, default) when a missing key is acceptable. |  | The exceptions themselves |
| 9 | ZeroDivisionError | You divided by zero. Guard the denominator instead of catching this after the fact. |  | The exceptions themselves |
| 10 | AttributeError | You asked for an attribute or method the object does not have. Often means the variable holds a different type than you assumed, frequently None. |  | The exceptions themselves |
| 11 | ModuleNotFoundError | The import failed because the package is not installed or the name is misspelled. |  | The exceptions themselves |
| 12 | UnboundLocalError | You read a local variable before assigning it, usually because assigning to a name inside a function makes it local for the whole function. |  | The exceptions themselves |
| 13 | What does "NoneType" in an error message usually mean? | A function returned None and you used the result anyway. Common when a method modifies in place and returns nothing, like nums.sort(). |  | The exceptions themselves |
| 14 | Difference between a syntax error and a runtime error | A syntax error stops the file from running at all. A runtime error happens partway through, so some output already appeared before it failed. |  | Reading a traceback |
| 15 | What is a logic error? | Code that runs cleanly and produces the wrong answer. No traceback, no message. The hardest kind to find, which is why you test against known values. |  | Reading a traceback |
| 16 | First debugging step when output is wrong but nothing crashes | Print the intermediate values. Confirm what the variables actually hold at each step rather than what you assume they hold. |  | A method |
| 17 | What does an off-by-one error look like? | A loop runs one time too many or too few, or the last item is skipped. Check range() bounds and whether an index should be len(x) or len(x) - 1. |  | Debugging without tools |
| 18 | Why is == vs = a common bug source? | = assigns, == compares. Writing if x = 5 is a SyntaxError in Python, which is a small mercy, but confusing them in your reasoning still produces wrong logic. |  | The exceptions themselves |
| 19 | Why does an infinite while loop usually happen? | The variable in the condition is never updated inside the loop body, so the condition stays true forever. |  | Debugging without tools |
| 20 | Rubber duck debugging | Explaining your code line by line out loud to something that cannot help you. Forcing yourself to state what each line does exposes the assumption that is wrong. |  | Debugging without tools |
| 21 | What should you do before adding new code to something broken? | Get the current piece working and verified first. Debugging two unknowns at once multiplies the search space instead of adding to it. |  | A method |


---

## Deck: Electricity Fundamentals

Voltage, current, resistance, power, passive components, and circuit laws.

*34 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Voltage | Electrical potential difference between two points: the "push" that drives charge. Measured in volts (V). |  | What the four quantities mean |
| 2 | Current | Rate of flow of electric charge past a point. Measured in amperes (A). One amp is one coulomb per second. |  | What the four quantities mean |
| 3 | Resistance | Opposition to current flow. Measured in ohms (Ω). Converts electrical energy into heat. |  | What the four quantities mean |
| 4 | Ohm's Law | V = I × R. Voltage equals current times resistance. Rearranged: I = V/R and R = V/I. |  | Ohm's law and power |
| 5 | Electrical power formula | P = V × I. Also P = I²R and P = V²/R by substituting Ohm's Law. Measured in watts (W). |  | Ohm's law and power |
| 6 | Ampere (amp) | SI unit of current. One coulomb of charge per second. |  | What the four quantities mean |
| 7 | Volt | SI unit of potential difference. One joule of energy per coulomb of charge. |  | What the four quantities mean |
| 8 | Ohm (Ω) | SI unit of resistance. One volt across it produces one amp through it. |  | What the four quantities mean |
| 9 | Watt | SI unit of power: one joule per second. Rate at which energy is used or delivered. |  | Ohm's law and power |
| 10 | Coulomb | SI unit of electric charge. Roughly 6.24 × 10¹⁸ electrons. |  | What the four quantities mean |
| 11 | Series circuit — resistance rule | Components share one current path. Total resistance adds: R_total = R1 + R2 + R3. Voltage divides across them. |  | Series and parallel |
| 12 | Parallel circuit — resistance rule | Components share the same two nodes. 1/R_total = 1/R1 + 1/R2 + ... Total resistance is always less than the smallest branch. Voltage is the same across all branches. |  | Series and parallel |
| 13 | Kirchhoff's Current Law (KCL) | Current into a node equals current out of it. Charge does not pile up at a junction. |  | Kirchhoff and dividers |
| 14 | Kirchhoff's Voltage Law (KVL) | The voltage rises and drops around any closed loop sum to zero. Energy gained equals energy spent per loop. |  | Kirchhoff and dividers |
| 15 | Resistor | Passive component with a fixed resistance. Limits current and drops voltage. Value read from color bands or printed code. |  | Real components |
| 16 | Capacitor | Passive component that stores energy in an electric field between two plates. Opposes changes in voltage. |  | Real components |
| 17 | Capacitance | Amount of charge a capacitor stores per volt applied: C = Q/V. Measured in farads (F), usually µF, nF, or pF in practice. |  | Real components |
| 18 | Inductor | Passive component, usually a coil, that stores energy in a magnetic field. Opposes changes in current. |  | Real components |
| 19 | Inductance | Measure of how strongly an inductor opposes current change. Measured in henries (H). |  | Real components |
| 20 | Diode | Two-terminal device that conducts current in one direction only. Anode to cathode is the conducting direction. |  | Semiconductor parts |
| 21 | Forward voltage drop of a silicon diode | Roughly 0.7 V. A Schottky diode is lower (about 0.2 to 0.3 V), an LED is higher (about 1.8 to 3.3 V depending on color). |  | Semiconductor parts |
| 22 | LED | Light-emitting diode. A diode that emits photons when forward-biased. Needs a series resistor to limit current. |  | Semiconductor parts |
| 23 | Transistor (function-level) | Three-terminal device where a small signal at one terminal controls a much larger current between the other two. Acts as a switch or an amplifier. |  | Semiconductor parts |
| 24 | DC vs AC | DC (direct current) flows in one constant direction, like a battery. AC (alternating current) reverses direction periodically, like wall power. |  | Reading circuits |
| 25 | Frequency and hertz | Number of complete AC cycles per second. Measured in hertz (Hz). US mains power is 60 Hz. |  | Reading circuits |
| 26 | Short circuit | An unintended low-resistance path that bypasses the load. Current spikes, which is why fuses and breakers exist. |  | Reading circuits |
| 27 | Open circuit | A break in the path so no current can flow. Voltage may still be present across the gap. |  | Reading circuits |
| 28 | Ground | The common reference point that all voltages in a circuit are measured against, defined as 0 V. Not necessarily earth. |  | Reading circuits |
| 29 | Conductor vs insulator | A conductor has loosely bound electrons and passes current easily (copper, aluminum). An insulator holds electrons tightly and resists current (rubber, glass, most plastics). |  | Reading circuits |
| 30 | Capacitor in DC steady state | Behaves as an open circuit. Once fully charged, no current flows through it. |  | Time and DC behaviour |
| 31 | Inductor in DC steady state | Behaves as a short circuit (a plain wire). Once current is steady, it opposes nothing. |  | Time and DC behaviour |
| 32 | RC time constant | τ = R × C. Time for a capacitor to charge to about 63% of its final voltage. Roughly 5τ to be considered fully charged. |  | Time and DC behaviour |
| 33 | Load | Whatever in the circuit consumes the power: a motor, a lamp, a speaker, a chip. The reason the circuit exists. |  | Reading circuits |
| 34 | Voltage divider | Two resistors in series tap an intermediate voltage: V_out = V_in × R2 / (R1 + R2). Very common way to scale a signal down. |  | Kirchhoff and dividers |


---

## Deck: Electricity II — AC, Reactance & Power

Sine waves, reactance and impedance, filters, power factor, and bench instruments.

*37 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Amplitude | The maximum displacement of a waveform from its zero line. For a sine wave this is the peak value. |  | What makes AC different |
| 2 | Peak vs peak-to-peak | Peak is measured from zero to the maximum. Peak-to-peak is measured from the lowest point to the highest, so it is exactly twice the peak for a symmetric sine wave. |  | What makes AC different |
| 3 | RMS voltage | Root mean square: the DC voltage that would deliver the same heating power. For a sine wave, V_rms = V_peak / √2 ≈ 0.707 × V_peak. When someone says "120 V AC" they mean RMS. |  | RMS, the only honest average |
| 4 | Period and frequency | Period T is the time for one full cycle, in seconds. Frequency f is cycles per second, in hertz. They are reciprocals: f = 1/T. |  | What makes AC different |
| 5 | Phase | Where a waveform sits in its cycle relative to a reference, measured in degrees or radians. Two signals "out of phase" peak at different moments. |  | Phase |
| 6 | Phase shift in a capacitor | Current leads voltage by 90°. The capacitor draws the most current when the voltage is changing fastest, which is at the zero crossing, not the peak. |  | Phase |
| 7 | Phase shift in an inductor | Voltage leads current by 90°. The inductor resists the change in current, so current lags behind. |  | Phase |
| 8 | Reactance | Opposition to AC current from a capacitor or inductor. Measured in ohms like resistance, but it depends on frequency and it stores energy rather than dissipating it as heat. |  | Reactance and impedance |
| 9 | Capacitive reactance formula | X_C = 1 / (2πfC). Inversely proportional to frequency: higher frequency means lower reactance, so the capacitor passes it more easily. |  | Reactance and impedance |
| 10 | Inductive reactance formula | X_L = 2πfL. Directly proportional to frequency: higher frequency means more opposition. |  | Reactance and impedance |
| 11 | Impedance | Total opposition to AC, combining resistance and reactance. Z = √(R² + X²) in magnitude, and it carries a phase angle too. Symbol Z, measured in ohms. |  | Reactance and impedance |
| 12 | Why a capacitor blocks DC but passes AC | At DC the frequency is zero, so X_C is infinite and it acts as an open circuit. As frequency rises, X_C falls and current flows more freely. |  | Reactance and impedance |
| 13 | Why an inductor passes DC but blocks AC | At DC, X_L is zero and it behaves as a plain wire. As frequency rises, X_L grows and it increasingly opposes the current. |  | Reactance and impedance |
| 14 | Low-pass filter | A circuit that passes frequencies below a cutoff and attenuates those above it. Simplest version is a series resistor with a capacitor to ground. |  | Filters |
| 15 | High-pass filter | A circuit that passes frequencies above a cutoff and attenuates those below it. Simplest version swaps the resistor and capacitor of a low-pass. |  | Filters |
| 16 | Cutoff frequency | The frequency where a filter has dropped the signal to about 70.7% of its input voltage, which is half the power, or −3 dB. For an RC filter, f_c = 1 / (2πRC). |  | Filters |
| 17 | Resonance | The frequency at which inductive and capacitive reactance cancel exactly, leaving only resistance. In a series LC circuit, impedance hits a minimum here. f_r = 1 / (2π√(LC)). |  | Resonance |
| 18 | Real power | The power actually converted into work or heat, measured in watts. P = V × I × cos(φ). |  |
| 19 | Reactive power | Power that sloshes back and forth between the source and reactive components without doing work. Measured in VAR (volt-amperes reactive). |  |
| 20 | Apparent power | The product of RMS voltage and RMS current, ignoring phase. Measured in VA. It is what the wiring and transformers actually have to handle. |  |
| 21 | Power factor | The ratio of real power to apparent power, equal to cos(φ). A power factor of 1 means voltage and current are in phase and nothing is wasted circulating. |  |
| 22 | Transformer | Two coils sharing a magnetic core. AC in the primary induces AC in the secondary, letting you step voltage up or down. Does not work on DC, because a steady current makes no changing flux. |  | Transformers and rectifiers |
| 23 | Turns ratio | V_secondary / V_primary = N_secondary / N_primary. Step the voltage up and the current steps down proportionally, since power is roughly conserved. |  | Transformers and rectifiers |
| 24 | Rectifier | A circuit that converts AC into DC using diodes. The first stage of nearly every wall adapter. |  | Transformers and rectifiers |
| 25 | Full-wave bridge rectifier | Four diodes arranged so both halves of the AC cycle produce positive output, instead of throwing half of it away like a single-diode half-wave rectifier. |  | Transformers and rectifiers |
| 26 | Smoothing capacitor | A large capacitor placed after a rectifier that charges on the peaks and discharges between them, flattening the pulsing output into something closer to steady DC. |  | Transformers and rectifiers |
| 27 | Ripple | The leftover AC variation riding on top of a rectified DC output. A bigger smoothing capacitor reduces it. |  | Transformers and rectifiers |
| 28 | Voltage regulator | A component or circuit that holds its output voltage steady despite changes in input voltage or load current. A 7805 gives a fixed 5 V, for example. |  | Transformers and rectifiers |
| 29 | Duty cycle | The fraction of one period that a square wave spends high, given as a percentage. 50% is a symmetric square wave. |  | PWM |
| 30 | PWM (pulse width modulation) | Controlling average delivered power by rapidly switching fully on and off and varying the duty cycle. Efficient because the switch is never partly on, so it dissipates little heat. Used for motor speed and LED dimming. |  | PWM |
| 31 | Decibel (dB) | A logarithmic ratio between two power or voltage levels. For voltage, dB = 20 log₁₀(V_out/V_in). −3 dB is the half-power point. |  | Decibels |
| 32 | Bandwidth | The span of frequencies a circuit passes without significant attenuation, usually measured between its −3 dB points. |  | Decibels |
| 33 | Signal-to-noise ratio (SNR) | How large the wanted signal is compared to the background noise, usually stated in dB. Higher is better. |  | Decibels |
| 34 | Oscilloscope | Bench instrument that plots voltage against time, so you can see waveform shape, frequency, amplitude, and glitches that a multimeter would average away. |  | Instruments |
| 35 | Multimeter | Handheld instrument measuring voltage, current, and resistance, plus continuity. Gives you a single number, not a waveform. |  | Instruments |
| 36 | Function generator | Bench instrument that produces waveforms (sine, square, triangle) at a chosen frequency and amplitude, used to feed a circuit under test. |  | Instruments |
| 37 | Breadboard | A solderless prototyping board with internally connected rows, for assembling temporary circuits. Poor at high frequency because of stray capacitance and inductance. |  | Instruments |


---

## Deck: Digital Logic Vocabulary

Gates, truth tables, binary and hex, combinational vs sequential logic.

*42 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Binary | Base-2 number system using only 0 and 1. Each digit is a bit, and each position is worth twice the one to its right. |  | Bytes and hex |
| 2 | Bit, nibble, byte | A bit is one binary digit. A nibble is 4 bits. A byte is 8 bits, holding values 0 to 255 unsigned. |  | Bytes and hex |
| 3 | Hexadecimal | Base-16, using 0-9 and A-F. Convenient because one hex digit maps exactly to 4 bits, so a byte is always two hex digits. |  | Bytes and hex |
| 4 | MSB and LSB | Most significant bit is the leftmost, worth the most. Least significant bit is the rightmost, worth 1. |  | Bytes and hex |
| 5 | Two's complement | How signed integers are stored. Negate by inverting all bits and adding 1. Its advantage is that one adder circuit handles both addition and subtraction. |  | Binary arithmetic |
| 6 | AND gate | Output is 1 only when every input is 1. Think of it as "all of these must be true." |  | The gates |
| 7 | OR gate | Output is 1 when at least one input is 1. |  | The gates |
| 8 | NOT gate (inverter) | Single input, output is the opposite. 0 becomes 1 and 1 becomes 0. |  | The gates |
| 9 | NAND gate | AND followed by NOT. Output is 0 only when all inputs are 1. Functionally complete: any logic circuit can be built from NANDs alone. |  | The gates |
| 10 | NOR gate | OR followed by NOT. Output is 1 only when all inputs are 0. Also functionally complete on its own. |  | The gates |
| 11 | XOR gate | Output is 1 when the inputs differ. The core of binary addition and of parity checking. |  | The gates |
| 12 | XNOR gate | Output is 1 when the inputs are the same. An equality detector. |  | The gates |
| 13 | Truth table | A table listing the output for every possible combination of inputs. With n inputs it has 2ⁿ rows. |  | The gates |
| 14 | Functionally complete set | A set of gates that can build any Boolean function. NAND alone qualifies, as does NOR alone, which is why fabs optimize so heavily for them. |  | The gates |
| 15 | Boolean algebra | The algebra of true and false values, using AND, OR, and NOT. The mathematical tool for simplifying a circuit before you build it. |  |
| 16 | De Morgan's laws | NOT(A AND B) equals (NOT A) OR (NOT B), and NOT(A OR B) equals (NOT A) AND (NOT B). Lets you convert between gate types and push inversions around. |  |
| 17 | Karnaugh map (K-map) | A grid arrangement of a truth table that makes simplification visual. Adjacent cells differ by one bit, so grouping them cancels variables out. |  |
| 18 | Sum of products (SOP) | Expressing a function as ORed AND terms, like AB + CD. Maps directly onto a two-level AND-then-OR gate structure. |  |
| 19 | Combinational logic | Output depends only on the current inputs. No memory, no clock. Adders, multiplexers, and decoders are all combinational. |  | Memory elements |
| 20 | Sequential logic | Output depends on current inputs and on stored past state. Requires memory elements and usually a clock. |  | Memory elements |
| 21 | Half adder | Adds two bits, producing a sum and a carry. Cannot accept a carry coming in, which is why it is only useful for the lowest bit. |  |
| 22 | Full adder | Adds two bits plus a carry-in, producing a sum and a carry-out. Chain them to add multi-bit numbers. |  |
| 23 | Ripple-carry adder | Full adders chained so each carry-out feeds the next carry-in. Simple but slow, because the last bit waits for the carry to propagate all the way through. |  |
| 24 | Multiplexer (MUX) | Selects one of several inputs to pass to a single output, chosen by select lines. A hardware switch. |  |
| 25 | Demultiplexer (DEMUX) | The reverse of a MUX: routes one input to one of several outputs based on select lines. |  |
| 26 | Decoder | Converts an n-bit input into one active line out of 2ⁿ. Used for address decoding and for driving displays. |  |
| 27 | Encoder | The reverse of a decoder: converts one active input line into a binary code. |  |
| 28 | Latch | A memory element that is level-sensitive: it follows its input the whole time the enable is asserted. |  | Memory elements |
| 29 | Flip-flop | A memory element that is edge-sensitive: it captures its input only at a clock edge. The standard storage element in synchronous designs. |  | Memory elements |
| 30 | D flip-flop | On each clock edge it stores whatever is on D and holds it until the next edge. The building block of registers. |  | Memory elements |
| 31 | Register | A group of flip-flops storing a multi-bit value together. |  | Memory elements |
| 32 | Clock | The periodic signal that synchronizes when sequential elements update. Everything in a synchronous design happens on its edges. |  | Memory elements |
| 33 | Clock edge | The transition of the clock signal. Rising edge is low to high, falling edge is high to low. Flip-flops trigger on one or the other. |  | Memory elements |
| 34 | Setup and hold time | Setup is how long data must be stable before the clock edge; hold is how long after. Violating either means the flip-flop may capture garbage. |  |
| 35 | Propagation delay | The time between an input changing and the output settling to its new value. Accumulates through chained gates. |  |
| 36 | Critical path | The slowest path through a combinational block. It sets the maximum clock frequency, because the clock period must exceed it. |  |
| 37 | State machine (FSM) | A design that occupies one of a finite set of states and moves between them based on inputs. The standard way to describe sequential control logic. |  | State machines |
| 38 | Counter | A sequential circuit that advances through a numeric sequence on each clock edge. |  | Memory elements |
| 39 | Shift register | A chain of flip-flops that moves data one position per clock. Used for serial-to-parallel conversion. |  | Memory elements |
| 40 | Tri-state buffer | An output that can be driven high, driven low, or disconnected entirely (high impedance). Lets multiple devices share one bus line without fighting each other. |  | On the bench |
| 41 | Fan-out | How many gate inputs a single output can drive while still holding valid logic levels. Exceeding it degrades the signal. |  | On the bench |
| 42 | Glitch (hazard) | A brief incorrect output caused by unequal path delays converging on a gate. Harmless in synchronous logic if it settles before the clock edge, dangerous otherwise. |  | On the bench |


---

## Deck: Semiconductor Vocabulary I — Materials & Devices

The basic vocabulary: doping, junctions, transistors, and chip-level terms.

*42 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Semiconductor | A material whose conductivity sits between a conductor and an insulator, and can be controlled deliberately. That controllability is the entire basis of modern electronics. |  | The junction |
| 2 | Silicon | The dominant semiconductor material. Cheap, abundant, and it forms a stable native oxide (SiO₂) that works as an excellent insulator, which is why it beat out the alternatives. |  |
| 3 | Doping | Deliberately adding impurity atoms to pure silicon to change how it conducts. Undoped silicon is a poor conductor; doping is what makes it useful. |  |
| 4 | Dopant | The impurity atom added during doping. Phosphorus and arsenic are common n-type dopants; boron is the common p-type dopant. |  |
| 5 | N-type semiconductor | Silicon doped so it has extra free electrons. "N" for negative, because the mobile charge carriers are negative electrons. |  |
| 6 | P-type semiconductor | Silicon doped so it has a deficit of electrons, creating holes. "P" for positive, because the mobile carriers behave as positive charges. |  |
| 7 | Donor atom | A dopant with five valence electrons (like phosphorus). Four bond with the silicon lattice and the fifth is free to move, "donating" an electron. Produces n-type material. |  |
| 8 | Acceptor atom | A dopant with three valence electrons (like boron). It leaves one bond unfilled, creating a hole that can "accept" an electron. Produces p-type material. |  |
| 9 | Charge carrier | Any mobile particle that carries current. In semiconductors these are electrons and holes. |  |
| 10 | Hole | The absence of an electron in the lattice, which moves and behaves like a positively charged particle. Not a real particle, but a genuinely useful way to model p-type conduction. |  |
| 11 | PN junction | The boundary where p-type material meets n-type material. This single structure is the building block of diodes, transistors, solar cells, and LEDs. |  | The junction |
| 12 | Depletion region | The zone right at a PN junction where electrons and holes have recombined, leaving no free carriers. It acts as an insulating barrier, and its width changes with applied voltage. |  | The junction |
| 13 | Forward bias | Applying voltage across a PN junction in the direction that shrinks the depletion region, so current flows. Positive to the p-side, negative to the n-side. |  | The junction |
| 14 | Reverse bias | Applying voltage the other way, widening the depletion region and blocking current. Only a tiny leakage current gets through. |  | The junction |
| 15 | Band gap | The energy an electron must gain to jump from the valence band into the conduction band. Silicon is about 1.12 eV. Small gap means easier conduction; a large gap means an insulator. |  |
| 16 | Valence band | The energy band holding electrons that are bound to atoms. These electrons cannot move freely and do not conduct. |  |
| 17 | Conduction band | The energy band where electrons are free to move through the material and carry current. |  |
| 18 | Intrinsic semiconductor | Pure, undoped semiconductor material. Conducts poorly; carriers come only from thermal energy. |  |
| 19 | Extrinsic semiconductor | Doped semiconductor material. Its conductivity is set by the dopant concentration rather than by temperature alone. |  |
| 20 | Transistor | A three-terminal semiconductor device where the voltage or current at a control terminal governs a much larger current between the other two. Every logic gate in a chip is built from these. |  | Transistors |
| 21 | BJT (bipolar junction transistor) | A transistor with base, collector, and emitter, controlled by base *current*. Uses both electrons and holes, hence "bipolar." Strong at analog amplification, poor for dense digital logic. |  | Transistors |
| 22 | MOSFET | Metal-Oxide-Semiconductor Field-Effect Transistor. Controlled by gate *voltage* across a thin oxide layer rather than by current. Draws almost no gate current, which is why essentially all digital chips use it. |  | Transistors |
| 23 | Gate, source, drain | The three MOSFET terminals. Current flows from source to drain through the channel; the voltage on the gate decides whether that channel exists at all. |  | Transistors |
| 24 | Channel | The conducting path between source and drain that forms when the gate voltage is high enough. No channel means no current. |  | Transistors |
| 25 | Threshold voltage (Vth) | The gate voltage at which the channel forms and the MOSFET turns on. Below it the transistor is off; above it, it conducts. |  | Transistors |
| 26 | NMOS | A MOSFET built on a p-type substrate that conducts when the gate goes high. Electrons carry the current, so it is faster than PMOS. |  | CMOS |
| 27 | PMOS | A MOSFET built on an n-type substrate that conducts when the gate goes low. Holes carry the current, so it is slower than NMOS. |  | CMOS |
| 28 | CMOS | Complementary MOS. Pairs NMOS and PMOS so that in either steady state one is off, drawing essentially no static power. This is why CMOS won, and why nearly every chip you use is CMOS. |  | CMOS |
| 29 | Leakage current | Small unwanted current that flows when a transistor is supposed to be off. Gets worse as transistors shrink, and is a major limit on modern chip power consumption. |  |
| 30 | Switching speed | How fast a transistor can flip between on and off. Sets the ceiling on clock frequency. |  |
| 31 | Wafer | A thin circular slice of single-crystal silicon, typically 300 mm across, on which hundreds or thousands of chips are fabricated at once. |  |
| 32 | Die | One individual chip cut from a finished wafer. "Die size" matters because bigger dies mean fewer per wafer and lower yield. |  |
| 33 | Yield | The percentage of dies on a wafer that actually work. Defects are unavoidable, so yield drives cost more than almost anything else. |  |
| 34 | Integrated circuit (IC) | Many transistors and their interconnections fabricated together on a single piece of semiconductor, rather than wired up as separate parts. |  |
| 35 | VLSI | Very Large Scale Integration. Putting hundreds of thousands to billions of transistors on one chip. The term is largely historical (it followed SSI, MSI, and LSI), but it still names the field of designing chips at that density. |  |
| 36 | Process node | The label for a manufacturing generation, like "5 nm" or "3 nm." Once tied to actual gate length, it is now mostly a marketing name for a generation rather than a physical measurement. |  |
| 37 | Moore's Law | Gordon Moore's 1965 observation that transistor count per chip roughly doubles every two years. An industry-driving economic trend, not a law of physics, and it has been slowing. |  |
| 38 | Fab / foundry | A fabrication plant. A "foundry" (TSMC, Samsung, GlobalFoundries) manufactures chips designed by other companies. A "fabless" company like Nvidia or Apple designs chips but owns no fab. |  |
| 39 | Photolithography | Patterning a chip by projecting light through a mask onto a light-sensitive coating on the wafer, then etching away the exposed regions. Repeated dozens of times to build up the layers. |  |
| 40 | EUV lithography | Extreme ultraviolet lithography, using 13.5 nm light to pattern features far smaller than older tools could reach. The machines cost hundreds of millions each and only ASML makes them. |  |
| 41 | Substrate | The base layer of semiconductor material that everything else is built on top of. |  | Transistors |
| 42 | Interconnect | The metal wiring layers (usually copper) that connect transistors to one another on a chip. Modern chips stack a dozen or more of these layers. |  |


---

## Deck: Semiconductor Vocabulary II — Fabrication & Process

How a chip actually gets built: from sand to a packaged, tested die.

*38 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Czochralski process | How silicon ingots are grown. A seed crystal is dipped into molten silicon and slowly pulled while rotating, drawing up a single continuous crystal. |  |
| 2 | Ingot | The large cylindrical single crystal of silicon produced by crystal growth, later sliced into wafers. |  |
| 3 | Wafer slicing and polishing | Sawing the ingot into thin discs, then lapping and polishing one face to an extremely flat mirror finish. Flatness matters because lithography has almost no depth of focus. |  |
| 4 | Epitaxy | Growing a new crystalline silicon layer on top of the wafer that continues the underlying crystal structure. Gives a cleaner, more precisely doped surface layer than the bulk wafer. |  |
| 5 | Thermal oxidation | Heating the wafer in oxygen or steam to grow a silicon dioxide layer. This native oxide is the insulator that makes the MOSFET gate possible. |  |
| 6 | Photoresist | A light-sensitive polymer coated onto the wafer. Exposure changes its solubility so a pattern can be developed into it. |  |
| 7 | Positive vs negative resist | With positive resist the exposed regions wash away. With negative resist the exposed regions harden and the unexposed regions wash away. |  |
| 8 | Mask (reticle) | The patterned plate carrying the layout for one layer. Light is projected through it onto the resist. A modern chip needs dozens of masks, one per layer, and a mask set costs millions. |  |
| 9 | Exposure and development | Projecting light through the mask onto the resist, then chemically removing the soluble regions to leave a physical stencil on the wafer. |  |
| 10 | Etching | Removing material through the openings in the resist. Wet etching uses liquid chemicals and cuts sideways as well as down. Dry or plasma etching uses ionized gas and cuts straight down, which is what fine features require. |  |
| 11 | Anisotropic vs isotropic etch | Anisotropic etches in one direction, giving vertical sidewalls. Isotropic etches equally in all directions and undercuts the mask. Small features need anisotropic. |  |
| 12 | Ion implantation | Firing dopant ions into the wafer at high energy to place them at a controlled depth and concentration. The modern replacement for thermal diffusion doping, because it is far more precise. |  |
| 13 | Diffusion (as a process step) | Driving dopants into silicon using heat. Simpler than implantation but harder to control, since the dopant spreads sideways as well as down. |  |
| 14 | Annealing | Heating the wafer after implantation to repair crystal damage from the ion bombardment and to activate the dopants into their lattice positions. |  |
| 15 | Deposition | Adding a thin film of material onto the wafer surface. The general category covering CVD, PVD, and ALD. |  |
| 16 | CVD (chemical vapor deposition) | Depositing a film by flowing reactive gases over the heated wafer so a solid product forms on the surface. The workhorse deposition method. |  |
| 17 | PVD and sputtering | Physical vapor deposition: knocking atoms off a solid target with plasma so they land on the wafer. Common for depositing metals. |  |
| 18 | ALD (atomic layer deposition) | Depositing one atomic layer at a time through self-limiting surface reactions. Slow but gives near-perfect thickness control, which is why it is used for the thinnest gate dielectrics. |  |
| 19 | CMP (chemical mechanical planarization) | Polishing the wafer flat between layers using a slurry and a pad. Necessary because each added layer adds bumps, and lithography cannot focus on an uneven surface. |  |
| 20 | Metallization | Depositing and patterning the metal that wires the transistors together. Aluminum historically, copper in modern processes because it has lower resistance. |  |
| 21 | Via | A vertical metal-filled hole connecting one wiring layer to the layer above or below it. Horizontal connections are traces; vertical ones are vias. |  |
| 22 | Damascene process | Building copper interconnect by etching trenches first, filling them with copper, then polishing the excess away with CMP. Used because copper is very hard to etch directly. |  |
| 23 | FEOL and BEOL | Front-end-of-line builds the transistors themselves in and on the silicon. Back-end-of-line builds the metal interconnect layers that wire them together. |  |
| 24 | Cleanroom | A fab space with air filtered to an extreme particle limit. A single dust particle landing on a wafer can kill a die, and the features are far smaller than the particle. |  |
| 25 | Defect density | Defects per unit wafer area. Together with die size it determines yield, which is why big dies are disproportionately expensive. |  |
| 26 | Critical dimension (CD) | The smallest feature size a process must reproduce accurately. How well it is held across the wafer is a core measure of process quality. |  |
| 27 | Overlay | How accurately each new mask layer aligns to the layers already on the wafer. Errors here misconnect features even when each individual layer is patterned perfectly. |  |
| 28 | Process variation | Unavoidable differences between transistors caused by manufacturing tolerances. Two identical-by-design transistors will not switch at exactly the same voltage or speed. |  |
| 29 | Binning | Testing finished chips and sorting them by the speed or feature set they actually achieved. Why the same design ships as several different products at different prices. |  |
| 30 | Wafer sort (probe test) | Electrically testing every die while still on the wafer, using fine probes, so bad dies are marked and never get packaged. |  |
| 31 | Dicing | Sawing or laser-cutting the finished wafer into individual dies along the scribe lines. |  |
| 32 | Packaging | Enclosing a die in a housing that protects it, carries heat away, and provides pins or balls that connect to a circuit board. |  |
| 33 | Wire bonding | Connecting die pads to package leads with fine gold or aluminum wires. Simple and cheap, but limited in pin count and adds inductance. |  |
| 34 | Flip chip | Mounting the die face-down and connecting it through solder bumps directly to the package. Supports far more connections and shorter paths than wire bonding. |  |
| 35 | FinFET | A transistor where the channel is a raised fin with the gate wrapped around three sides. Gives the gate much better control over the channel than a flat planar transistor, which cuts leakage at small sizes. |  |
| 36 | Gate-all-around (GAA) / nanosheet | The successor to FinFET, where the gate fully surrounds stacked horizontal channels on all four sides. Even tighter control, which is what makes 3 nm and below workable. |  |
| 37 | High-k dielectric | A gate insulator material with higher permittivity than silicon dioxide, such as hafnium oxide. Lets the layer stay physically thicker (so electrons cannot tunnel through) while still coupling strongly to the channel. |  |
| 38 | Strained silicon | Deliberately stretching or compressing the silicon lattice so charge carriers move through it faster, improving transistor speed without shrinking anything. |  |


---

## Deck: Semiconductor Vocabulary III — Chip Design Flow

How a chip goes from spec to tape-out: RTL, synthesis, place-and-route, and the vocabulary of the industry.

*43 cards*

| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | RTL (register transfer level) | A description of a design in terms of registers and the logic between them, written in an HDL. The level at which digital chips are actually designed today. |  |
| 2 | HDL (hardware description language) | A language for describing hardware structure and behavior. Verilog, SystemVerilog, and VHDL are the main ones. |  |
| 3 | Verilog and VHDL | The two dominant HDLs. Verilog and its successor SystemVerilog dominate US industry; VHDL is more common in Europe and in defense work. |  |
| 4 | Why HDL is not programming | HDL describes hardware that all exists and runs simultaneously. Lines are not executed in order, and forgetting that is the most common mistake people bring from software. |  |
| 5 | Behavioral vs structural description | Behavioral says what the logic should do and lets tools figure out the gates. Structural spells out the exact components and wiring. |  |
| 6 | Testbench | HDL code written to exercise a design under simulation. It is never fabricated; it exists only to drive stimulus and check outputs. |  |
| 7 | Simulation | Running the design in software with defined inputs to check that it behaves correctly, before committing to hardware. |  |
| 8 | Logic synthesis | Translating RTL into an actual gate-level netlist, using cells available in the target process. The step where abstract description becomes real gates. |  |
| 9 | Netlist | A list of the specific cells in a design and how they are connected. The output of synthesis and the input to physical design. |  |
| 10 | Standard cell library | A pre-designed, pre-characterized collection of small logic blocks (gates, flip-flops, buffers) supplied by the foundry. Synthesis picks from this menu. |  |
| 11 | PDK (process design kit) | The package of models, rules, and cell libraries a foundry gives designers so they can target that specific process. Without one you cannot design for a fab. |  |
| 12 | Floorplanning | Deciding where the major blocks, memories, and I/O sit on the die before detailed placement. Bad floorplanning cannot be fixed later. |  |
| 13 | Place and route (P&R) | Placing every cell at a physical location on the die, then routing the metal connections between them. Where timing, area, and power get decided in practice. |  |
| 14 | Static timing analysis (STA) | Checking that every path meets its timing constraints across all conditions, without running simulation. Exhaustive, and far faster than simulating every case. |  |
| 15 | Timing closure | The iterative grind of fixing every path that misses its timing target. Frequently the longest phase of a chip project. |  |
| 16 | Slack | The margin between a path's required time and its actual arrival time. Positive slack passes; negative slack means that path is too slow. |  |
| 17 | DRC (design rule check) | Verifying the layout obeys the foundry's geometric manufacturing rules, like minimum spacing and width. Violations mean the fab will not build it. |  |
| 18 | LVS (layout versus schematic) | Verifying the physical layout matches the intended netlist. Catches wiring mistakes introduced during physical design. |  |
| 19 | Signoff | The final verification gate where timing, power, DRC, and LVS all pass and the design is declared ready for tape-out. |  |
| 20 | Tape-out | Sending the finished design to the foundry for mask making. The name is a holdover from when layouts shipped on magnetic tape. |  |
| 21 | Bring-up | Powering on the first silicon back from the fab and confirming it works. Where design mistakes that survived verification finally surface. |  |
| 22 | Respin | Fixing bugs found in silicon and manufacturing a new revision. Costs months and millions, which is why verification gets so much effort up front. |  |
| 23 | ASIC | Application-specific integrated circuit: a chip designed for one purpose. Fast and efficient, but fixed forever once fabricated. |  |
| 24 | FPGA | Field-programmable gate array: a chip of configurable logic blocks you reprogram after manufacture. Slower and less efficient than an ASIC, but changeable in minutes instead of months. |  |
| 25 | When FPGA beats ASIC | Low volume, evolving requirements, or prototyping. ASICs win on unit cost, power, and speed once volume is high enough to amortize the mask set. |  |
| 26 | SoC (system on chip) | A chip integrating CPU, memory controllers, accelerators, and I/O onto one die. Your phone processor is an SoC. |  |
| 27 | IP core | A pre-designed reusable block licensed from someone else, like an ARM CPU core or a USB controller. Almost no chip is designed entirely from scratch. |  |
| 28 | Hard IP vs soft IP | Soft IP arrives as synthesizable RTL you can retarget. Hard IP arrives as fixed layout for one process, giving better performance but zero flexibility. |  |
| 29 | EDA (electronic design automation) | The software used to design chips. Cadence, Synopsys, and Siemens EDA dominate the market. |  |
| 30 | Fabless | A company that designs chips and pays a foundry to make them. Nvidia, AMD, Qualcomm, and Apple all operate this way. |  |
| 31 | IDM (integrated device manufacturer) | A company that both designs and fabricates its own chips. Intel and Samsung are the main examples remaining. |  |
| 32 | Verification | Proving the design does what the specification says, before fabrication. Routinely consumes more of a chip project than design itself. |  |
| 33 | Coverage | A measure of how much of the design your tests actually exercised. High coverage does not guarantee correctness, but low coverage guarantees you have not looked. |  |
| 34 | Formal verification | Mathematically proving a property holds for all possible inputs, rather than testing individual cases. Exhaustive where it applies, but does not scale to whole large designs. |  |
| 35 | Emulation | Running the design on specialized hardware, often FPGA-based, far faster than software simulation. Lets you boot real software against the design before silicon exists. |  |
| 36 | Power, performance, area (PPA) | The three-way tradeoff every chip design decision is measured against. Improving one usually costs you one of the others. |  |
| 37 | Dynamic vs static power | Dynamic power is burned switching transistors and scales with clock frequency and activity. Static power leaks continuously even when nothing switches, and it grows as transistors shrink. |  |
| 38 | Clock gating | Shutting the clock off to blocks that are idle so they stop switching. One of the most effective dynamic power savings available. |  |
| 39 | Dark silicon | The portion of a chip that must stay powered off at any moment because powering everything at once would exceed the thermal budget. A central constraint in modern chip architecture. |  |
| 40 | Accelerator | A block designed to do one class of work far more efficiently than a general-purpose CPU. GPUs, and the matrix units in AI chips, are the obvious examples. |  |
| 41 | Chiplet | A smaller die combined with others in one package instead of building a single large monolithic die. Improves yield, since small dies are less likely to contain a fatal defect. |  |
| 42 | Advanced packaging | Techniques for connecting multiple dies in one package, such as 2.5D interposers and 3D stacking. Increasingly where performance gains come from as transistor scaling slows. |  |
| 43 | Memory wall | The gap between how fast processors compute and how fast memory can feed them. The reason cache hierarchies and high-bandwidth memory exist, and a central problem in AI chip design. |  |
