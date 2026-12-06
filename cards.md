# Deck splits and new cards

`# Split:` cuts an authored deck into smaller decks by card range, so a sitting is
one coherent topic rather than a mixed bag. Ranges refer to the original card numbers.
`# Cards:` appends new cards to a named sub-deck.


# Split: Python 1 — Variables, Types & Operators
1-9 || Python 1a · Operators & arithmetic
10-18 || Python 1b · Types & keywords
19-26 || Python 1c · Conversion & style

# Split: Python 2 — Strings & f-strings
1-12 || Python 2a · Indexing & slicing
13-23 || Python 2b · Methods & f-strings

# Split: Python 3 — Conditionals & Loops
1-12 || Python 3a · Conditions & truthiness
13-23 || Python 3b · Loops & control flow

# Split: Python 4 — Functions & Scope
1-12 || Python 4a · Defining & calling
13-23 || Python 4b · Arguments & scope

# Split: Python 5 — Lists, Tuples, Dicts & Sets
1-9 || Python 5a · Lists
10-18 || Python 5b · Dicts & sets
19-26 || Python 5c · Copies & comprehensions

# Split: Python 6 — Files & Exceptions
1-12 || Python 6a · Files & modes
13-23 || Python 6b · Exceptions

# Split: Python 7 — Classes & Objects
1-11 || Python 7a · Classes & instances
12-22 || Python 7b · Dunders & inheritance

# Split: Python 8 — NumPy & Matplotlib
1-13 || Python 8a · NumPy arrays
14-26 || Python 8b · Matplotlib

# Split: Python 9 — Errors & Debugging
1-11 || Python 9a · Exception types
12-21 || Python 9b · Debugging method

# Split: Electricity Fundamentals
1-12 || Electricity 1a · Quantities & Ohm's law
13-24 || Electricity 1b · Networks & dividers
25-34 || Electricity 1c · Components & measurement

# Split: Electricity II — AC, Reactance & Power
1-13 || Electricity 2a · Waves, RMS & phase
14-26 || Electricity 2b · Reactance & filters
27-37 || Electricity 2c · Power & conversion

# Split: Digital Logic Vocabulary
1-11 || Digital 1a · Number systems
12-22 || Digital 1b · Gates & Boolean algebra
23-32 || Digital 1c · Latches & flip-flops
33-42 || Digital 1d · Sequential & timing

# Split: Semiconductor Vocabulary I — Materials & Devices
1-11 || Semi 1a · Junction basics
12-22 || Semi 1b · Junctions & transistors
23-32 || Semi 1c · MOSFETs
33-42 || Semi 1d · CMOS

# Split: Semiconductor Vocabulary II — Fabrication & Process
1-10 || Semi 2a · Wafers & lithography
11-20 || Semi 2b · Etch, dope, deposit
21-30 || Semi 2c · Interconnect & cleanroom
31-38 || Semi 2d · Yield, test & package

# Split: Semiconductor Vocabulary III — Chip Design Flow
1-11 || Semi 3a · RTL & verification
12-22 || Semi 3b · Synthesis & physical design
23-33 || Semi 3c · Timing & tape-out
34-43 || Semi 3d · Industry & trade-offs

# Split: Bridge 4 — Measurement Stats
1-10 || Bridge 4a · Mean, spread & error
11-20 || Bridge 4b · Resolution & calibration

# Split: Datasheet Literacy
1-10 || Datasheet 1a · Sections & ratings
11-20 || Datasheet 1b · Part lookups

# Split: Git Basics
1-11 || Git 1a · Everyday commands
12-21 || Git 1b · Branches, remotes & undo


# Cards: Electricity Fundamentals :: Electricity 1a · Quantities & Ohm's law

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Volts divided by kilohms gives what unit directly? | milliamps | mA | Prefix arithmetic |
| Milliamps times kilohms gives what unit directly? | volts | V | Prefix arithmetic |
| Volts times milliamps gives what unit directly? | milliwatts | mW | Prefix arithmetic |
| Kilohms times microfarads gives what unit directly? | milliseconds | ms | Prefix arithmetic |
| Current through 4.7 kilohms at 9 V, in mA | 1.91 mA | 1.9, 1.91 | Prefix arithmetic |
| Power dissipated by 5 V across 220 ohms | 114 mW | 0.114 W, 113 mW | Ohm's law and power |
| What does m mean as a prefix, and M? | milli and mega | milli, mega | Prefix arithmetic |
| Double the voltage across a fixed resistor and the power does what? | quadruples | goes up 4x, x4 | Ohm's law and power |

# Cards: Electricity Fundamentals :: Electricity 1b · Networks & dividers

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| First step when untangling any resistor network | label every node | label the nodes | Untangling networks |
| Free check on any network answer | currents into a node equal currents out | KCL, Kirchhoff's current law | Kirchhoff and dividers |
| Two resistors sharing both nodes are in what? | parallel |  | Series and parallel |
| Shortcut for two resistors in parallel | (R1 x R2) / (R1 + R2) | product over sum | Series and parallel |
| 1 kilohm in series with 2k parallel 3k — total resistance | 2.2 kilohms | 2.2k | Untangling networks |
| Output of a 5 V divider with 1k on top and 3k on the bottom | 3.75 V |  | Kirchhoff and dividers |
| Best fixed resistor to pair with an LDR spanning 1k to 100k | 10 kilohms | 10k, the geometric mean | Designing a divider |
| Why the geometric mean and not the arithmetic mean for a divider | the divider responds to ratios, not differences | ratios | Designing a divider |

# Cards: Electricity Fundamentals :: Electricity 1c · Components & measurement

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| How many nodes do six ground symbols on one schematic represent? | one | 1, one node | Reading circuits |
| First measurement to take on a circuit that does nothing | the supply voltage at the board | rail voltage at the board | On the bench |
| Fastest way to find out whether two points are the same node | continuity mode | continuity | Reading circuits |
| A dot where two schematic lines cross means what? | they connect | connected | Reading circuits |
| Design current limit for one Arduino I/O pin | 20 mA | 20 | Semiconductor parts |
| A component that gets hot within seconds means what? | far too much current is flowing | too much current, a short | On the bench |

# Cards: Electricity II — AC, Reactance & Power :: Electricity 2a · Waves, RMS & phase

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Write the formula converting a Δt measurement into phase degrees | $360 x (Δt / T)$ | 360*dt/T | Phase |
| Phase shift of an RC filter exactly at its cutoff frequency | 45 degrees | 45 | Phase |
| Output amplitude at the cutoff, as a fraction of the input | 0.707 | 1/sqrt(2), 70.7% | Filters |
| Peak voltage of a 120 V RMS sine | about 170 V | 170 | RMS, the only honest average |
| RMS of a 10 V peak-to-peak sine | 3.54 V | 3.5 | RMS, the only honest average |

# Cards: Electricity II — AC, Reactance & Power :: Electricity 2b · Reactance & filters

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| First component to choose when designing an RC filter, and why | the capacitor, because the practical range is narrow | the capacitor | Filters |
| Roll-off of a first-order filter, in dB per decade | 20 dB per decade | -20 dB/decade | Filters |
| Attenuation one decade past the cutoff | about 20 dB, a factor of ten | 20 dB | Filters |
| Voltage ratio corresponding to -6 dB | 0.5 | half | Decibels |
| Voltage ratio corresponding to -20 dB | 0.1 | one tenth | Decibels |
| Why -3 dB is called the half-power point | power goes as voltage squared, and 0.707 squared is 0.5 | 0.707^2 = 0.5 | Decibels |
| Trade you accept when lowering a filter's cutoff | slower response to real changes | slower response | Filters |
| Quality factor of a series RLC circuit | $Q = (1/R) √(L/C)$ | Q = sqrt(L/C)/R, (1/R)sqrt(L/C) | Resonance |
| Does more series resistance make a resonant peak taller or flatter? | Flatter | flatter, lower | Resonance |
| Width of a resonant peak with quality factor Q | About $f_r / Q$ | f_r/Q, fr/Q, f/Q | Resonance |

# Cards: Electricity II — AC, Reactance & Power :: Electricity 2c · Power & conversion

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Write the formula for smoothing capacitor ripple | $ΔV = I x t / C$ | dV = It/C | Transformers and rectifiers |
| Refill interval for a full-wave rectifier on 60 Hz mains | 8.3 ms | 8.3 | Transformers and rectifiers |
| Two capacitor ratings that both matter on an electrolytic | capacitance and voltage rating | capacitance and voltage | Transformers and rectifiers |
| Halving the ripple requires what change to the capacitor? | double it | doubling C | Transformers and rectifiers |
| Average voltage from 25% duty PWM on a 5 V rail | 1.25 V | 1.25 | PWM |
| Minimum PWM frequency to avoid visible LED flicker | about 100 Hz | 100 Hz | PWM |
| Why PWM is efficient | the switch is never half on, so it dissipates almost nothing | the transistor is fully on or fully off | PWM |
| Meter type needed to measure a non-sine waveform correctly | true RMS | true-RMS | Instruments |

# Cards: Digital Logic Vocabulary :: Digital 1a · Number systems

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| How many bits does one hex digit represent? | four | 4, a nibble | Bytes and hex |
| Binary 1011 0110 in hex | B6 | 0xB6 | Bytes and hex |
| Which end do you group bits from when converting to hex? | the right | right, least significant end | Bytes and hex |
| Value of 2^10 | 1024 |  | Converting numbers |
| Value of 2^16 | 65536 |  | Converting numbers |
| Decimal 200 in binary | 11001000 |  | Converting numbers |
| Signed range of an 8-bit two's complement number | -128 to 127 |  | Binary arithmetic |
| Why the signed range is asymmetric | zero occupies one of the positive slots | zero takes a slot | Binary arithmetic |

# Cards: Digital Logic Vocabulary :: Digital 1b · Gates & Boolean algebra

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Transistor count of a CMOS NAND2 gate | four | 4 | The gates |
| Transistor count of a CMOS AND2 gate | six | 6 | The gates |
| Why AND costs more transistors than NAND | it is a NAND plus an inverter | NAND + inverter | The gates |
| Why NAND is preferred over NOR in CMOS | NOR stacks slow PMOS transistors in series | PMOS is slower in series | The gates |
| Real cost of a redundant term in a Boolean expression | area, power and delay in silicon | transistors, area and power |

# Cards: Digital Logic Vocabulary :: Digital 1d · Sequential & timing

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Write the inequality that sets the minimum clock period | T >= t_clk-to-q + t_logic + t_setup + t_skew | Tclk >= tcq + tlogic + tsu + tskew |
| Which timing violation cannot be fixed by slowing the clock? | a hold violation | hold |
| How a hold violation is actually fixed | add delay to the data path | adding delay |
| Three standard fixes for a failing setup path | simplify the logic, pipeline it, or slow the clock | simplify, pipeline, slow the clock |
| Difference between a Moore and a Mealy machine | Moore outputs depend on state only; Mealy also on inputs | Moore: state only | State machines |
| Which machine type has glitch-free outputs? | Moore |  | State machines |
| Resistor value typically used as a pull-up on an input | 10 kilohms | 10k | On the bench |
| Typical bounce duration of a mechanical switch | 1 to 20 ms | about 10 ms | On the bench |
| Capacitor value placed at every IC's power pin | 100 nF | 0.1 uF, 100nF | On the bench |
| What missing decoupling capacitors look like when debugging | intermittent faults that resemble software bugs | random glitches | On the bench |

# Cards: Semiconductor Vocabulary I — Materials & Devices :: Semi 1a · Junction basics

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Band gap of silicon in electronvolts | 1.12 eV | 1.1 |
| Thermal energy available at room temperature, in eV | 0.026 eV | 0.025, kT |
| Band gap of silicon carbide, and why it is used | 3.26 eV, it withstands high voltage and heat | 3.26 eV |
| Why leakage current rises as a chip heats | more carriers gain enough thermal energy to cross the gap | thermal carriers |
| Name for the loop where heat causes leakage which causes more heat | thermal runaway |  |

# Cards: Semiconductor Vocabulary I — Materials & Devices :: Semi 1b · Junctions & transistors

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Roughly how many silicon atoms per dopant atom at typical doping | about five million | 5 million |
| Factor by which typical doping raises the carrier concentration | about one million | 10^6 |
| Electron mobility in silicon, approximately | 1400 cm²/V·s | 1400 |
| Hole mobility in silicon, approximately | 450 cm²/V·s | 450 |
| Consequence of holes being slower than electrons | PMOS must be drawn wider than NMOS | PMOS is wider | CMOS |

# Cards: Semiconductor Vocabulary I — Materials & Devices :: Semi 1c · MOSFETs

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| MOSFET region used by digital circuits when fully on | linear | triode, ohmic | Transistors |
| MOSFET region used by analog amplifiers | saturation |  | Transistors |
| Gate voltage at which a logic-level MOSFET must be fully specified | 4.5 V or lower | 4.5V | Reading device curves |
| Write the formula for MOSFET conduction loss | $P = I² x R_DS(on)$ | I^2 * Rds(on) | Reading device curves |
| Dissipation of 2 A through 500 milliohms | 2.0 W | 2 W | Reading device curves |
| Sign that a datasheet's MOSFET is not logic-level | R_DS(on) only quoted at V_GS = 10 V | only specified at 10 V | Reading device curves |

# Cards: Semiconductor Vocabulary I — Materials & Devices :: Semi 1d · CMOS

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| How many transistors conduct in a settled CMOS inverter? | exactly one | one | CMOS |
| Why NMOS logic could not scale to large chips | its pull-up resistor draws static current continuously | constant static current |
| Which term in C V² f gives the biggest power win when reduced? | voltage, because it is squared | V, voltage |
| Name for the brief current spike when both devices are partly on | short-circuit current | crowbar current | CMOS |
| Rule that gave more transistors, more speed and no extra heat | Dennard scaling |  |
| Approximate year Dennard scaling ended | 2005 | around 2005 |
| Why supply voltage stopped falling below about 1 V | threshold voltage cannot scale without leakage exploding | leakage |
| Term for more transistors on a die than you can power at once | dark silicon |  |

# Cards: Semiconductor Vocabulary II — Fabrication & Process :: Semi 2a · Wafers & lithography

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Write the resolution equation for photolithography | Resolution = k1 x λ / NA | k1*lambda/NA |
| Wavelength of deep-UV ArF lithography | 193 nm | 193 |
| Wavelength of EUV lithography | 13.5 nm | 13.5 |
| Why EUV needs mirrors and vacuum rather than lenses | EUV is absorbed by everything, including air and glass | it is absorbed by everything |
| How EUV light is generated | a laser vaporising tin droplets into plasma | tin plasma |
| What multi-patterning costs you | two or more masks and exposures for a single layer | double the masks and time |

# Cards: Semiconductor Vocabulary II — Fabrication & Process :: Semi 2d · Yield, test & package

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Write the yield approximation formula | Y = e^(-D x A) | exp(-DA) |
| Yield of a 6 cm² die at 0.1 defects per cm² | about 55% | 55 |
| Yield of a 0.5 cm² die at 0.1 defects per cm² | about 95% | 95 |
| Why chiplets beat one large die | small dies yield far better, and yield falls exponentially with area | better yield curve |
| Name for sorting finished chips by what actually works | binning |  |
| Packaging style using solder bumps with the die face down | flip chip |  |
| Packaging style placing several dies on a silicon interposer | 2.5D | interposer, 2.5D packaging |
| Why power delivery now needs thousands of connections | a modern processor draws over 100 A at about 1 V | huge current at low voltage |

# Cards: Semiconductor Vocabulary III — Chip Design Flow :: Semi 3a · RTL & verification

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Verilog block used for anything that remembers state | always_ff | always_ff @(posedge clk) |
| Verilog block used for purely combinational logic | always_comb |  |
| Assignment operator used inside always_ff | <= | non-blocking |
| Assignment operator used inside always_comb | = | blocking |
| What an unassigned branch in always_comb creates | an inferred latch | a latch |
| How to prevent inferred latches permanently | assign defaults at the top of the block | default assignments |
| Share of chip project effort spent on verification | 60 to 70% | about two thirds |
| Metric that shows what your tests actually exercised | coverage | functional coverage |

# Cards: Semiconductor Vocabulary III — Chip Design Flow :: Semi 3c · Timing & tape-out

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Definition of slack in a timing report | required time minus arrival time | required - arrival |
| What negative slack means | the path fails at this clock speed | the design fails timing |
| What WNS stands for and measures | worst negative slack, the single worst path | worst negative slack |
| What TNS tells you that WNS does not | how widespread the failures are | total negative slack |
| Two fixes for a failing setup path that do not slow the clock | restructure the logic or pipeline it | simplify or pipeline |

# Cards: Semiconductor Vocabulary III — Chip Design Flow :: Semi 3d · Industry & trade-offs

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Approximate break-even volume between an FPGA and an ASIC | tens of thousands of units | ~26,000, tens of thousands |
| Speed advantage of an ASIC over an equivalent FPGA | roughly 5 to 10 times | 5-10x |
| Power advantage of an ASIC over an equivalent FPGA | roughly 10 to 100 times | 10-100x |
| Adder structure with the smallest area and lowest power | ripple carry |  |
| Adder structure used when delay matters most | carry lookahead |  |
| Rational response to dark silicon | specialised accelerator blocks that idle when unused | specialisation |
| Why more cores do not solve the memory wall | they increase demand on the same memory bottleneck | more cores need more bandwidth |

# Cards: Bridge 4 — Measurement Stats :: Bridge 4b · Resolution & calibration

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Samples needed to halve an uncertainty you already have | four times as many | 4x | What averaging buys |
| What a standard deviation below one count means | you are at the ADC resolution floor | resolution floor | The limits |
| Correct fix when the supply is 4.83 V but the code assumes 5.00 V | measure it and put the real value in the code | calibration | The limits |
| Histogram with two separate peaks suggests what fault? | the reading is flipping between two states | a loose connection | Outliers and shape |
| Histogram with one wide peak suggests what? | real interference, so check grounding | interference | Outliers and shape |

# Cards: Datasheet Literacy :: Datasheet 1b · Part lookups

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Series resistor for a 2.0 V LED at 20 mA from 5 V | 150 ohms | 150 | Looking parts up |
| MOSFET spec that tells you whether 5 V will switch it properly | R_DS(on) at V_GS = 4.5 V | Rds(on) at 4.5V | Conditions |
| Datasheet graph that matters most for an LED | forward current versus forward voltage | If vs Vf | Looking parts up |
| Collector current limit of a 2N3904 | 200 mA | 200 | Looking parts up |
| Power a 7805 dissipates dropping 12 V to 5 V at 500 mA | 3.5 W | 3.5 | Looking parts up |

# Cards: Git Basics :: Git 1b · Branches, remotes & undo

| Front | Back | Also accepted | Module |
| ------- | ------ | --------------- | --- |
| Command that deletes a merged branch | git branch -d name |  | Branches |
| Command that shows what changed in one commit | git show COMMIT | git show | The daily loop |
| Command that fixes the most recent commit message | git commit --amend -m "message" | git commit --amend | Undoing |
| Which undo commands must never touch pushed commits | amend and reset | git commit --amend, git reset | Undoing |
| Three marker lines that appear in a merge conflict | <<<<<<< ======= >>>>>>> | the conflict markers | Branches |
| How you resolve a conflict once the markers appear | edit the file, delete the markers, add and commit | edit, add, commit | Branches |
| Style convention for a commit message summary line | short and imperative | imperative mood | The daily loop |

# Split: C++ 2 — Types & operators
1-10 || C++ 2a · Sizes & types
11-22 || C++ 2b · Constants & operators

# Split: C++ 4 — Arrays, strings & vectors
1-11 || C++ 4a · Arrays & vectors
12-21 || C++ 4b · Strings & char buffers

# Split: C++ 7 — Arduino pins, timing & serial
1-11 || C++ 7a · Pins & inputs
12-24 || C++ 7b · PWM, Serial & timing

# Split: C++ 8 — Libraries, buses & interrupts
1-10 || C++ 8a · Libraries & buses
11-21 || C++ 8b · Interrupts & project shape

Cards added so that every teaching module has a check (written from each module's own sections)

# Cards: Python 1 — Variables, Types & Operators :: Python 1b · Types & keywords

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| In Python, assignment attaches what to a value? | a label | label, the label, a name, the name | Names and values |
| After a = 24 and b = a, what does id(a) == id(b) give? | True |  | Names and values |
| What type does value hold after value = 42 and then value = "forty-two"? | str | string, a str, a string | Names and values |

# Cards: Python 1 — Variables, Types & Operators :: Python 1c · Conversion & style

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Which error does writing true instead of True raise? | NameError | NameError: name 'true' is not defined | Putting it together |
| After naming a variable list, which error does calling list() raise? | TypeError | TypeError: 'list' object is not callable | Putting it together |
| Write the f-string that prints current, held in amps, as milliamps to 2 decimals followed by mA | f"{current * 1000:.2f} mA" | f"Current: {current * 1000:.2f} mA" | Putting it together |

# Cards: Python 2 — Strings & f-strings :: Python 2b · Methods & f-strings

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| What does ".".join(p[0].upper() for p in ["ada", "LOVELACE"]) + "." give? | A.L. | "A.L." | Putting it together |
| Input may have double spaces between words. Which split call handles it? | split() | .split(), s.split(), split() with no argument | Putting it together |
| Which find() result is a mistake to treat as falsy? | -1 |  | Putting it together |

# Cards: Python 3 — Conditionals & Loops :: Python 3b · Loops & control flow

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| What does nesting one loop inside another do to the iteration counts? | multiplies them | multiply, multiplies, they multiply | Nesting and patterns |
| Where do you initialize an accumulator? | outside the loop | outside, before the loop | Nesting and patterns |
| What do you seed a maximum tracker with, instead of 0? | the first element | first element, the first item, first item, readings[0] | Nesting and patterns |
| Removing from readings while looping over it skips items. Write the expression for a copy to loop over instead. | readings[:] | readings.copy(), list(readings) | Pitfalls |
| Inside for i in range(len(items) + 1), which error does items[i] raise on the last pass? | IndexError |  | Pitfalls |
| How many times does the body of for i in range(5, 1) run? | zero | 0, never, none | Pitfalls |
| Which loop shape collects input until the user types done? | a sentinel while loop | sentinel while loop, a sentinel loop, sentinel loop, while True | Putting it together |
| Which ordering of a threshold chain is a common mistake? | least restrictive to most | least restrictive first, least to most restrictive | Putting it together |
| An infinite while loop comes from never updating which variable? | the condition variable | condition variable | Putting it together |

# Cards: Python 5 — Lists, Tuples, Dicts & Sets :: Python 5b · Dicts & sets

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Which structure suits a fixed (name, value) pair? | a tuple | tuple, tuples | Putting it together |
| Write the setdefault line that appends value to name's list in the dict grouped | grouped.setdefault(name, []).append(value) |  | Putting it together |
| Write the expression for the names in set expected that are missing from set all_names | expected - all_names | expected.difference(all_names) | Putting it together |

# Cards: Python 6 — Files & Exceptions :: Python 6b · Exceptions

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| When should you check first instead of using try? | when the check is cheap | if the check is cheap, when checking is cheap, if you can cheaply check first | When not to |
| Write the expression that reads component["power"] with a default of 0.25, without try | component.get("power", 0.25) |  | When not to |
| Name the two cases where try is right even though you could check first | When the check would be as expensive as the operation, or when a race is possible |  | When not to |
| After reading the header line, which start value makes enumerate(f) give real line numbers? | 2 | start=2, two | Putting it together |
| Why should a reader report bad rows instead of dropping them silently? | Silent data loss is worse than a crash, because a crash tells you something happened. |  | Putting it together |
| What do you get from reading a file a second time without reopening it? | nothing | nothing at all, an empty string | Putting it together |

# Cards: Python 8 — NumPy & Matplotlib :: Python 8a · NumPy arrays

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Which operator combines conditions in a NumPy mask, in place of and? | & | ampersand | Putting it together |
| Calling show() before which call leaves you saving a blank image? | savefig() | savefig, plt.savefig(), plt.savefig | Putting it together |
| Why seed the random generator in an analysis you will show to someone? | so the results are reproducible | so results are reproducible, reproducibility, reproducible results, to make results reproducible | Putting it together |

# Cards: Electricity Fundamentals :: Electricity 1c · Components & measurement

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Series resistor for a green LED (2.1 V, 15 mA) on a 12 V rail, nearest E12 | 680 ohms | 680, 680 Ω, 680 ohm | Putting it together |
| Run time of a 500 mAh battery supplying 65.5 mA | 7.6 hours | 7.6, 7.6 h, about 7.6 hours | Putting it together |
| How does a design fail when it needs more current than its source can deliver? | It browns out, resets, and behaves like a software bug. |  | Putting it together |

# Cards: Electricity II — AC, Reactance & Power :: Electricity 2c · Power & conversion

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Peak voltage from a 9 V RMS secondary after the two bridge diode drops | 11.3 V | 11.3, about 11.3 V, 11.3 V peak | Worked design |
| Minimum input voltage a 7805 needs, roughly | about 7 V | 7 V, 7, at least 7 V | Worked design |
| Name three fixes for a TO-220 7805 that would dissipate nearly 2 W | A heatsink, or a lower secondary voltage, or a switching regulator |  | Worked design |

# Cards: Digital Logic Vocabulary :: Digital 1a · Number systems

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| What is the payoff of encoding everything in two states? | noise immunity | immunity to noise | Why binary |
| Name for the gap between the high and low logic thresholds | the noise margin | noise margin | Why binary |
| A typical 3.3 V logic family reads high above what voltage, and low below what? | 2.0 V and 0.8 V | 2 V and 0.8 V, about 2.0 V and 0.8 V, 2.0 and 0.8, 2 and 0.8 | Why binary |
