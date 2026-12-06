# Study Material — Circuit Design (lessons 1 and 2: LTspice)

Circuit Design is split across circuit_design_material.md (LTspice 1–2, LTspice)
and circuit_design_material_2.md (Fusion 1–3, Fusion Electronics). Each file
pairs its lessons one-to-one with the decks in its Part 2. Module maps and
questions are in structure_design.md. See AUTHORING.md.

Scope: enough to simulate, lay out and order the boards for your own projects,
nothing beyond that. Menu names and keyboard shortcuts move between versions of
both tools, so the lessons lean on things that do not change: SPICE directives
typed on the schematic, and the command names you can type in Fusion.


# PART 1 — LESSONS


---


## Design 1 — LTspice: Simulate Before You Build

*Lesson version 1*

!! FULL LESSON. Covers what a simulator is for, drawing a schematic in LTspice, SPICE values and the "M means milli" trap, the operating point, a first transient run, probing voltages, currents and power, and reading the results honestly. Pairs with the "LTspice 1" deck. Budget about 1.5 hours. Assumes Electricity 1.

A simulator lets you try a circuit before you buy a part or heat up a soldering iron. You can see every voltage, every current and every watt of heat, and change a resistor in two seconds. LTspice is free from Analog Devices, runs on Windows and macOS, and is the most widely used SPICE simulator for exactly this kind of work.

It does not replace building. A simulation is only as good as its models, and it cannot see a wire you put in the wrong breadboard row. Use it to check a design and to see what you cannot easily measure, then build the circuit and compare.

## 1. What simulation is for

Four jobs, all of them about catching a problem while it is still free to fix:

- **Checking a calculation.** Does the divider really give 3.3 V once the load is connected? (Electricity 1, Kirchhoff and dividers.)
- **Seeing the invisible.** The current into a capacitor at switch-on, or the voltage spike when a relay turns off, is hard to catch on a meter and obvious in a plot.
- **Checking heat.** The power in every resistor, diode and transistor, before anything gets hot.
- **Trying what-ifs.** Change a value, run again, compare. Lesson 2 tries a whole range of values in one run.

## 2. The two windows

Download LTspice from analog.com. It opens with a schematic editor, where you draw the circuit; when you run a simulation, a waveform viewer opens above or beside it, where you plot results.

!! LTspice 24 changed the keyboard shortcuts. Older versions and most tutorials use F2 for a component, F3 for a wire and F4 for a net label; LTspice 24 uses letters (P, W and N). The Help menu lists the shortcuts for your version, and the legacy keys can be switched back on in Settings. The toolbar buttons do the same jobs in every version.

## 3. Drawing a schematic

The parts you use most each have their own key or toolbar button: resistor, capacitor, inductor, diode, voltage source and ground (R, C, L, D, V and G in LTspice 24). Anything else comes from the component picker, which has a search box.

- Press Ctrl+R while placing a part to rotate it, Ctrl+E to mirror it.
- Draw wires from pin to pin. A dot appears where three or more wires meet; a wire crossing another without a dot is **not** connected.
- Right-click a part to set its value.

**Every circuit needs a ground symbol.** SPICE measures every voltage against ground, which it calls node 0. A circuit with no ground has no reference, and the simulation fails.

**Name the nets you care about.** A net label (N, or F4 in older versions) names a wire, such as `out` or `vcc`. Plots then read `V(out)` instead of `V(n003)`, and two wires carrying the same label are connected even with no wire drawn between them.

## 4. Values and the SPICE suffixes

@@@
suffix   means     example
p        10^-12    22p   = 22 pF
n        10^-9     100n  = 100 nF
u        10^-6     10u   = 10 µF
m        10^-3     2.2m  = 2.2 mA or 2.2 mH
k        10^3      4.7k  = 4.7 kΩ
Meg      10^6      1Meg  = 1 MΩ
@@@

SPICE ignores case, so the letter M can only mean one thing, and it means **milli**.

!! 1M is 0.001, not a million. A 1 MΩ resistor typed as `1M` is a one-milliohm short, and the simulation runs happily with it. Always write `1Meg`.

Letters after a suffix are ignored, so `10u`, `10uF` and `10µF` are the same. A unit on its own can be misread as a suffix, though: `1F` is one femtofarad. Write values as a number and a suffix and nothing else.

## 5. The operating point

The simplest analysis is the DC operating point: every node voltage and branch current with the circuit settled, capacitors treated as open circuits and inductors as plain wire.

You tell LTspice what to run with a **SPICE directive**, a line of text placed on the schematic. Use the `.op` toolbar button (or Edit > SPICE Directive), type the directive, and click to place it:

@@@
.op
@@@

Then press Run. LTspice lists every node voltage and every current in a text window, and hovering over a wire shows its voltage at the bottom of the screen.

### Worked example: the loaded divider

Draw a 5 V source, R1 = 10k from the source to a net labelled `out`, and R2 = 4.7k from `out` to ground.

@@@ math
unloaded:  V_out = 5 x 4.7k / (10k + 4.7k) = 1.60 V
@@@

Run `.op` and check that LTspice agrees. Now add a 10k load from `out` to ground and run again. R2 in parallel with the load is 3.2k, and V(out) falls to about 1.21 V. Simulation is fastest at exactly this: telling you whether the effect you ignored on paper matters.

## 6. A first transient run

A transient analysis runs the circuit through time, starting at t = 0:

@@@
.tran 100m
@@@

That simulates 100 ms. To see something change, the source needs to change. Right-click the voltage source and give it a PULSE, or type the function straight in as its value:

@@@
PULSE(V1 V2 Tdelay Trise Tfall Ton Tperiod)
PULSE(0 5 1m 1u 1u 50m 100m)     0 V to 5 V at 1 ms, held for 50 ms, repeating every 100 ms
@@@

### Worked example: RC charging

R = 10k in series with C = 1µ to ground, driven by that pulse. The time constant is τ = RC = 10 ms, so the capacitor should reach about 63% of 5 V, which is 3.16 V, 10 ms after the step (at t = 11 ms), and be essentially full after 5τ = 50 ms. When the pulse drops back to 0 V, the same curve runs downwards. Plot the capacitor's voltage and check both numbers.

## 7. Probing voltages, currents and power

After a run, the schematic becomes a probe:

- **Click a wire** to plot its voltage against ground.
- **Click a part** to plot the current through it. The direction counted as positive is shown by an arrow.
- **Alt+click a part** to plot the power it dissipates, in watts.
- **Click one wire and drag to another** to plot the voltage between them.

In the waveform viewer, **Ctrl+click a trace's name** to get its average and RMS over the time on screen. Clicking a trace's name attaches a cursor, which reads off exact values.

!! Alt+click every part once in a new design. It is the quickest way to find the resistor that is about to burn.

## 8. Reading results honestly

**Compare with a hand calculation.** If LTspice and your arithmetic disagree, one of them is wrong; find out which before believing either.

**Remember what is ideal.** A plain voltage source has no internal resistance and wires have none at all. A real battery sags under load: give the source a series resistance (right-click it), such as 1.5 Ω for a 9 V battery, and watch the difference.

**Remember tolerance.** A real 10k resistor might be 9.5k or 10.5k. If a design only works at exactly the nominal values, it will not work on the bench. Lesson 2 shows how to try the extremes in one run.

**Read errors as clues.** A "singular matrix" error almost always means a node with no DC path to ground: a missing ground symbol, a floating input, or a node joined only through capacitors.

## 9. Common mistakes, with the actual error text

- No ground symbol: the run fails with a `singular matrix` error naming a node.
- `1M` for a megohm: no error at all, and a short where you wanted a megohm.
- Pressing Run with no analysis directive: LTspice opens the analysis dialog and asks what to run.
- A wire that crosses a pin without ending on it: no connection, and no dot. Zoom in and check every junction.
- Probing before the run finishes, or after editing the schematic: run again; plots always show the last run.

## 10. Practice

1. Why does every LTspice schematic need a ground symbol?
2. What value do you type for 1 MΩ, and what goes wrong with `1M`?
3. What does the `.op` analysis do with capacitors and inductors?
4. Write the directive that simulates 25 ms.
5. Write a PULSE that steps from 0 V to 3.3 V after 2 ms and stays there for the whole run.
6. How do you plot the power in a resistor after a run?
7. An RC circuit has R = 4.7k and C = 10 µF. When does it reach about 63% of its final voltage?
8. A run fails with a singular matrix error. What do you look for first?

## 11. Answers

1. SPICE measures every voltage against ground, node 0; with no ground there is no reference and the run fails.
2. `1Meg`. `1M` means 1 milli, so the part becomes one milliohm.
3. Treats capacitors as open circuits and inductors as wire.
4. `.tran 25m`
5. `PULSE(0 3.3 2m 1u 1u 1 2)`: any Ton longer than the run works, and the period just has to be longer than Ton.
6. Alt+click the resistor.
7. After one time constant: τ = 4.7k × 10 µF = 47 ms.
8. A node with no DC path to ground: a missing ground symbol, a floating input, or a node joined only through capacitors.

## 12. Before moving on

[] I can draw a schematic with parts, wires, a ground and labelled nets
[] I write values with SPICE suffixes and use Meg for a million
[] I can run .op and read every node voltage
[] I can run .tran with a PULSE source and read a charging curve
[] I can plot a voltage, a current and a power after a run
[] I compare every result with a hand calculation
[] I know what a singular matrix error usually means

## 13. Programs to build

++ Simulate the loaded divider from section 5 and confirm V(out) with and without the 10k load against your Electricity 1 hand calculation.
++ Simulate RC charging with R = 10k and C = 1 µF, and measure with a cursor the time to reach 3.16 V.
++ Put a diode in series with 1k across 5 V (place a D, right-click it, choose Pick New Diode and pick the 1N4148), run .op, and read the diode's forward voltage. Then change the resistor to 220 Ω and see how little the diode's voltage moves.
++ Alt+click every part of the divider and find which resistor dissipates the most power; check it with $P = V^2/R$.


---


## Design 2 — LTspice: Sweeps, Filters & Power Checks

*Lesson version 1*

!! FULL LESSON. Covers parameters and .step for trying many values in one run, DC sweeps, AC analysis and the frequency response of an RC filter, simulating PWM and its average, checking a transistor switch and why inductive loads need a flyback diode, measuring with .meas, checking a supply's ripple, and using a manufacturer's model. Pairs with the "LTspice 2" deck. Budget about 2 hours. Do LTspice 1 first; Electricity 2 covers the theory.

Lesson 1 ran one circuit at a time. This lesson answers the questions projects actually raise: which resistor value works best, does the filter really cut off where you calculated, is the transistor fully on, what happens when the relay switches off, and how much ripple and heat does the supply have. Each one is a few lines of SPICE directives.

## 1. Parameters and .step

Give a part a value in braces, define it with `.param`, and `.step` will run the whole simulation once per value:

@@@
R2 value:  {R}
.step param R 1k 10k 1k          from 1k to 10k in steps of 1k
.step param R list 1k 4.7k 22k   or, instead, just these three values
.param R=10k                     one fixed value, for when you are not stepping
@@@

Use one of the two `.step` lines, not both: a parameter can only be stepped once. `.step` defines the parameter itself, so `.param` is only needed when you want a single value; switch the `.step` line to a comment (right-click it) to go back to that. Every step's trace appears in the same plot, so you can see at a glance which value works. The waveform window's right-click menu has a **Select Steps** option when you only want to see some of them.

### Worked example: does tolerance matter?

A divider from 5 V, with Rtop = 10k and Rbot = 15k, gives exactly 3.0 V. The design needs 2.9 to 3.1 V. Do ±5% resistors keep it inside that window?

@@@
top resistor value:     {Rtop}
bottom resistor value:  {Rbot}
.step param Rtop list 9.5k 10k 10.5k
.step param Rbot list 14.25k 15k 15.75k     two different parameters: all nine combinations run
@@@

Stepping either resistor alone looks fine (2.94 V to 3.06 V for Rtop). The worst cases come when both are off in opposite directions: 2.88 V with Rtop high and Rbot low, 3.12 V the other way round. Both miss the window. With 1% resistors the same run gives 2.98 to 3.02 V, so the fix is to buy better resistors, and the simulation tells you before you build.

## 2. DC sweeps

A DC sweep moves a source's voltage step by step and records the circuit at each one, which draws a characteristic curve:

@@@
.dc V1 0 5 0.01          sweep source V1 from 0 to 5 V in 10 mV steps
@@@

Put a 1N4148 straight across V1, sweep V1 from 0 to 1 V, and plot the diode's current: that is its I-V curve, with the knee near 0.6 V (Semiconductors 1). Plot a transistor switch's output against its input and you see exactly where it turns on.

## 3. AC analysis and filters

AC analysis asks a different question from a transient run: not "what happens over time", but "how does the circuit respond at each frequency". It is how you check a filter.

Two steps. Give the source an AC amplitude (right-click it and set AC Amplitude to 1, so its value line shows `AC 1`), then add:

@@@
.ac dec 100 10 100k      100 points per decade, from 10 Hz to 100 kHz
@@@

Plot the output and LTspice draws a Bode plot: magnitude in dB as a solid line, phase as a dashed line.

### Worked example: an RC low-pass

R = 10k and C = 15n:

@@@ math
f_c = 1 / (2 x pi x 10k x 15n) = 1061 Hz
@@@

Put a cursor on the trace and move it to where the magnitude is −3 dB. It should sit at about 1.06 kHz, with the phase at −45°, which is the signature of the cutoff (Electricity 2, Filters).

!! AC analysis is linear: it shows the shape of the response, not whether a signal clips or a part overloads. Check those with a transient run.

## 4. PWM in simulation

A PULSE source makes a perfectly good PWM signal:

@@@
PULSE(0 5 0 10n 10n 250u 1m)     1 kHz, on for 250 µs of every 1 ms: 25% duty
@@@

Feed it through an RC low-pass and the output settles near the average, 25% of 5 V = 1.25 V, with ripple on top. Ctrl+click the trace's name to read the exact average. This is how you check an RC filter that turns an Arduino's PWM into a steady voltage (C++ 7).

## 5. Checking a switch, and the flyback diode

A low-side NPN switch, sized as in Bench 1: a 5 V pulse (standing in for an Arduino pin) drives the base of a 2N3904 through 1k, and the collector switches a 100 Ω load from 5 V.

@@@ math
load current:  I_C ≈ 5 V / 100 Ω = 50 mA
least base current:  I_B ≥ I_C / h_FE = 50 mA / 60 ≈ 0.8 mA     the 2N3904 datasheet gives h_FE of at least 60 at 50 mA
base current:  I_B ≈ (5 − 0.7) / 1k = 4.3 mA     about five times the least, so it saturates
@@@

Run a transient and probe the collector. When the base is driven it should sit near 0.1 to 0.2 V: the transistor is fully on. Alt+click the transistor to see how little power it dissipates when saturated, and how much more it would if the base current were too small.

For a MOSFET, place the `nmos` symbol, right-click it, and use **Pick New MOSFET** to choose a real part from LTspice's list. Check that the drain really falls close to 0 V with the gate at your logic voltage; a MOSFET that needs 10 V on its gate will barely turn on at 5 V.

### Worked example: switching a relay coil

Model a relay coil as 10 mH in series with 100 Ω and switch it with the same transistor. When the transistor turns off, the inductor keeps the current flowing for an instant, and the collector voltage spikes to tens or even hundreds of volts, far beyond what the transistor can survive.

Add a 1N4148 across the coil, cathode to the supply. Run again: the spike is clamped to about 0.7 V above the supply. That diode, the **flyback diode**, belongs across every relay, solenoid and motor you switch.

## 6. Measuring with .meas

Instead of reading values off a plot by hand, `.meas` computes them for you on every run:

@@@
.meas TRAN vavg AVG V(out) FROM 10m TO 20m      average over a window
.meas TRAN vpk  MAX V(out)                      the highest value
.meas AC   fc   WHEN mag(V(out))=0.707          the cutoff frequency, with an AC 1 source
@@@

The results appear in the **SPICE Error Log**, which the View menu opens. Combined with `.step`, you get one result per step, and right-clicking the log offers to plot them: the ripple against capacitor size, say, on one graph.

## 7. Checking a power supply

The supply from Electricity 2's worked design: a 9 V RMS transformer secondary, a bridge rectifier, a smoothing capacitor, and a 300 mA load.

@@@
source:  SINE(0 12.7 60)       12.7 V peak at 60 Hz (9 V RMS)
diodes:  four D symbols in a bridge, with a rectifier model chosen via Pick New Diode
C:       3300u
load:    a 36 Ω resistor        about 300 mA at roughly 11 V
.tran 200m
@@@

The ground symbol goes on the negative output. The source then has no direct connection to ground; LTspice usually copes, but if it reports a floating node, add a 1Meg resistor from one side of the source to ground. It changes nothing else.

Measure the ripple, the gap between the peaks and the troughs of the output, once it has settled after the first few cycles. The hand estimate:

@@@ math
V_ripple ≈ I / (f_ripple x C) = 0.3 / (120 x 0.0033) ≈ 0.76 V
@@@

If you put a linear regulator after it, the heat is the same as on paper: P = (V_in − V_out) × I. LTspice ships models for Analog Devices' own regulators; Alt+click one to read its dissipation directly.

## 8. Using a manufacturer's model

Many datasheets and product pages offer a SPICE model: a text file ending in .lib, .mod, .cir or .txt. Save it next to your schematic and add a directive:

@@@
.include mypart.lib
@@@

For a simple diode or transistor, the file holds a `.model` line. Place the generic symbol (D, npn, nmos) and set its value to the model's name.

For anything more complex, the file holds a `.subckt` with a pin list. Open the file in LTspice, right-click the `.subckt` line, and choose **Create Symbol**: LTspice builds a symbol whose pins match the model.

!! Check the model against the datasheet before trusting it. Simulate one figure from the datasheet, such as the forward voltage at a given current, and make sure they agree.

## 9. Common mistakes, with the actual error text

- An AC plot that is a flat line at 0: the source has no AC amplitude. Set it to `AC 1`.
- `.step` that seems to do nothing: the part's value was typed as `R` instead of `{R}`, so it never uses the parameter.
- A run that crawls or stops with `Time step too small`: the simulator cannot converge, usually because of an unrealistically ideal circuit. Give sources a small series resistance and pulses a finite rise time.
- A `.meas` result that never appears: open the SPICE Error Log, and check the trace name matches exactly, such as `V(out)`.
- A huge spike when a coil switches off: that is real, not a simulation glitch. Add the flyback diode.

## 10. Practice

1. Write the lines that make R2's value a parameter called R, defaulting to 10k, and step it through 1k, 4.7k and 22k.
2. Write the directive that sweeps source V1 from 0 to 3.3 V in 10 mV steps.
3. What must the source have before AC analysis shows anything?
4. Write the AC directive for 100 points per decade from 10 Hz to 1 MHz.
5. Where should an RC low-pass with R = 4.7k and C = 33n cut off, and what phase will you read there?
6. Write a PULSE for 500 Hz PWM at 40% duty between 0 and 5 V.
7. Why does the collector of a relay driver spike when the transistor turns off, and what fixes it?
8. Where do .meas results appear?

## 11. Answers

1. Set R2's value to `{R}`, then `.param R=10k` and `.step param R list 1k 4.7k 22k`.
2. `.dc V1 0 3.3 0.01`
3. An AC amplitude: `AC 1` on its value line.
4. `.ac dec 100 10 1Meg`. 1M would mean 1 millihertz.
5. $f_c = 1 / (2π × 4.7k × 33n) ≈ 1026 Hz$, with the phase at −45°.
6. `PULSE(0 5 0 10n 10n 800u 2m)`: the period is 2 ms, and 40% of it is 800 µs.
7. The coil's inductance keeps current flowing when the switch opens, so the voltage rises until something conducts. A flyback diode across the coil gives that current a path and clamps the spike.
8. In the SPICE Error Log.

## 12. Before moving on

[] I can step a parameter through a range or a list of values
[] I can check a design at the ends of its tolerance range
[] I can run a DC sweep and read a characteristic curve
[] I can run an AC analysis and read a filter's cutoff off the Bode plot
[] I can simulate PWM and read its average
[] I check that switches saturate, and I put a flyback diode across every coil
[] I can measure results with .meas and find them in the SPICE Error Log
[] I can include a manufacturer's model and check it against the datasheet

## 13. Programs to build

++ Step the load of the loaded divider through 1k, 10k and 100k in one run, and plot V(out) for all three.
++ Build the RC low-pass from section 3, run the AC analysis, and confirm the −3 dB point and −45° phase with a cursor and with a .meas line.
++ Filter a 1 kHz, 25% PWM signal with R = 10k and C = 1 µF, read the average, then step C through 100n, 1µ and 10µ and compare the ripple.
++ Simulate the relay driver from section 5 with and without the flyback diode, and write down the peak collector voltage of each.
++ Simulate the supply from section 7 and step the smoothing capacitor through 1000µ, 2200µ and 3300µ, measuring the ripple of each with .meas.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: Design 1 — LTspice basics

Drawing a schematic, SPICE values, the operating point, transients, probing and honest results.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Which node does SPICE measure every voltage against? | Ground, node 0 | ground, node 0, 0 | Drawing a schematic |
| Part every LTspice schematic must include | A ground symbol | ground, ground symbol | Drawing a schematic |
| What does a net label do? | Names a wire; wires with the same label are connected |  | Drawing a schematic |
| Do two crossing wires with no dot connect? | No | no | Drawing a schematic |
| SPICE suffix for 10^6 | Meg | meg, MEG | Values and suffixes |
| What does 1M mean in SPICE? | One milli, 0.001 | milli, 0.001, 1 milli | Values and suffixes |
| Write 100 nanofarads as a SPICE value | 100n | 100nF | Values and suffixes |
| What is 1F in SPICE? | One femtofarad | femto, 1 femtofarad, 1e-15 | Values and suffixes |
| Directive for the DC operating point | .op | op | The operating point |
| What does .op do with capacitors and inductors? | Treats capacitors as open circuits and inductors as wire |  | The operating point |
| Directive that simulates 10 ms from t = 0 | .tran 10m | .tran 10ms | A first transient |
| Source function for a step or a square wave | PULSE | PULSE() | A first transient |
| How long until an RC circuit reaches about 63% of its final value? | One time constant, τ = RC | one time constant, a time constant, one tau, tau, RC, τ | A first transient |
| What does clicking a wire after a run plot? | Its voltage | voltage, the node voltage | Probing |
| Mouse action that plots a part's power dissipation | Alt+click the part | alt-click, alt click, alt+click | Probing |
| Get a trace's average and RMS over the time on screen | Ctrl+click its name | ctrl-click the trace name, ctrl click, ctrl+click | Probing |
| What usually causes a singular matrix error? | A node with no DC path to ground |  | Reading results honestly |
| Why give an ideal battery source a series resistance? | Real batteries have internal resistance and sag under load |  | Reading results honestly |


---


## Deck: Design 2 — LTspice sweeps & checks

Stepping values, DC and AC sweeps, PWM, switches and flyback diodes, .meas, supplies and vendor models.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| How do you make a part's value a parameter called R? | {R} | braces, {R} in braces | Steps and sweeps |
| Directive that gives a parameter one fixed value | .param | .param R=10k | Steps and sweeps |
| Directive that tries R = 1k to 10k in 1k steps | .step param R 1k 10k 1k |  | Steps and sweeps |
| Directive that sweeps V1 from 0 to 5 V in 10 mV steps | .dc V1 0 5 0.01 | .dc V1 0 5 10m | Steps and sweeps |
| What must a source have for AC analysis to show anything? | An AC amplitude | AC 1, an AC amplitude of 1 | AC analysis |
| Directive for an AC sweep, 100 points per decade, 10 Hz to 100 kHz | .ac dec 100 10 100k |  | AC analysis |
| How does LTspice draw phase on an AC plot? | As a dashed line | dashed, dashed line | AC analysis |
| Phase of an RC low-pass at its cutoff frequency | -45 degrees | −45°, -45°, -45, −45, −45 degrees | AC analysis |
| In PULSE(V1 V2 Td Tr Tf Ton Tper), what is Tper? | The period | period | PWM and switches |
| Average of 5 V PWM at 25% duty | 1.25 V | 1.25, 1.25V | PWM and switches |
| What happens when a coil is switched off with no diode? | Its voltage spikes to tens or hundreds of volts | a voltage spike, spike | PWM and switches |
| Part across a relay coil that clamps its switch-off spike | A flyback diode | flyback diode, diode, a diode | PWM and switches |
| Right-click option that lists real MOSFETs for the nmos symbol | Pick New MOSFET |  | PWM and switches |
| Where do .meas results appear? | In the SPICE Error Log | SPICE error log, the error log | Measuring with .meas |
| .meas keyword that finds the highest value of a trace | MAX | max | Measuring with .meas |
| What do .meas and .step give you together? | One result per step, which the error log can plot |  | Measuring with .meas |
| Source function for 12.7 V peak at 60 Hz | SINE(0 12.7 60) | SINE(0 12.7 60Hz) | Checking a power supply |
| Ripple frequency of a full-wave rectifier on 60 Hz mains | 120 Hz | 120, 120Hz | Checking a power supply |
| Ripple for 300 mA at 120 Hz with 3300 µF | About 0.76 V | 0.76 V, 0.76V, 0.76, 0.75 V | Checking a power supply |
| Directive that loads a manufacturer's model file | .include | .inc, .lib | Models and convergence |
| LTspice command that builds a symbol from a .subckt line | Create Symbol |  | Models and convergence |
| Error that usually means the simulator cannot converge | Time step too small | time step too small | Models and convergence |
