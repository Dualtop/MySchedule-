# Adding lessons to Foundry

Everything on the site is built from plain-text files in this folder. You edit
the text, run one command, and `foundry.html` is rebuilt with the new material,
its modules, its module checks, and its flashcards.

```
node build.js --parse
```

The build prints a summary and a list of WARNINGS. A clean build has none.


## Where things go

| File | What it holds |
|---|---|
| `topics.md` | The topics, their order, their lessons, icons, and planned lessons |
| `scope.md` | What the site leaves out for now: whole lessons, single modules, single cards, and renamed lessons |
| `base_material.md` | Python units 1–9, Electricity 1–2, Digital Logic, Semiconductors |
| `electronics_material.md`, `electronics_material_2.md` | Electricity 3–4 (power, driving loads) and Electricity 5 (op-amps) |
| `bass_material.md` … `bass_material_3.md` | Bass Electronics: Bass 1–3 (pickups, passive wiring, preamps), Bass 4–5 (a pedal; amps, DI and headphones) and Bass 6 (an Arduino tuner) |
| `bridge_material.md` | Python ↔ Hardware (Bridge 1–4) |
| `bench_material.md` | Reading a Datasheet, Git |
| `cpp_material.md` … `cpp_material_4.md` | C++ 1–8, two lessons per file, read in that order |
| `circuit_design_material.md`, `circuit_design_material_2.md` | LTspice 1–2 and Fusion 1–3. They are written under their first titles, Design 1 to 5, and renamed in scope.md so progress is kept |
| `ltspice_material.md` | LTspice 3 (op-amps, noise, distortion, WAV files) and LTspice 4 (RF basics for wireless projects) |
| `structure*.md` | Module maps and questions for each lesson |
| `structure_cpp.md`, `structure_cpp_2.md` | Module maps for C++ 1–4 and 5–8 |
| `structure_design.md` | Module maps for LTspice 1–2 and Fusion 1–3, under their source titles |
| `structure_electronics.md`, `structure_bass.md`, `structure_ltspice.md` | Module maps for Electricity 3–5, Bass 1–6 and LTspice 3–4 |
| `cards.md` | Splitting big decks into small ones, and adding cards to existing decks |
| `programs.md`, `expansions_*.md` | Extra sections appended to existing lessons |
| `archive/` | Retired material (Calculus, PHIL 1145). Not loaded. |


## Scope

The site covers what you need to design, build, program and debug your own
projects, and nothing beyond that for now. `scope.md` is where that line is
drawn. Its sections:

```
## Lessons left out
- Semiconductors 2 — Fabrication & Process

## Modules left out
- Digital Logic — Gates, Numbers & Sequential Circuits :: Timing

## Cards left out
- Semi 1d · CMOS :: Photolithography

## Renamed
- Semiconductors 1 — Materials & Devices => Semiconductors 1 — Diodes, Transistors & MOSFETs
```

A rename works for a deck as well as a lesson, and like a lesson the deck keeps
its id, so every card keeps its review history. Source files, module maps and
`# Modules:` lines keep using the original title.

A left-out module takes its sections, its questions and the cards placed in
it. Nothing is deleted from the source files: delete the line in scope.md and
rebuild to bring it back. A renamed lesson keeps its id, so its progress
stays; list it in topics.md under the new title. Card ids are fixed by the
build from each card's authored position, so leaving cards out never shifts
the review history of the cards that remain.


## 1. Write the lesson (in cpp_material.md or circuit_design_material.md)

Under the PART 1 heading, a lesson starts with a level-2 heading that is its
exact title, and its sections are numbered level-2 headings:

```
## C++ 1 — Toolchain, Compiling & Your First Program

!! One-paragraph summary of the lesson. The first !! line is the lesson's summary.

## 1. Overview

Plain paragraphs are just text. **bold**, *italic* and `code` work inline.

## 2. Compiling and linking

### A sub-heading inside a section

@@@
g++ -Wall -std=c++17 main.cpp -o hello
./hello
@@@

- a bullet
- another bullet

1. a numbered step
2. another step

[] a checklist item you tick off
++ A program to build: write a program that prints the size of int, double and char.
```

| Mark | Means |
|---|---|
| `!!` | callout / note (the first one is the lesson summary) |
| `##` + number | a section; numbering is stripped from the title |
| `###` | sub-heading; long sections are split into steps at these |
| `@@@` … `@@@` | code block (keeps spacing — use it for netlists and SPICE directives too) |
| `[]` | checklist item |
| `++` | "program to build" task (never auto-checked; you tick it) |


### Equations

Write equations as plain text; the app typesets them, so `a / b` is set as a
stacked fraction with the bar between, `x_out` and `x^2` sit as subscript
and superscript, and `sqrt(x)` or `√x` draws a radical.

A block of equations goes in a `@@@ math` fence, one equation per line:

```
@@@ math
V_ripple = I_load / (f_ripple x C)
At 1 kHz: X_C = 1 / (2 x pi x 1000 x 1e-6) = 159 ohms     a note after three spaces
@@@
```

Inline, wrap it in dollars: `$f_c = 1/(2πRC)$`. The same works in questions
and on cards; a card's typed answer is still checked against the plain text.

| Write | Get |
|---|---|
| `a / b`, `(a + b) / c` | a stacked fraction; brackets around a whole numerator or denominator are dropped |
| `V_out`, `R_{DS(on)}`, `R1` | subscripts: R1 becomes R with a subscript 1 |
| `V^2`, `e^(-t/tau)`, `I²` | superscripts |
| `x`, `×`, `·` | multiplication: a written `x` is shown as × between numbers and left out between symbols, as in 2πfC |
| `pi`, `tau`, `omega`, `Delta` | the Greek letters |
| `sqrt(…)`, `log10(…)`, `ln(…)` | functions |
| `4.7k`, `100n`, `1e-6` | SPICE-style values, and powers of ten |
| `50 mA`, `1592 ohms`, `10 µF` | a number with its unit, set upright |
| `Label: equation` | a label before the equation (no `=` or `_` in the label) |
| three or more spaces, then text | a note after the equation |

Leave tables, code, SPICE directives and binary arithmetic in plain `@@@` blocks.


## 2. Write its flashcard deck (Part 2 of the same file)

Each lesson needs exactly one deck, in the same order as the lessons.

```
## Deck: C++ 1 — Toolchain

Compilers, linkers, flags and the first program.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Command that compiles main.cpp into an executable named hello | g++ main.cpp -o hello | clang++ main.cpp -o hello | From source to executable |
| What does the linker do? | Joins object files and libraries into one executable, resolving calls between them |  |  |
```

- **Front / Back**: short backs (≤ 6 words) are typed and auto-checked; longer
  ones are written out and self-graded.
- **Also accepted**: comma-separated alternatives for typed answers.
- **Module**: pins the card to the module that teaches it, by exact title.
  Every card needs one, and the build warns about any card without it. A card
  without one is placed by matching its words against the modules, which is
  only a fallback: it misfiles cards that share words with the wrong module.
  Cards never go in `Start here`, `Practice and review`, `Programs to build`
  or `More questions`, so a fact taught only in one of those (a Common mistakes
  section, say) has to be taught in a teaching module too before it gets a card.

A module's cards become its **Module check**, the last step of that module.
Every module with at least one card gets a check automatically.

To cut a big deck into small ones, add to `cards.md`:

```
# Split: C++ 1 — Toolchain
1-12 || C++ 1a · Compiling
13-24 || C++ 1b · Errors & flags
```


## 3. Map its modules (structure_cpp.md or structure_design.md)

A module is a small group of sections with its own questions. Every section
must be in exactly one module (the build warns otherwise).

```
# Modules: C++ 1 — Toolchain, Compiling & Your First Program
## Start here
- Overview
## From source to executable
- Compiling and linking
?> Guiding question shown when the module opens || its answer
?- Mid-module question, shown halfway through || its answer
?! Review question: shown as a pop quiz one or two modules later || its answer
?!2 Review question forced to appear exactly two modules later || its answer
## Practice and review
- Practice
```

Every question can be written out in the app before the answer is revealed,
and you can then mark "I had it" or "Not yet". Both are tracked.

### Prerequisites

A module names what it builds on with a `needs:` line, anywhere in its block:

```
## The pickup as a circuit
- The pickup as a circuit
needs: Electricity 2 :: Resonance; Electricity 2 :: Filters
```

Name a lesson by its full title or by the part before " — ", and a module by
its exact title after `::`; leave the module off to need the whole lesson.
`needs:` under `## Start here` applies to the whole lesson. In the app, a
module whose prerequisites are not done yet opens on a "Finish these first"
notice with links to them, and an "open it anyway" button for material you
already know. Every module lists what it builds on at its first step.

**The rule**: anything a lesson relies on must be on the site in full. So the
build warns when a `needs:` line, or any mention of a lesson by name in a
lesson's text, questions or cards ("Electricity 2", "C++ 7", or
"(Electricity 2, Filters)" with a module or section after the comma), points
at something that does not exist, is only planned, or is left out by
scope.md. Write the missing material, or reword the reference; never leave
the warning. In hardware lessons, "Unit 3" must be written "Python Unit 3".


## 4. Put it on the site (topics.md)

Change the lesson's `planned:` line into a lesson line, with an optional icon:

```
# Topic: C++
icon: braces
blurb: …
- C++ 1 — Toolchain, Compiling & Your First Program [braces]
planned: C++ 2 — Types, Variables & Operators
```

Icons available: box quote loop branch stack file cube chart bug bolt sine gate
atom factory chip usb table graph target doc git code braces pcb scope sigma
lock check star flame crown cards brain trophy flag clock play.

Then run `node build.js --parse`, open `foundry.html`, and check the lesson's
module list on the Lessons page.


## What the app tracks for each lesson

- Steps opened (by step, so adding modules never shifts your progress)
- Module status: not started → in progress → read → done (read and checked) →
  mastered (check ≥ 80%)
- Module check scores: best, last, attempts
- Your verdict on each question you revealed
- Card schedule (spaced repetition, boxes 1–5) for every card
- Time spent in the lesson, and daily activity for the Stats heatmap
