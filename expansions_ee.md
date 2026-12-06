# Expansion sections — Electricity and Digital Logic

Appended to the matching lesson. Worked procedures, arithmetic drills, and bench reality
that the original units assumed you would pick up somewhere else.


# For: Electricity 1 — Fundamentals

## Working in milli, micro and kilo

Most wrong answers in this subject are not physics errors. They are factor-of-1000 errors.

The fix is to stop converting to base units and back. Learn the three combinations that appear constantly and use them directly.

@@@
volts = milliamps x kilohms         5 V  = 22.7 mA x 0.22 kΩ
milliamps = volts / kilohms         22.7 mA = 5 V / 0.22 kΩ
milliwatts = volts x milliamps      113 mW = 5 V x 22.7 mA
@@@

!! mA x kΩ = V is the single most useful identity on a breadboard. Almost every current you deal with is in milliamps and almost every resistor is in kilohms, so the prefixes cancel and you can work in the numbers written on the parts.

The same trick in microfarads:

@@@
microseconds = kilohms x nanofarads
milliseconds = kilohms x microfarads       10 kΩ x 10 µF = 100 ms
@@@

### Drill until it is automatic

@@@
4.7 kΩ across 9 V            ->  9 / 4.7      = 1.91 mA
2.2 mA through 1.5 kΩ        ->  2.2 x 1.5    = 3.3 V
12 V at 250 mA               ->  12 x 250     = 3000 mW = 3 W
100 kΩ with 100 nF           ->  100 x 100    = 10,000 µs = 10 ms
@@@

Note the case trap once more: `m` is milli, `M` is mega, `µ` is micro. A 1M resistor and a 1m resistor differ by a factor of a billion, and only one of them exists in your kit.

## Reading a schematic

A schematic is not a picture of your board. It is a map of connections, drawn for legibility, and the physical layout is deliberately ignored.

Four conventions carry almost all of it:

@@@
A line              a perfect wire, zero resistance
A dot on a crossing junction — these wires connect
No dot              the wires cross without touching
Ground symbol       every ground symbol is the same node
@@@

The ground convention is the one that confuses beginners. Six ground symbols scattered around a page are **one node**, not six. Drawing it that way avoids a rat's nest of lines going back to one point.

### Reading order

Power at the top, ground at the bottom, signal flowing left to right. Almost every schematic follows this, and when one does not, it is usually worth redrawing before you try to understand it.

To trace a circuit, put your finger on the positive rail and walk forwards, asking at each component: what is the voltage here, and where can current go next? A junction splits the current. A series element passes all of it.

### Nodes

A node is any set of points connected by wire. Every point on one node has the same voltage, always. A breadboard row is a node. A wire is a node. Two things soldered together are a node.

Half of all debugging is discovering that two things you believed were one node are not, or that two things you believed were separate nodes are shorted. Continuity mode answers both questions in seconds.

## A method for any resistor network

Untangling a network is a procedure, not a flash of insight. Work from the inside out.

@@@
1. Label every node. Give each one a letter.
2. Find any two resistors that share BOTH nodes      -> parallel, combine them
3. Find any two resistors in a chain with nothing
   else joining at the middle node                   -> series, combine them
4. Redraw with the combined value. Repeat.
5. When one resistor is left, that is R_total.
   Use it to get the total current from the source.
6. Walk back outwards, using V = I x R at each step
   to recover the individual voltages and currents.
@@@

### Worked example

A 9 V supply feeds R1 = 1 kΩ in series with the parallel pair R2 = 2 kΩ and R3 = 3 kΩ.

@@@
Step 2   R2 || R3 = (2 x 3) / (2 + 3) = 1.2 kΩ
Step 3   R_total  = 1 + 1.2           = 2.2 kΩ
Step 5   I_total  = 9 / 2.2           = 4.09 mA
Step 6   V across R1   = 4.09 x 1     = 4.09 V
         V across pair = 9 - 4.09     = 4.91 V
         I through R2  = 4.91 / 2     = 2.45 mA
         I through R3  = 4.91 / 3     = 1.64 mA
Check    2.45 + 1.64 = 4.09 mA, which matches I_total.
@@@

That last line is not optional. Kirchhoff's current law gives you a free check on every network problem you will ever do, and it catches arithmetic slips immediately.

## Worked design: an LDR light sensor

This is the divider you are building, designed properly rather than guessed.

An LDR is a resistor that changes with light. A typical one measures roughly 1 kΩ in bright light and 100 kΩ in a dim room — check your own part, they vary enormously.

Put it in a divider with a fixed resistor R and read the middle with an ADC.

@@@
         5V
          |
         LDR
          |----> to analog input
          R
          |
         GND
@@@

@@@
V_out = 5 x R / (R_LDR + R)
@@@

### Choosing R

With R = 10 kΩ:

@@@
Bright   R_LDR = 1 kΩ     V_out = 5 x 10 / 11   = 4.55 V   -> 930 counts
Dim      R_LDR = 100 kΩ   V_out = 5 x 10 / 110  = 0.45 V   ->  93 counts
@@@

That is a swing of about 840 counts across the range — excellent. Now try R = 1 kΩ:

@@@
Bright   V_out = 5 x 1 / 2    = 2.50 V   -> 512 counts
Dim      V_out = 5 x 1 / 101  = 0.05 V   ->  10 counts
@@@

Still usable, but the dim end is crushed into the bottom few counts where the ADC noise lives.

!! The rule: pick the fixed resistor near the **geometric mean** of your sensor's two extremes. For 1 kΩ and 100 kΩ that is √(1 x 100) = 10 kΩ. This centres the useful swing and is the single decision that determines whether your sensor has resolution where you need it.

### Which way round

Swap the LDR and R and the output moves the other way — bright light gives a low reading. Neither is wrong. Pick one, write down which, and put a comment in the sketch, because you will forget by next week.

## Debugging a circuit that does nothing

Work in this order. It is fastest because each step rules out the largest remaining possibility.

@@@
1. Is power actually present?
   Measure the rail voltage AT THE BOARD, not at the supply.
2. Is ground actually connected?
   Continuity from your component's ground pin to the supply's ground.
3. Is the part in backwards?
   LEDs, electrolytic capacitors, diodes, transistors, ICs.
4. Are the breadboard rows what you think they are?
   Most boards split the power rails in the middle.
5. Measure voltage at each node, starting at the source.
   The first node that reads wrong is next to the fault.
6. Is anything hot?
   Heat means current is going somewhere you did not plan.
@@@

!! Step 5 is the whole technique. Walking the voltage from source towards load turns "it does not work" into "the voltage is correct here and wrong here", which is a specific, solvable problem.

Two failure modes to know by sight. A component that gets hot within seconds is passing far too much current — power down immediately. An LED that never lights, in a circuit where the voltage is right, is nearly always in backwards.

## Where the energy goes

Every milliamp you draw comes out of something, and it all ends as heat somewhere.

### Power budget worked

A project with an Arduino Nano at 20 mA, three LEDs at 15 mA each, and an LDR divider drawing 0.5 mA:

@@@
Nano        20 mA
LEDs   3 x  15 mA = 45 mA
Divider    0.5 mA
Total      65.5 mA
@@@

From a 9 V battery of 500 mAh:

@@@
Run time = 500 mAh / 65.5 mA = 7.6 hours
@@@

And the resistors are not innocent. Each LED resistor drops 9 - 2 = 7 V at 15 mA:

@@@
P = 7 V x 15 mA = 105 mW per resistor
@@@

That is under a quarter-watt part's rating, but three of them dissipate 315 mW as heat for nothing. This is why battery projects use a lower supply voltage or a switching regulator — dropping volts across a resistor is a choice to convert your battery into warmth.

### The check worth doing

Before powering a new design, add up the current and compare it against your source's limit. USB gives 500 mA, an Arduino's regulator perhaps 200 mA to external parts, a coin cell a few milliamps. A design that needs more than its source can deliver does not fail cleanly — it browns out, resets, and behaves like a software bug.


# For: Electricity 2 — AC, Reactance & Power

## Measuring phase on an oscilloscope

Phase is a number you can read directly off a scope, and it is the measurement that makes reactance feel real.

Put the input on channel 1 and the output on channel 2. Measure the horizontal gap between the two waveforms at the same point on each cycle — a zero crossing going upwards is easiest.

@@@
phase (degrees) = 360 x (Δt / T)

Δt = time between the two crossings
T  = period of one full cycle
@@@

### Worked example

A 1 kHz sine into an RC low-pass filter. The period is 1 ms. The output crosses zero 125 µs after the input.

@@@
phase = 360 x (125 µs / 1000 µs) = 45 degrees, output lagging
@@@

45 degrees of lag is the signature of being exactly at the cutoff frequency. Measure the amplitudes too and you should find the output at about 70.7% of the input, which is the other half of the same fact.

!! Two independent things tell you the same story at f_c: amplitude down to 0.707 and phase shifted 45 degrees. If your measurements disagree, one of your probes, your component values, or your frequency is not what you believe it is.

## Choosing an RC filter

A design procedure, with the arithmetic in the order you actually do it.

@@@
1. Decide what you are keeping and what you are removing.
2. Pick f_c between them — a decade away from each if you can.
3. Pick C first, from the practical range 1 nF to 10 µF.
4. Solve for R:   R = 1 / (2 π f_c C)
5. Round R to the nearest value you own, recompute f_c, and check it is still between your two frequencies.
@@@

### Worked example: smoothing a sensor signal

Your LDR reading is polluted by 50 Hz flicker from room lighting, and the signal you care about changes over seconds — well under 1 Hz.

@@@
Step 2   f_c = 5 Hz     (well above the signal, well below the flicker)
Step 3   C = 1 µF
Step 4   R = 1 / (2π x 5 x 1e-6) = 31,830 Ω
Step 5   Use 33 kΩ  ->  f_c = 1 / (2π x 33e3 x 1e-6) = 4.8 Hz
@@@

At 50 Hz that filter is a decade above cutoff, so the flicker is attenuated roughly 20 dB — a factor of ten in amplitude. The one-second signal passes essentially untouched.

### The trade you just made

Lower f_c means cleaner data and slower response. That filter's time constant is 33 ms, so a sudden light change takes about 165 ms to settle. For a light sensor, irrelevant. For a button, unacceptable. There is no free smoothing.

## Worked design: a smoothing capacitor

Rectify mains-derived AC and you get bumps, not DC. The capacitor fills the gaps between bumps, and the ripple left over is set by one formula.

@@@
ΔV = I x t / C

ΔV = ripple voltage, peak to peak
I  = load current
t  = time between refills
C  = capacitance
@@@

For a full-wave rectifier on a 60 Hz supply, the capacitor is refilled 120 times a second, so t = 8.3 ms.

### Worked

A 12 V supply delivering 100 mA, and you will accept 0.5 V of ripple:

@@@
C = I x t / ΔV = 0.1 x 0.0083 / 0.5 = 1660 µF
@@@

Use 2200 µF, the next standard value up. Check the voltage rating: peak voltage is what the capacitor sees, so a 12 V RMS transformer peaks at 17 V and a 25 V capacitor is the sensible choice.

!! Two ratings matter on an electrolytic and beginners check only one. Capacitance sets the ripple; **voltage rating** decides whether it survives. A capacitor run above its rating fails, sometimes loudly, and electrolytics are also polarised — backwards is a failure too.

Halving the ripple means doubling the capacitor. Getting to 0.05 V would need 16,600 µF, which is why real supplies follow the capacitor with a regulator instead: the capacitor does the cheap, coarse work and the regulator cleans up the rest.

## The decibel numbers worth memorising

You will meet decibels constantly and you almost never need a calculator, because six values cover most of it.

@@@
dB      voltage ratio    power ratio     what it means
-3      0.707            0.5             the cutoff frequency
-6      0.5              0.25            half the voltage
-20     0.1             0.01             one tenth
-40     0.01            0.0001           one hundredth
+6      2                4               double the voltage
+20     10             100               ten times
@@@

Two facts make the whole table portable. Decibels **add** when stages cascade, so two -20 dB stages give -40 dB. And a first-order filter rolls off at **-20 dB per decade**, meaning ten times past the cutoff gives one tenth the amplitude.

### Why 3 dB is the cutoff

At f_c the output voltage is 1/√2 = 0.707 of the input. Power goes as voltage squared, so the power is exactly half. The cutoff frequency is the half-power point, and -3 dB is just the decibel way of saying "half the power".

## PWM in practice

PWM fakes an analog level by switching fully on and fully off, fast. The average is what the load feels.

@@@
V_avg = duty x V_supply

duty = t_on / T
@@@

`analogWrite(128)` on an Arduino is roughly 50% duty, which averages about 2.5 V from a 5 V rail.

### Choosing the frequency

The rule is that the switching must be fast compared with whatever is smoothing it.

@@@
LED             > 100 Hz, or you see flicker; 500 Hz is comfortable
Small DC motor  it audibly whines below ~20 kHz; the motor's own
                inductance does the averaging
Analog output   f_pwm must be well above your RC filter's f_c,
                by at least a factor of 100
@@@

An Arduino's default PWM is about 490 Hz on most pins. To turn that into a real analog voltage, an RC filter with f_c around 5 Hz gives roughly a hundred-to-one ratio and acceptably small ripple.

!! PWM is efficient precisely because the switch is never half-on. A transistor that is fully off passes no current, and one that is fully on drops almost no voltage — either way, power is almost zero. A linear regulator doing the same job burns the difference as heat. That is the entire argument for switching.

## AC measurement mistakes

The bench lies to you in specific, repeatable ways. These are the ones that will cost you an afternoon.

**Your cheap multimeter is not true RMS.** Most budget meters assume a sine wave and apply a fixed correction. On a square wave or a PWM signal, the reading is simply wrong — often by 10% or more. True-RMS meters say so on the front.

**Scope probes ground one point only.** The probe's ground clip is connected to mains earth through the scope. Clipping it to anything that is not ground creates a short through the instrument. Never clip a scope ground to a live point in a mains circuit.

**Use the 10x setting.** A 10x probe loads the circuit ten times less and gives you ten times the bandwidth, at the cost of ten times less sensitivity. Remember to tell the scope which setting you are using, or every voltage it reports is off by ten.

**Meters have a bandwidth.** A handheld meter reading AC volts is typically accurate from 45 Hz to a few kHz. Feed it 100 kHz and the number is meaningless. Nothing warns you.

**Autoranging hides changes.** Watching a value drift while the meter jumps ranges is confusing. Lock the range manually when comparing readings.


# For: Digital Logic — Gates, Numbers & Sequential Circuits

## Number conversion, the fast way

Two tables and one habit make binary and hex arithmetic instant.

### The nibble table

Four bits is one hex digit. Memorise these sixteen rows and every conversion becomes lookup plus concatenation.

@@@
0000 0    0100 4    1000 8    1100 C
0001 1    0101 5    1001 9    1101 D
0010 2    0110 6    1010 A    1110 E
0011 3    0111 7    1011 B    1111 F
@@@

@@@
1011 0110  ->  B6        0xB6  ->  1011 0110
@@@

Group from the right, always. `110110` is `0011 0110` = 0x36, not `1101 1000`.

### Powers of two

@@@
2^0  1      2^5   32      2^10  1,024
2^1  2      2^6   64      2^12  4,096
2^2  4      2^7  128      2^16  65,536
2^3  8      2^8  256      2^20  1,048,576
2^4 16      2^9  512      2^32  4,294,967,296
@@@

These are not trivia. 2^10 ≈ 1000 is why a kilobyte is 1024 bytes; 2^16 is why old machines topped out at 64 KB; 2^32 is why 4 GB is a famous number; 2^10 = 1024 is the count range of your 10-bit ADC.

### Decimal to binary by subtraction

Faster than repeated division once you know the powers. Take 200:

@@@
128 fits    200 - 128 = 72     1
 64 fits     72 -  64 =  8     1
 32 no                         0
 16 no                         0
  8 fits      8 -   8 =  0     1
  4 no                         0
  2 no                         0
  1 no                         0
                    -> 11001000
@@@

Check: 128 + 64 + 8 = 200. The check costs three seconds and catches every slip.

## From a spec to gates, step by step

This is the core skill of combinational design, and it is entirely mechanical.

The spec: an alarm sounds when the system is **armed** and either a **door** or a **window** opens, unless the **override** key is turned.

@@@
1. Name the inputs.        A = armed, D = door, W = window, K = override
2. Write the truth table.  4 inputs -> 16 rows
3. Circle the output = 1 rows.
4. Write one AND term per circled row, then OR them.  (sum of products)
5. Simplify with a K-map or Boolean algebra.
6. Draw the gates.
@@@

Steps 4 and 5 for this spec:

@@@
Raw SOP        A·D·K' + A·W·K'  (plus the rows where both D and W are 1)
Factored       A · K' · (D + W)
@@@

Four inputs, three gates: an OR for the two sensors, an AND with armed, and an AND with the inverted override. Written as one line of Verilog:

@@@
assign alarm = armed & ~override & (door | window);
@@@

!! Notice what simplification bought. The raw sum of products needed six three-input ANDs and a wide OR. The factored version needs three gates. In a chip that difference is area, power, and delay — which is why the mechanical step of simplifying is worth doing even when the logic looks obvious.

## Timing budget arithmetic

The clock speed of any synchronous design is set by one inequality, and you can compute it by hand.

@@@
T_clk  >=  t_clk-to-q  +  t_logic  +  t_setup  +  t_skew
@@@

Every term is a delay on the longest path between two flip-flops.

### Worked example

@@@
t_clk-to-q   0.8 ns    flip-flop output settles after the edge
t_logic      4.5 ns    the slowest combinational path
t_setup      0.4 ns    data must be stable before the next edge
t_skew       0.2 ns    clock arrives late at the far flop
-------------------
T_clk min    5.9 ns    ->  f_max = 1 / 5.9 ns = 169 MHz
@@@

### What to do when it is too slow

Only the logic term is usually yours to fix, and there are three standard moves:

@@@
Shorten the path      simplify the logic or use a faster structure
                      (carry-lookahead instead of ripple-carry)
Pipeline it           cut the path in half with another register;
                      double the throughput, add one cycle of latency
Slow the clock        always available, rarely what you want
@@@

!! Hold-time violations are the other failure and they are worse. A hold violation means data arrived too **early** — and you cannot fix it by slowing the clock, because it has nothing to do with clock period. It is fixed by adding delay to the data path, and it is the reason a design that passes in simulation can still fail in silicon.

## Designing a state machine from a spec

A traffic light with a pedestrian button, done properly.

@@@
1. List the states.       GREEN, YELLOW, RED, WALK
2. List the inputs.       button, timer_done
3. Draw the state diagram: one bubble per state,
   one arrow per transition, label each arrow with its condition.
4. Write the state table: current state + input -> next state + outputs.
5. Encode the states in binary. 4 states -> 2 bits.
6. Implement: one register for the state, one block of
   combinational logic for the next state, one for the outputs.
@@@

The template that every synchronous FSM follows:

@@@
always_ff @(posedge clk)
    if (reset) state <= RED;
    else       state <= next_state;

always_comb
    case (state)
        GREEN:  next_state = timer_done ? YELLOW : GREEN;
        YELLOW: next_state = timer_done ? RED    : YELLOW;
        RED:    next_state = timer_done ? (button ? WALK : GREEN) : RED;
        WALK:   next_state = timer_done ? GREEN  : WALK;
    endcase
@@@

### Moore or Mealy

@@@
Moore    outputs depend on the state only
         -> outputs are glitch-free and change on clock edges
Mealy    outputs depend on state AND inputs
         -> responds one cycle sooner, but outputs can glitch
@@@

Start with Moore. It is easier to reason about, easier to debug, and the extra cycle rarely matters. Reach for Mealy when you genuinely need the faster response and understand the glitch risk.

## Why NAND is the real building block

Textbooks say NAND is functionally complete, then move on. The reason it matters is physical.

In CMOS, every gate is built from a pull-up network of PMOS transistors and a pull-down network of NMOS transistors.

@@@
Inverter   2 transistors
NAND2      4 transistors
NOR2       4 transistors
AND2       6 transistors   (a NAND followed by an inverter)
OR2        6 transistors   (a NOR followed by an inverter)
@@@

AND does not exist as a primitive. It is literally a NAND with an inverter stuck on the end, so it costs 50% more transistors and one more gate delay than the NAND you were avoiding.

NAND is also preferred over NOR for a subtler reason: PMOS transistors conduct worse than NMOS for the same size, and NOR stacks PMOS in series, which makes it slower. A standard cell library is mostly NANDs, inverters, and multiplexers because those are what the silicon is good at.

!! This is why synthesis tools rewrite your logic into shapes you did not write. You describe behaviour; the tool picks the cheapest transistor arrangement that produces that behaviour, and its idea of cheap comes from the physics above.

## Digital circuits on a real bench

Logic is clean in theory and messy on a breadboard. These four problems account for most beginner confusion.

**Floating inputs are not zero.** An unconnected CMOS input picks up noise and reads as whatever it likes, sometimes oscillating. Every unused input needs a pull-up or pull-down resistor, typically 10 kΩ. This is why `pinMode(pin, INPUT_PULLUP)` exists and why a bare button pin reads garbage.

**Switches bounce.** A mechanical contact makes and breaks several times over 1 to 20 ms as the metal settles. One press becomes five counted presses. Fix it in software by ignoring changes within 50 ms of the last one, or in hardware with an RC filter and a Schmitt trigger input.

**Outputs can only drive so much.** Fan-out is the number of inputs one output can feed. Exceed it and the logic levels sag into the undefined band between 0 and 1, where behaviour is genuinely unpredictable.

**Decoupling capacitors are not optional.** Every IC needs 100 nF between its power and ground pins, placed physically close. When a gate switches it draws a sharp spike of current, and without a local capacitor to supply it, the supply rail dips and other gates on that rail see a false transition. Missing decoupling produces intermittent faults that look like bad code.
