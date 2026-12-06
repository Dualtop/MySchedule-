# Expansion sections — Semiconductors

Appended to the matching lesson. Numbers, worked arithmetic, and the industry reality
behind the vocabulary.


# For: Semiconductors 1 — Materials & Devices

## Bands, with the numbers that matter

"Band gap" stays abstract until you attach energies to it and see what each one implies.

@@@
Material        Gap (eV)     Consequence
Copper           0           always conducting, no gap to cross
Silicon          1.12        switchable at room temperature
Gallium arsenide 1.42        faster electrons, used in RF
Silicon carbide  3.26        holds off high voltage, survives heat
Diamond          5.5         effectively an insulator
Glass            ~9          insulator
@@@

Room temperature supplies about 0.026 eV of thermal energy — the famous kT at 300 K. Compare that with the gap:

@@@
Silicon   1.12 / 0.026 = 43x the thermal energy
@@@

So at room temperature only a vanishingly small fraction of electrons have enough energy to cross unaided. That fraction is not zero, which is exactly why intrinsic silicon conducts a little, why leakage exists, and why every semiconductor gets leakier as it heats up.

!! This is the whole reason silicon transistors have a temperature limit, and why a chip that works at 25 °C can fail at 85 °C. Thermal energy rises, more carriers cross the gap unbidden, leakage grows exponentially, the chip heats further. Runaway is a real failure mode, not a theoretical one.

### Why the gap size is a trade

A wide gap resists heat and voltage but needs more energy to switch. A narrow gap switches easily but leaks. Silicon's 1.12 eV sits in a sweet spot: switchable with ordinary voltages, stable at ordinary temperatures. Silicon carbide's 3.26 eV is why electric-vehicle inverters use it — it tolerates hundreds of volts and high temperatures where silicon would fail.

## Doping arithmetic

Doping is described as "adding impurities". The numbers show how astonishingly delicate it is.

@@@
Silicon atoms in 1 cm³           5.0 x 10^22
Intrinsic carriers at 300 K      1.0 x 10^10 per cm³
Typical doping                   1.0 x 10^16 per cm³
@@@

That doping level is one dopant atom per five million silicon atoms — roughly 0.2 parts per million. And it raises the carrier count by a factor of a million.

@@@
1 x 10^16 / 1 x 10^10 = 10^6
@@@

!! Conductivity is set by the dopant, not the silicon. Six orders of magnitude of carrier concentration arrive from an impurity present at 0.2 ppm. That is why fabs obsess over contamination: a stray impurity at the same concentration as your intentional dopant does the same thing, uncontrolled.

### The two flavours, concretely

@@@
Phosphorus (group V)   5 outer electrons, one spare   -> n-type, electrons carry
Boron      (group III) 3 outer electrons, one short   -> p-type, holes carry
@@@

Silicon sits in group IV with four outer electrons. The dopant is chosen to have one more or one fewer, so it fits the lattice while leaving a spare carrier behind.

### Mobility, and why n-type is faster

@@@
Electron mobility in silicon   ~1400 cm²/V·s
Hole mobility in silicon        ~450 cm²/V·s
@@@

Electrons move roughly three times as easily as holes. This one physical fact echoes all the way up: it is why NMOS is faster than PMOS, why PMOS transistors are drawn wider than NMOS in a CMOS cell to compensate, and why NAND gates are preferred over NOR in a standard cell library.

## Reading a MOSFET's I-V curve

The graph that decides whether your circuit works. The x axis is drain-source voltage, the y axis is drain current, and each curve is one gate voltage.

@@@
Cut-off       V_GS < V_th          no channel, essentially no current
Linear        V_DS < V_GS - V_th   behaves like a resistor; current rises with V_DS
Saturation    V_DS > V_GS - V_th   current flattens, set by V_GS alone
@@@

Digital circuits use cut-off and linear: a switch that is either off or acting as a small resistance. Analog circuits use saturation, where the device acts as a voltage-controlled current source.

### The number that catches people

**Threshold voltage, V_th**, is where the channel forms. A MOSFET labelled "5 V" may have a V_th specified at 4 V, meaning 5 V on the gate barely turns it on — you get a partially-formed channel, high resistance, and a hot transistor.

A **logic-level** MOSFET is specified to be fully on at 4.5 V or lower, and its datasheet gives R_DS(on) at V_GS = 4.5 V. If the datasheet only quotes R_DS(on) at 10 V, that part is not a logic-level device and your 5 V microcontroller cannot drive it properly. This is the single most common MOSFET mistake in hobby projects.

@@@
P_dissipated = I² x R_DS(on)

2 A through 50 mΩ    ->  4 x 0.05  = 0.2 W     fine
2 A through 500 mΩ   ->  4 x 0.5   = 2.0 W     needs a heatsink
@@@

Same current, same circuit, ten times the heat — purely because the gate was not driven hard enough.

## Why CMOS won, quantified

Before CMOS there was NMOS logic, which used a resistor as the pull-up. The problem is visible in one calculation.

@@@
NMOS inverter, output LOW:
  the pull-up resistor conducts continuously to ground
  5 V across ~10 kΩ  ->  0.5 mA, always, per gate

CMOS inverter, output LOW:
  the PMOS is off, the NMOS is on
  no path from supply to ground  ->  current only during switching
@@@

Scale that to a million gates:

@@@
NMOS   1,000,000 x 0.5 mA = 500 A      absurd
CMOS   static current is leakage only  feasible
@@@

CMOS did not win because it was elegant. It won because static power in NMOS logic made large chips physically impossible.

@@@
P_dynamic = α C V² f
@@@

Note V squared. Halving the supply voltage quarters the dynamic power, which is why supply voltages fell from 5 V to 3.3 V to 1.8 V to around 1 V as transistor counts grew. That scaling was the industry's main power lever for two decades — and it is now nearly exhausted, because V_th cannot fall much further without leakage becoming intolerable.

## Scaling: what actually improved, and what stopped

Moore's law is the observation that transistor count per chip doubled roughly every two years. It says nothing directly about speed or power. The reason it *felt* like everything improved was a separate rule.

### Dennard scaling

Shrink every dimension and the supply voltage by the same factor k, and:

@@@
Transistors per area   x k²      more logic
Delay                  / k       faster
Power per transistor   / k²      cooler
Power per area         constant  -> free lunch
@@@

Between roughly 1975 and 2005 that held, and each node gave more transistors, higher clock speeds, and no extra heat.

### Why it ended

Dennard scaling requires the supply voltage to fall with the dimensions. Around 2005 that stopped being possible: threshold voltage could not scale down further without leakage current rising exponentially, so supply voltage stalled near 1 V.

@@@
Consequence 1   clock speeds stopped climbing    ~3-4 GHz since 2005
Consequence 2   power per area started rising
Consequence 3   the industry pivoted to more cores instead of faster ones
Consequence 4   dark silicon — more transistors than you can power at once
@@@

!! This is the single most important fact about modern computing hardware, and it explains why your laptop's clock speed is similar to one from 2006 while its transistor count is a hundred times higher. Performance now comes from parallelism and specialised accelerators, not from the clock.

## From device to circuit: the inverter

Everything digital is built from this one cell, so it is worth following carefully.

@@@
           VDD
            |
          [PMOS]
            |
  IN -------+------- OUT
            |
          [NMOS]
            |
           GND
@@@

Both gates are tied to the input, and the transistors are complementary — the PMOS turns on with a low input, the NMOS with a high one.

@@@
IN = 0 V    PMOS on, NMOS off   ->  OUT pulled to VDD    = 1
IN = VDD    PMOS off, NMOS on   ->  OUT pulled to GND    = 0
@@@

Exactly one transistor conducts in each stable state, so no current flows from supply to ground. Power is consumed only while switching, charging and discharging the capacitance of whatever the output drives.

### The moment that costs power

During the transition both transistors are briefly partially on, and a short pulse of current flows straight from VDD to ground. This is **short-circuit current**, and it is one reason slow input edges are bad: a slowly changing input holds both devices in that partially-on state for longer.

### Why the PMOS is drawn wider

Holes have about a third the mobility of electrons, so for equal drive strength the PMOS must be roughly two to three times wider than the NMOS. Open any standard cell layout and the top half is visibly larger than the bottom half — that asymmetry is hole mobility, made visible in silicon.


# For: Semiconductors 2 — Fabrication & Process

## One mask layer, end to end

The process list is easier to hold onto once you have followed a single layer through the whole cycle. Here is the polysilicon gate layer, start to finish.

@@@
1. Oxidise       grow a thin, very clean gate oxide on the wafer
2. Deposit       lay down polysilicon over the whole wafer
3. Coat          spin on photoresist, a few microns thick
4. Align         position the wafer under the mask to nanometre accuracy
5. Expose        project the mask pattern with UV light
6. Develop       wash away the exposed (or unexposed) resist
7. Etch          remove the polysilicon not protected by resist
8. Strip         remove the remaining resist
9. Inspect       metrology confirms the dimensions are in tolerance
@@@

Nine steps, one layer. A modern chip has 50 to 100 mask layers, so this cycle runs dozens of times and a wafer spends two to three months in the fab.

!! Everything is done to the **whole wafer at once**. That is the economic miracle of the industry: printing a billion transistors costs essentially the same as printing one, because you are printing a pattern, not placing components. All the cost is in the mask set, the equipment, and the yield.

### Why order matters

Later steps must not ruin earlier ones. High-temperature steps happen early, because the metal layers deposited later would melt. This constraint is called the **thermal budget**, and it is why dopant activation — which needs around 1000 °C — happens before interconnect, and why modern processes use rapid annealing measured in milliseconds.

## Why EUV, with the arithmetic

Photolithography is limited by the physics of light, and one equation sets the whole industry's roadmap.

@@@
Resolution = k₁ x λ / NA

λ  = wavelength of the light
NA = numerical aperture of the lens
k₁ = a process factor, around 0.25 to 0.4 at best
@@@

@@@
Deep UV (ArF)   λ = 193 nm    the workhorse for two decades
EUV             λ = 13.5 nm   roughly 14 times shorter
@@@

Getting below roughly 40 nm features with 193 nm light required increasingly desperate tricks: immersion lithography (water between lens and wafer to raise NA), and multi-patterning — printing one layer with two, three, or four separate masks and alignment steps.

@@@
Double patterning    2 masks, 2 exposures, 2 etches for ONE layer
                     -> double the cost and time for that layer
                     -> tighter alignment tolerances
@@@

EUV replaces four masks with one, which is why it was worth the enormous difficulty.

### Why EUV is so hard

EUV light is absorbed by everything, including air and glass. So the whole system runs in vacuum, uses mirrors instead of lenses, and generates its light by hitting molten tin droplets with a laser, fifty thousand times a second, to make a plasma. A single machine costs on the order of 150 to 350 million dollars, and one company in the Netherlands makes them.

That is the concrete reason leading-edge fabs are geopolitical objects. The bottleneck is not knowledge; it is a supply chain with exactly one supplier at its narrowest point.

## Yield arithmetic, worked

Yield decides cost, and the arithmetic is simple enough to do by hand.

@@@
Y ≈ e^(-D x A)

D = defect density, defects per cm²
A = die area, cm²
@@@

### Two dies, same wafer

Take a 300 mm wafer, about 70,000 mm² of usable area, and a defect density of 0.1 per cm².

@@@
Small die, 50 mm² (0.5 cm²)
  dies per wafer  ~1400
  yield           e^(-0.1 x 0.5)  = 0.95
  good dies       ~1330

Large die, 600 mm² (6 cm²)
  dies per wafer  ~110
  yield           e^(-0.1 x 6)    = 0.55
  good dies       ~60
@@@

If the wafer costs $15,000 to process:

@@@
Small die   15000 / 1330 = $11 per good die
Large die   15000 /   60 = $250 per good die
@@@

Twelve times the area, twenty-two times the cost per working chip. The yield curve, not the area, is what makes big chips expensive.

!! This single relationship explains chiplets. Rather than one 600 mm² die at 55% yield, build four 150 mm² dies at 86% yield each and package them together. You trade packaging complexity and inter-die communication cost for a dramatically better yield curve — which is exactly the bet AMD made and won.

### Recovering partial failures

Not every defective die is scrap. A processor with one bad core is sold as a lower-core-count part; a memory with bad rows uses spare rows mapped in at test. This is **binning**, and it is why product lines have so many variants — many of them are the same die, sorted by what survived.

## Process variation and what it costs you

No two transistors are identical. At these dimensions, statistics intrude on the physics.

@@@
A 5 nm gate is roughly 25 silicon atoms across.
One atom of variation is a 4% dimensional error.
@@@

Three variations dominate:

@@@
Random dopant fluctuation   the exact count of dopant atoms in a channel
                            varies; a few hundred atoms means Poisson noise
Line edge roughness         the printed edge is not straight at atomic scale
Oxide thickness             a few atomic layers, varying across the wafer
@@@

The consequence is that threshold voltage is a distribution, not a value. Some transistors switch faster and leak more; some switch slower and leak less.

### How the industry copes

@@@
Design for the corners    verify at fast/slow, hot/cold, high/low voltage
Guard-band the clock      ship below the speed the typical part can do
Bin the products          sort finished chips by what they actually achieve
@@@

This is why two identical laptops can have measurably different battery life, and why overclocking works at all — you are using headroom the manufacturer left for the worse-case parts in the distribution.

## Packaging, and why it now matters as much as the die

The package used to be a commodity. It is now a major part of chip design.

@@@
Wire bond        thin gold wires from die pads to the frame
                 cheap, low pin count, higher inductance
Flip chip        die flipped onto solder bumps, connects face down
                 thousands of connections, far better power delivery
2.5D             several dies side by side on a silicon interposer
                 short, wide connections between them (HBM memory)
3D stacked       dies stacked vertically, connected through the silicon
                 with through-silicon vias; best density, worst heat
@@@

The forces behind the shift are ordinary physics. Power delivery needs many parallel paths because a modern processor draws over 100 A at around 1 V. Signals between dies are limited by distance and capacitance, so putting dies millimetres apart on an interposer beats putting them centimetres apart on a board. And heat has to get out of a stack that has more layers than it used to.

!! When people say Moore's law is slowing, this is where the industry went instead. Advanced packaging is now delivering system-level gains that transistor scaling used to provide on its own.


# For: Semiconductors 3 — Chip Design Flow

## Reading a timing report

Every synthesis and place-and-route tool prints one, and it is the document that tells you whether the chip works.

@@@
Startpoint:  reg_a (rising edge-triggered flip-flop clocked by clk)
Endpoint:    reg_b (rising edge-triggered flip-flop clocked by clk)
Path Group:  clk

  clock clk (rise edge)                   0.00    0.00
  clock network delay (propagated)        0.15    0.15
  reg_a/CK (DFF)                          0.00    0.15
  reg_a/Q (DFF)                           0.09    0.24
  U12/Z (NAND2)                           0.04    0.28
  ... combinational path ...
  reg_b/D (DFF)                           0.00    1.85
  data arrival time                               1.85

  clock clk (rise edge)                   2.00    2.00
  clock network delay (propagated)        0.17    2.17
  library setup time                     -0.06    2.11
  data required time                              2.11
  ------------------------------------------------------
  slack (MET)                                     0.26
@@@

Three numbers carry the meaning.

@@@
Data arrival time    when the signal actually shows up
Data required time   when it had to be there
Slack                required - arrival. Positive is good.
@@@

**Negative slack means the design fails at this clock speed.** The two aggregate numbers quoted in every status meeting are WNS (worst negative slack, the single worst path) and TNS (total negative slack, the sum across all failing paths). WNS tells you how bad the worst case is; TNS tells you how widespread the problem is. One failing path is a local fix; ten thousand means the floorplan or the clock target is wrong.

### What you do about it

@@@
Re-synthesise with tighter constraints   let the tool try harder
Restructure the RTL                      shorten the logic itself
Pipeline the path                        add a register stage
Upsize the driving cells                 more drive, more area and power
Move the blocks closer                   floorplan fix, cuts wire delay
Lower the clock target                   the honest last resort
@@@

## A day in RTL: the module template

Nearly all synthesisable Verilog follows one shape. Learn it once and most designs are variations.

@@@
module counter #(
    parameter WIDTH = 8
)(
    input  logic             clk,
    input  logic             rst_n,     // active low reset
    input  logic             enable,
    output logic [WIDTH-1:0] count,
    output logic             overflow
);

    // sequential: state changes only on the clock edge
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n)      count <= '0;
        else if (enable) count <= count + 1'b1;
    end

    // combinational: pure function of current state
    always_comb begin
        overflow = (count == {WIDTH{1'b1}}) && enable;
    end

endmodule
@@@

Four rules that prevent most beginner bugs:

@@@
always_ff  for anything that remembers. Use <= (non-blocking).
always_comb for anything computed now. Use = (blocking).
Never assign the same signal from two different blocks.
Cover every branch in combinational logic, or you infer a latch.
@@@

!! The inferred latch is the classic beginner failure. Leave an output unassigned in one branch of an `always_comb` and the tool must make the signal hold its old value — so it builds a latch you never asked for. The design simulates fine and then fails timing in ways that make no sense. Assign a default value at the top of every combinational block and the problem disappears permanently.

### You are describing hardware, not writing a program

`count <= count + 1` is not an instruction that runs. It is a description of a register whose input is an adder fed by its own output. Every line you write exists simultaneously and forever, in parallel. The single hardest adjustment coming from Python is that there is no sequence — only structure and clock edges.

## Verification, which is most of the work

Verification consumes roughly 60 to 70% of the effort on a real chip, because a bug found after tape-out costs millions and months.

### The layers

@@@
Directed tests      you write a specific scenario and check the result
Constrained random  the tool generates legal random stimulus by the million
Assertions          properties checked continuously during simulation
Coverage            measurement of what the tests actually exercised
Formal              mathematical proof that a property can never be violated
Emulation           the design mapped onto FPGAs, running real software
@@@

### Coverage is the honest metric

@@@
Line coverage       which RTL lines executed
Branch coverage     which branches of each condition were taken
Toggle coverage     which signals actually changed state
Functional coverage did we hit the scenarios we said mattered
@@@

A test suite that passes tells you nothing on its own — a suite that never exercises the error path will pass forever while the error path is broken. Coverage turns "the tests pass" into "the tests pass and here is exactly what they touched". Sign-off is typically gated on near-100% functional coverage, not on the count of passing tests.

An assertion, concretely:

@@@
// a request must always be acknowledged within 16 cycles
assert property (@(posedge clk) req |-> ##[1:16] ack);
@@@

That one line checks a rule on every clock of every simulation you will ever run, and reports the exact cycle it broke.

## The PPA trade-off, worked

Power, performance, and area are the three axes of every chip decision, and you cannot maximise all three. A concrete example makes the trade real.

The choice: how to build a 32-bit adder.

@@@
Structure           Delay      Area       Power     When to use
Ripple carry        32 stages  smallest   lowest    slow paths, area-critical
Carry lookahead     ~5 levels  ~2x        ~2x       the usual default
Carry select        ~6 levels  ~2.5x      ~2.2x     when routing is easier
Pipelined 2-stage   half       ~1.2x      ~1.3x     throughput over latency
@@@

Same arithmetic result, four very different pieces of silicon.

### How the decision is actually made

@@@
Battery-powered wearable   power dominates    -> ripple or a slow clock
Server CPU                 performance        -> lookahead, heavily optimised
Cheap microcontroller      area = cost        -> ripple, clock it slower
Graphics or AI accelerator throughput         -> pipeline everything, go wide
@@@

!! Notice that "which is best" is not a question with an answer. It depends entirely on what the chip is for, which is why the first thing any design team pins down is the specification and the constraints — and why a design that is excellent for one product can be the wrong answer in another.

## ASIC or FPGA, as a decision procedure

The choice comes down to volume, and the crossover is computable.

@@@
                    FPGA                    ASIC
Up-front cost       ~$0 (board + tools)     $1M to $500M (masks, IP, team)
Cost per unit       $20 to $10,000          $2 to $50
Time to first part  hours                   6 to 18 months
Changes             reprogram in minutes    a new mask set, months, millions
Speed               baseline                5 to 10x faster
Power               baseline                10 to 100x lower
@@@

### The crossover

Suppose an ASIC needs $5M of non-recurring engineering and costs $10 per chip, while the FPGA equivalent costs $200 per unit with no NRE.

@@@
ASIC total  = 5,000,000 + 10 N
FPGA total  =               200 N

Break even: 5,000,000 = 190 N  ->  N ≈ 26,000 units
@@@

Below about 26,000 units the FPGA is cheaper. Above it, the ASIC wins and keeps winning. Real products also weigh power and speed, which is why a phone chip is always an ASIC regardless of the arithmetic — an FPGA simply could not meet the battery budget.

### Where this leaves you

Prototype on an FPGA. It is the same RTL, the same tools, and the same skills a chip company hires for. The difference is that your mistakes cost a recompile instead of a mask set, which is exactly the right trade while you are learning.
