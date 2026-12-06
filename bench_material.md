# Study Material — Bench Practice

Two standalone skills that every other unit assumes you already have.


# PART 1 — LESSONS



---


## Bench 1 — Reading a Datasheet

*Lesson version 1*


!! The three things you actually need from any datasheet — pinout, absolute maximum ratings, and the one graph that matters — plus how to read a min/typ/max table without fooling yourself. One lesson, not a unit. You get good at this by looking up parts repeatedly, not by reading about it.

## 1. What a datasheet is for

Every tutorial tells you to check the datasheet. Almost none of them tell you what to look at, so people open a 90-page PDF, feel stupid, and close it.

You are not reading it. You are looking three things up:

@@@
1. Which pin is which
2. What will destroy it
3. The one graph that describes the behaviour you care about
@@@

Ninety percent of the time that is the whole job, and it takes about four minutes.

## 2. The shape of the document

Datasheets are laid out in roughly the same order regardless of manufacturer.

**Front page** — marketing. A feature list and a block diagram. Skim it to confirm you have the right part, then move on.

**Pin configuration** — the diagram showing which leg is which. Often includes several package variants on one page, which is the first trap: the pinout for a TO-92 through-hole part is not the pinout of the SOT-23 surface-mount version.

**Absolute maximum ratings** — the destruction limits.

**Recommended operating conditions** — the range where it works as specified.

**Electrical characteristics** — the big min/typ/max table.

**Typical performance curves** — the graphs.

**Package dimensions** — physical size and footprint. Ignore until you design a PCB.

## 3. Absolute maximum versus recommended

This distinction is the one that actually blows parts up, and it is worth more than anything else in this lesson.

@@@
Absolute maximum ratings    exceed these and the part may be damaged
                            permanently. Not a operating range.

Recommended operating       stay inside these and the part behaves the
conditions                  way the rest of the datasheet promises.
@@@

The classic example is on your Arduino. The ATmega328P datasheet lists:

@@@
DC current per I/O pin           40.0 mA    absolute maximum
DC current, VCC and GND pins     200.0 mA   absolute maximum
@@@

Every beginner tutorial quotes the 40 mA. It is a destruction limit, not a design target. Arduino's own guidance is to design for **20 mA** per pin, and to stay well under 200 mA total across all pins.

A part run continuously at its absolute maximum is not "at spec", it is on the edge of failure — and it usually fails later, in a way that looks like a mystery bug rather than an obvious burn.

!! Read absolute maximums as "how to break it" and recommended conditions as "how to use it". If a spec appears in both tables, the recommended number is the one you design with.

## 4. Min, typ, max

The electrical characteristics table has three columns, and only two of them are promises.

@@@
Parameter        Min    Typ    Max    Unit    Conditions
VOL (output low)  --    0.3    0.9     V      IOL = 20 mA, VCC = 5 V
@@@

**Typ** is what a sample of parts did on a good day at 25 °C. It is not guaranteed and your part may never hit it.

**Min and max** are guaranteed. Design against those.

The practical rule: if the number being too small hurts you, use the min. If the number being too big hurts you, use the max. Using typ means your circuit works on the bench and fails on somebody else's copy of it.

## 5. Conditions are part of the number

Every specification has test conditions attached, usually in the right-hand column. A number without its conditions is meaningless.

@@@
hFE = 100 min     at Ic = 150 mA, Vce = 1 V
@@@

That transistor's current gain is 100 **at 150 mA**. At 1 mA it may be 300; at 500 mA it may be 30. If you design a switch assuming gain 100 at a current the datasheet never tested, you are guessing.

MOSFETs carry the same trap. Their on-resistance, $R_{DS(on)}$, is often headlined at $V_GS$ = 10 V. Switching from a 5 V pin, look for the figure at $V_GS$ = 4.5 V: that is the spec that tells you whether 5 V will turn the part fully on (Electricity 4).

Watch for these conditions especially:

@@@
Ta = 25 C          room temperature. Hot parts behave differently.
VCC = 5 V          at 3.3 V the numbers move.
Ic, If, IOL        the current the spec was measured at.
@@@

## 6. Four lookups you will actually do

### An LED

You want the **forward voltage** at the current you plan to run, and the **absolute maximum forward current**.

A red LED at 20 mA is typically about 2.0 V; a blue or white one is more like 3.0–3.4 V. The resistor follows:

@@@ math
R = (V_supply - V_f) / I_f
R = (5.0 - 2.0) / 0.020 = 150 ohms
@@@

Use the Vf **at your actual current**, read off the If-versus-Vf curve, not the headline number. That curve is the one graph that matters for an LED, and it is steep — a small voltage change makes a large current change, which is exactly why LEDs need a resistor and not a voltage.

### A transistor used as a switch

Two numbers.

**hFE** (current gain, sometimes called beta) tells you how much base current you need. To switch 100 mA with a gain of 100 you need at least 1 mA of base current — and you deliberately use several times more, because you want it saturated, not linear.

**Vce(sat)** is the voltage left across the transistor when it is fully on, typically 0.2–0.3 V for a small-signal NPN. That times the current is the heat it dissipates.

Also check **Ic max** — the collector current absolute maximum. A 2N3904 is rated 200 mA; people routinely try to drive motors with one.

### A linear regulator

**Dropout voltage** is the minimum difference between input and output. A classic 7805 needs roughly 2 V, so 5 V out requires about 7 V in. Feed it 6 V and the output sags and nothing works, with no obvious cause.

Then check the thermal numbers. A 7805 dropping 12 V to 5 V at 500 mA burns 3.5 W as heat, which needs a heatsink.

### An LDR

The graph that matters is **resistance versus illuminance**, plotted on log-log axes. Read your working light level off the x axis and the resistance off the y axis — that is the number that goes into your divider calculation.

It is also where you discover that an LDR's resistance changes by a factor of a thousand across the range, which is why picking the fixed resistor in the divider decides the light levels your circuit can actually distinguish.

## 7. Pinouts lie if you assume

Through-hole transistor packages are the worst offender. Flat side facing you, legs pointing down:

@@@
2N3904, 2N2222 (TO-92)     E  B  C
BC547, BC548   (TO-92)     C  B  E
@@@

Same package, same job, reversed pinout. Assume one and you have connected emitter and collector backwards, which usually just fails quietly and sometimes destroys the part.

Check the specific datasheet for the specific part number every time. It takes ten seconds and there is no shortcut.

## 8. Finding a datasheet you can trust

Search the exact part number plus "datasheet". Prefer the manufacturer's own PDF — Texas Instruments, ON Semi, Nexperia, Vishay, Microchip — over aggregator sites that mirror old revisions and sometimes the wrong part.

Two warnings worth carrying:

Cheap marketplace parts are often clones or rejects that do not meet the datasheet you are reading. If a part behaves nothing like its specification, counterfeiting is a real possibility, not paranoia.

Datasheets get revised. If something surprises you, check the revision date and the errata.

## 9. A four-minute routine

Before you power any unfamiliar part:

@@@
1. Open the manufacturer datasheet for the exact part number.
2. Find the pinout for YOUR package. Sketch it on paper.
3. Read the absolute maximum voltage and current. Write them down.
4. Check your supply and current are inside the recommended range.
5. Find the one graph for the behaviour you care about and read your
   operating point off it.
@@@

Do that thirty times and it becomes automatic. That is the entire skill.

## 10. Common misconceptions

"40 mA per pin is the limit, so 35 mA is fine." It is the damage threshold. Design for 20 mA.

"Typ is the value." Typ is a hope. Min and max are the promises.

"It's a 5 V part." Check whether that is the absolute maximum or the recommended supply. For many parts the absolute maximum is 6 V and the recommended is 5 V ±10%.

"All TO-92 transistors have the same pinout." No.

"The datasheet's Vf is 1.8 V so I'll use that." That was measured at some current, probably not yours. Read the curve.

## 11. Practice

1. Find the manufacturer datasheet for the exact LED you have and write down Vf at 20 mA and the absolute maximum forward current.
2. Compute the correct series resistor from your supply and that Vf, and compare it to whatever you actually used.
3. Look up the transistor in your kit and write down its pinout, hFE at a stated current, Vce(sat), and Ic max.
4. Find the ATmega328P absolute maximum current per I/O pin and the total VCC/GND limit.
5. Work out how many LEDs at 20 mA you could legally drive from one Arduino before hitting the total limit.
6. Find the dropout voltage of a 7805 and state the minimum input for a stable 5 V out.
7. Find an LDR resistance-versus-illuminance curve and read off the resistance at a typical indoor level.
8. Find one specification in any datasheet where the typ and max values differ by more than 2x, and say what designing to typ would have cost you.

## 12. Answers to the tricky ones

Problem 5: at 20 mA each and a 200 mA total limit, the arithmetic says ten — but that is an absolute maximum, so design for well under it. Five or six LEDs is a sane ceiling, and anything more wants an external supply or a driver.

Problem 6: about 7 V. Below that the 7805 drops out of regulation and the output simply follows the input downwards, minus the dropout.

Problem 8: transistor hFE is the usual example, often 100 min and 300 typ. Design assuming 300 and a part at the low end of the distribution never saturates, so your switch runs hot and the output voltage is wrong.

## 13. Before moving on

[] I know absolute maximum means damage, not operating range
[] I design Arduino pins for 20 mA, not 40 mA
[] I use min and max columns, never typ
[] I always read the test conditions attached to a number
[] I check the pinout for my exact part and package every time
[] I can size an LED resistor from the datasheet Vf at my chosen current
[] I know what dropout voltage means and why 6 V into a 7805 fails
[] I have run the four-minute routine on at least one real part



---


## Bench 2 — Git for Your Own Code

*Lesson version 1*


!! Enough Git to stop losing work and to have something to show a recruiter. Covers the three-state model, add and commit, .gitignore, branches, pushing to GitHub, and how to undo things. A weekend to learn, then you just use it. Not a topic to study twice.

## 1. Why this is worth a weekend

Three reasons, in order of how soon they bite.

You will break working code while changing it, and you will want yesterday's version back. Without Git that version does not exist.

Every project you keep for more than a week deserves one.

A repo of your Arduino sketches and logging scripts with real commit history also means you can see exactly what changed on the day something stopped working.

## 2. Install and identify yourself

Install Git, then set your name and email once. Every commit you ever make is stamped with these.

@@@
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
@@@

Use the email attached to your GitHub account, otherwise your commits will not link to your profile.

@@@
git config --list
@@@

## 3. The three places a file can be

Every Git command makes sense once you have this model, and none of them do before.

@@@
Working directory    the files you are editing right now
Staging area         the changes you have chosen for the next commit
Repository           the permanent history of committed snapshots
@@@

`git add` moves changes from the working directory to the staging area. `git commit` writes the staging area into history as one snapshot.

The staging area exists so you can commit three related changes now and leave a fourth unfinished one alone. Beginners resent it; it becomes the most useful part of the tool.

## 4. Starting a repository

@@@
cd my-arduino-project
git init
@@@

That creates a hidden `.git` folder. That folder **is** the repository — the entire history lives there, locally, with no server involved.

Git commands only work inside a repository's folder. Run one anywhere else and Git answers `fatal: not a git repository`: `cd` into the project first.

@@@
git status
@@@

Run this constantly. It tells you which branch you are on, what has changed, what is staged, and usually suggests the exact command you want next. It is the single most useful command in Git.

## 5. The everyday loop

@@@
git status                          what changed?
git add logger.py                   stage one file
git add .                           stage everything in this folder
git commit -m "Log elapsed time"    record it
git log --oneline                   see the history
@@@

That is the whole daily cycle. Ninety percent of your Git use is those five commands.

Commit messages: write what the change does, in the imperative, short.

@@@
Good    Add CSV flush so Ctrl-C keeps data
Good    Fix baud rate mismatch in logger
Bad     stuff
Bad     asdf
Bad     Fixed the thing I broke earlier lol
@@@

You are writing to yourself in six weeks, when you are bisecting a bug at midnight.

Commit when something works. A commit per working feature is a good rhythm — small enough to undo, large enough to mean something.

## 6. Seeing what changed

@@@
git diff              changes you have NOT staged yet
git diff --staged     changes that ARE staged, about to be committed
git log --oneline     compact history, one commit per line
git show COMMIT       everything that changed in one commit
@@@

Read `git diff` before every commit. It takes five seconds and catches the debug print you meant to delete.

## 7. .gitignore

Some files must never be committed. Create a file called `.gitignore` in the repo root:

@@@
__pycache__/
*.pyc
.venv/
venv/
.vscode/
.DS_Store

# data dumps — keep one sample, not every run
*.csv
!sample_run.csv
@@@

Why it matters: committed junk makes the history noisy, generated files cause pointless merge conflicts, and secrets committed once are in the history forever even if you delete them later.

!! `.gitignore` only affects files Git is not already tracking. If you committed `__pycache__` before adding the rule, it stays tracked. Remove it from tracking, keeping the file on disk, with `git rm --cached -r __pycache__`, then commit.

A note on data: a couple of sample CSVs are useful in a repo. Two hundred megabytes of logged readings are not. Git keeps every version of every file forever.

## 8. Branches

A branch is a separate line of commits. Use one when you want to try something that might not work.

@@@
git branch                     list branches, star marks the current one
git switch -c faster-sampling  create a branch and move onto it
... edit, add, commit ...
git switch main                go back to the known-good version
git merge faster-sampling      bring the work into main
git branch -d faster-sampling  delete it once merged
@@@

Older tutorials use `git checkout -b name` — same thing. `switch` is the newer, clearer command.

The point: `main` always works. Experiments happen elsewhere. If the experiment fails you delete the branch and nothing was ever at risk.

If the same lines changed on both branches, a merge conflict appears in the file:

@@@
<<<<<<< HEAD
BAUD = 9600
=======
BAUD = 115200
>>>>>>> faster-sampling
@@@

Edit the file so it reads the way you want, delete all three marker lines, then `git add` it and commit. That is all a conflict is — Git refusing to guess.

## 9. GitHub

Local Git is complete without a server. GitHub adds a backup and something to show people.

Create an empty repo on GitHub, then:

@@@
git remote add origin https://github.com/you/arduino-logger.git
git push -u origin main
@@@

`origin` is just the conventional name for the main remote. `-u` links your local `main` to the remote one, so afterwards a bare `git push` is enough.

@@@
git push          send your commits up
git pull          fetch and merge the remote's commits
git clone URL     copy a repo down for the first time
@@@

On authentication: GitHub stopped accepting passwords over HTTPS in 2021. You need a **personal access token** in place of the password, or SSH keys. Treat a token like a password — never paste one into your code or a commit.

## 10. Undoing things

Keep this table. It is why you installed Git.

@@@
Unstage a file, keep the edit      git restore --staged file.py
Throw away uncommitted edits       git restore file.py        (destructive)
Fix the last commit message        git commit --amend -m "Better message"
Undo a commit you already pushed   git revert COMMIT
See an old version of a file       git show COMMIT:file.py
Go back and look at an old commit  git switch --detach COMMIT
@@@

`git revert` makes a **new** commit that undoes an old one. It is safe on shared history because it adds rather than rewrites.

Do not reach for `git reset --hard` while learning. It deletes uncommitted work with no confirmation and no undo.

!! Amend only commits that have never been pushed. Amending rewrites history, and rewriting history that someone else has already pulled creates a mess that is genuinely hard to unpick.

## 11. What your repo should look like

For the work you already have:

@@@
arduino-logger/
  .gitignore
  README.md
  sketches/
    ldr_read.ino
  python/
    read_serial.py
    logger.py
    plot_log.py
    analyse_noise.py
  data/
    sample_run.csv
@@@

The README is the part people actually read. Three short paragraphs: what it does, how to wire it, how to run it. Include one of your matplotlib PNGs — a repo with a plot in the README looks like an instrument, which is exactly the point of the bridge lessons.

## 12. Common mistakes, with the actual error text

@@@
fatal: not a git repository (or any of the parent directories): .git
@@@
You are not inside a repo. `cd` into the project, or you forgot `git init`.

@@@
nothing added to commit but untracked files present (use "git add" to track)
@@@
You committed without staging anything.

@@@
error: failed to push some refs to ...
hint: Updates were rejected because the remote contains work that you do not
hint: have locally.
@@@
Someone (often you, from another machine, or GitHub's web editor) committed there first. `git pull` first, resolve anything that conflicts, then push.

@@@
Please tell me who you are.
@@@
You skipped `git config user.name` and `user.email`.

Committing a virtual environment or a gigabyte of CSVs. Fix the `.gitignore` before the first commit, not after.

## 13. Practice

1. Set your global name and email and confirm with `git config --list`.
2. Run `git init` in the folder holding your logger scripts.
3. Write a `.gitignore` covering `__pycache__/`, `.venv/`, and `*.csv` with one sample CSV excluded.
4. Stage and commit your scripts with a real message. Check `git log --oneline`.
5. Change one line, run `git diff`, then stage it and run `git diff --staged`. Note that they show different things.
6. Create a branch, break something on purpose, commit it, switch back to main, and confirm main is untouched.
7. Merge the branch, then delete it.
8. Create a GitHub repo, push, and confirm the files appear in the browser.
9. Write a README with what it does, how to wire it, and how to run it.
10. Make a bad commit, push it, and undo it with `git revert`.

## 14. Answers to the tricky ones

Problem 5: `git diff` shows unstaged changes and goes quiet once you stage them, because the change moved to the staging area — that is `git diff --staged`'s job. Seeing that swap happen is the moment the three-state model clicks.

Problem 6: this is the whole argument for branches. Main is untouched because your commits went onto the branch, not onto main.

Problem 10: revert creates a new commit undoing the old one, so the history shows both the mistake and the fix. That is the correct behaviour on anything you have pushed.

## 15. Before moving on

[] I can explain the working directory, staging area, and repository
[] I run git status without thinking about it
[] I commit working code with a message I would understand in six weeks
[] I have a .gitignore and I wrote it before my first commit
[] I know .gitignore does not untrack an already-committed file
[] I can branch, merge, and resolve a conflict by editing the markers out
[] I have pushed a repo to GitHub with a real README
[] I know which undo commands are safe and which destroy work



---


# PART 2 — FLASHCARDS


Format: each deck lists `Front` then `Back`. Decks map one-to-one onto the lessons above.



---


## Deck: Datasheet Literacy


Pinouts, absolute maximums, min/typ/max, and the numbers you look up most.


*20 cards*


| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Datasheet section telling you which leg is which | pin configuration | the pinout, pinout | The shape of the document |
| 2 | Datasheet section listing the values that will damage the part | absolute maximum ratings | abs max | Ratings |
| 3 | Datasheet section listing the range where the part meets spec | recommended operating conditions |  | Ratings |
| 4 | Which columns of an electrical characteristics table are guaranteed? | min and max | min/max | Ratings |
| 5 | What is the typ column actually worth? | nothing guaranteed, it is a typical sample | not guaranteed | Ratings |
| 6 | Absolute maximum DC current per ATmega328P I/O pin | 40 mA | 40 | Ratings |
| 7 | Current you should actually design an Arduino pin for | 20 mA | 20 | Ratings |
| 8 | Absolute maximum total current through the Arduino VCC and GND pins | 200 mA | 200 | Ratings |
| 9 | Ambient temperature most datasheet specs assume | 25 C | 25 degrees, 25C | Conditions |
| 10 | Typical forward voltage of a red LED at 20 mA | about 2.0 V | 2V, 2 volts | Looking parts up |
| 11 | Write the formula for an LED series resistor | R = (Vsupply - Vf) / If |  | Looking parts up |
| 12 | Transistor specification giving current gain | hFE | beta | Conditions |
| 13 | Transistor specification giving the voltage across it when fully on | Vce(sat) | saturation voltage | Looking parts up |
| 14 | Transistor specification limiting how much load current it can carry | Ic max | collector current max | Conditions |
| 15 | Minimum input voltage a 7805 needs for a stable 5 V out | about 7 V | 7V | Looking parts up |
| 16 | Name for the input-to-output difference a regulator requires | dropout voltage | dropout | Looking parts up |
| 17 | TO-92 pin order of a BC547 with the flat side facing you | C B E |  | Looking parts up |
| 18 | TO-92 pin order of a 2N3904 with the flat side facing you | E B C |  | Looking parts up |
| 19 | The graph that matters most when using an LDR | resistance versus illuminance | R vs lux, resistance vs light | Looking parts up |
| 20 | Most trustworthy source for a datasheet | the manufacturer's own PDF | the manufacturer | Sources and routine |


---


## Deck: Git Basics


The everyday commands, the three-state model, .gitignore, and the undos.


*21 cards*


| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Command that creates a repository in the current folder | git init |  | The daily loop |
| 2 | Command that shows what has changed and what is staged | git status |  | The daily loop |
| 3 | Command that stages a single file | git add file.py | git add | The daily loop |
| 4 | Command that stages everything in the current folder | git add . |  | The daily loop |
| 5 | Command that records the staged changes with a message | git commit -m "message" | git commit -m | The daily loop |
| 6 | Command showing compact one-line history | git log --oneline |  | The daily loop |
| 7 | Command showing changes you have NOT staged yet | git diff |  | The daily loop |
| 8 | Command showing changes that ARE staged | git diff --staged | git diff --cached | The daily loop |
| 9 | The three places a change can live in Git | working directory, staging area, repository | working, staging, repository | Setup |
| 10 | File that lists paths Git should ignore | .gitignore |  | Keeping junk out |
| 11 | Does .gitignore untrack a file you already committed? | no | no, it only affects untracked files | Keeping junk out |
| 12 | Command that untracks a committed file but keeps it on disk | git rm --cached file | git rm --cached | Keeping junk out |
| 13 | Command that creates a branch and switches to it | git switch -c name | git checkout -b name | Branches |
| 14 | Command that merges a branch into the current one | git merge name |  | Branches |
| 15 | Command that links a local repo to a GitHub remote | git remote add origin URL |  | Remotes |
| 16 | Command that pushes for the first time and links the branch | git push -u origin main |  | Remotes |
| 17 | Command that fetches and merges the remote's commits | git pull |  | Remotes |
| 18 | Command that unstages a file but keeps the edit | git restore --staged file |  | Undoing |
| 19 | Command that safely undoes a commit you already pushed | git revert COMMIT | git revert | Undoing |
| 20 | What replaced passwords for GitHub over HTTPS | a personal access token | PAT, token, SSH keys | Remotes |
| 21 | Error text when you run a git command outside a repository | not a git repository |  | The daily loop |
