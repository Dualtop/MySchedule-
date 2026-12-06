# Study Material — Electronics (Electricity 3 and 4)

Electricity 3 and 4 are here; Electricity 5 (op-amps) is in
electronics_material_2.md. Module maps, prerequisites and questions are in
structure_electronics.md. Equations are written in `@@@ math` blocks and
`$...$`, which the app typesets. See AUTHORING.md.


# PART 1 — LESSONS


---


## Electricity 3 — Powering a Project: Batteries & Regulators

*Lesson version 1*

!! FULL LESSON. Covers where a project's power comes from, what an Arduino Uno's power pins can and cannot supply, battery types and their voltages, capacity and runtime, internal resistance, lithium safety, linear regulators with their dropout and heat, switching regulators, reverse-polarity protection, decoupling, and measuring what a project really draws. Pairs with the "Electricity 3" deck. Budget about 2 hours. Assumes Electricity 1 and Electricity 2.

Every project needs the right voltage, enough current, and a supply that stays steady while the load changes. Most "it works on USB but not on batteries" problems are power problems, and nearly all of them can be predicted with the few numbers in this lesson.

## 1. Where the power comes from

Three sources cover almost every personal project:

- **USB**, 5 V. A computer port gives about 500 mA, and a phone charger usually 1 to 3 A.
- **A wall adapter**, usually 5, 9 or 12 V DC through a barrel jack, with its current rating on the label.
- **Batteries**, for anything that moves or has to be portable.

### What an Arduino Uno can supply

@@@
pin or input     what it is                                      limit
USB              5 V from the computer, through a fuse           500 mA in total
barrel or VIN    7 to 12 V into the board's 5 V regulator        far less than 1 A from 12 V, because of heat
5V pin           the board's 5 V rail, for powering modules      whatever USB or the regulator has left
3.3V pin         a small separate 3.3 V regulator                50 mA
an I/O pin       a logic signal, not a power supply              20 mA recommended, 40 mA absolute
@@@

!! The 5V pin can run sensors and a few LEDs. It cannot run motors, loaded servos or LED strips: they draw too much, and their current spikes reset the board. Give loads their own supply and connect the grounds together (Electricity 4).

## 2. Batteries and their voltages

@@@
battery            nominal   full     empty        typical capacity
alkaline AA        1.5 V     1.6 V    about 1.0 V  2000 to 2800 mAh at low current
NiMH AA            1.2 V     1.4 V    about 1.0 V  1900 to 2500 mAh, rechargeable
9 V alkaline       9 V       9.5 V    about 6 V    400 to 600 mAh
Li-ion or LiPo     3.7 V     4.2 V    3.0 V        500 to 3500 mAh, rechargeable
CR2032 coin cell   3 V       3.2 V    about 2 V    about 220 mAh, at tiny currents only
@@@

Cells in **series** add their voltages. Cells in **parallel** add their capacity at the same voltage; only ever put identical cells, at the same charge, in parallel.

No battery gives a steady voltage: each falls from full to empty as it discharges. Three alkaline AAs give 4.8 V fresh and about 3 V nearly flat, so check that every part tolerates the whole range, or regulate it.

## 3. Capacity, runtime and sag

Capacity is the charge a battery delivers, in milliamp-hours (mAh). Runtime follows from the current you draw, with a margin because the label is measured at a gentle current:

@@@ math
t ≈ 0.8 × C_mAh / I_mA     hours, planning on about 80% of the rated capacity
@@@

### Worked example: the same project from two batteries

A project draws 60 mA on average.

@@@ math
From a 9 V battery: t ≈ 0.8 × 500 / 60 ≈ 6.7 h
From four AA alkalines: t ≈ 0.8 × 2400 / 60 = 32 h
@@@

A 9 V battery is the wrong choice for anything that draws more than a few milliamps: small capacity, and high internal resistance.

### Internal resistance

A battery behaves like a perfect voltage source in series with a small resistance, so its voltage sags as the current rises:

@@@ math
V_load = V_open − I R_int
@@@

A fresh 9 V alkaline has about 1.5 Ω inside. At 300 mA it loses $0.3 × 1.5 = 0.45 V$, and the resistance climbs as it ages, so an old battery that reads a healthy 9 V on a meter collapses the moment a motor starts. Measure a battery's voltage while it is under load, not on its own.

## 4. Lithium cells, safely

A lithium cell packs a lot of energy into a small space. Shorted, punctured, overcharged or over-discharged, it can catch fire. Treat these rules as fixed:

- Use cells with a protection circuit, or add a protection board.
- Charge only with a charger made for lithium cells. For one cell, the usual choice is a small module built around the TP4056 charger chip; buy one that includes battery protection.
- Never discharge a cell below about 3.0 V, and never charge one that is swollen, dented or hot.
- Do not leave a charging cell unattended, and store and carry cells so their terminals cannot touch metal.

Packs are named by how many cells are in series: a **2S** pack is two cells, 7.4 V nominal and 8.4 V full.

One cell runs from 4.2 V down to 3.0 V, which is too low for a 5 V board and too high for a 3.3 V part. Use a boost converter to make 5 V, or a low-dropout regulator to make 3.3 V.

## 5. Linear regulators

A linear regulator holds its output steady by acting as a variable resistor between input and output, and burns the difference as heat. The 7805 (5 V) and the AMS1117-3.3 (3.3 V) are the common ones.

@@@ math
V_in ≥ V_out + V_dropout     the input must stay this high, even when a battery is nearly flat
P_reg = (V_in − V_out) × I     all of the dropped voltage becomes heat
η = V_out / V_in     the best efficiency it can reach
@@@

The **dropout** is about 2 V for a 7805, about 1.1 V for an AMS1117, and a few tenths of a volt for a **low-dropout** (LDO) regulator. Every regulator also needs the input and output capacitors its datasheet specifies; an LDO without the right output capacitor can oscillate.

### Heat, in numbers

@@@ math
T_j = T_a + P × θ_JA     junction temperature: ambient, plus watts times the thermal resistance
@@@

$θ_JA$ comes from the datasheet: the number of degrees the chip warms per watt. A TO-220 regulator standing in free air with no heatsink is roughly 50 °C/W.

### Worked example: 12 V down to 5 V at 300 mA

@@@ math
P_reg = (12 − 5) × 0.3 = 2.1 W
T_j = 25 + 2.1 × 50 = 130 °C     past a 7805's 125 °C rating: it overheats and shuts down
η = 5 / 12 = 42%     more power becomes heat than reaches the load
@@@

From a 7 V supply instead, the same load gives $(7 − 5) × 0.3 = 0.6 W$, about 30 °C of rise, and no problem at all. A linear regulator is ideal when the drop is small or the current is low, and hopeless when both are large.

## 6. Switching regulators

A switching regulator chops the input on and off thousands of times a second and smooths the result with an inductor and capacitors, so it wastes very little: 80 to 95% efficient is normal. A **buck** converter steps down, a **boost** steps up, and a **buck-boost** does either.

@@@ math
I_in ≈ V_out × I_out / (η × V_in)
@@@

### Worked example: the same job with a buck converter

12 V to 5 V at 300 mA, with a 90% efficient buck:

@@@ math
I_in ≈ 5 × 0.3 / (0.9 × 12) = 0.139 A
Heat: P = 12 × 0.139 − 5 × 0.3 = 0.17 W     against 2.1 W for the 7805
@@@

Ready-made buck and boost modules are cheap and reliable. Two habits make them behave:

- **Set the output first.** Adjustable modules have a trimmer; set the voltage with a meter before you connect anything.
- **Mind the noise.** A switcher leaves a ripple of tens of millivolts at tens or hundreds of kilohertz. That does not matter to a microcontroller, but it can be heard in audio and seen in precise analog readings. There, follow the switcher with an LDO or an LC filter, and keep it away from sensitive wiring.

## 7. Protecting the circuit

Battery clips and barrel jacks get connected backwards. One part is cheaper than a new circuit.

- **A series diode** blocks reverse current. A Schottky such as the 1N5817 drops about 0.3 to 0.45 V; a 1N4001 drops 0.7 to 1 V.
- **A P-channel MOSFET** wired as an "ideal diode" does the same job with almost no drop, which matters on low-voltage battery projects.
- **A fuse**, or a resettable polyfuse, rated a little above the normal current and placed close to the source, turns a short circuit into a blown fuse instead of a melted wire.

## 8. Decoupling and bulk capacitors

Digital chips draw their current in short, sharp spikes. The supply wiring has inductance, so it cannot deliver those spikes quickly, and the voltage at the chip dips (Electricity 2: an inductor's reactance rises with frequency, a capacitor's falls).

- **A 100 nF ceramic capacitor** across the supply pins of every IC, as close to the pins as it will go, supplies those spikes locally.
- **A 10 to 100 µF electrolytic** where power enters the board holds up the whole rail, with more near motors and other heavy loads.

!! Missing decoupling causes some of the hardest faults to find: random resets, glitchy readings and circuits that work on the bench but not in the box.

## 9. Measuring what a project draws

Put the meter in series with the supply lead, on its milliamp range (Electricity 1), and measure two numbers:

- **The average**, which sets battery life.
- **The peak**: a motor starting, an LED strip at full white, a radio transmitting. The supply has to deliver the peak without its voltage sagging.

Move the meter's lead back to its voltage socket afterwards: a meter left on the current range is a short circuit across whatever it touches next.

## 10. Worked design: ten hours from a battery

A portable project needs 5 V at 150 mA for 10 hours.

**Option A: one Li-ion cell and a boost converter.** An 18650 cell holds about 3000 mAh at 3.7 V, and the boost converter is about 90% efficient.

@@@ math
Battery current: I ≈ 5 × 0.15 / (0.9 × 3.7) = 0.225 A
Runtime: t ≈ 0.8 × 3000 / 225 ≈ 10.7 h     just enough, with a charger module for the cell
@@@

**Option B: four AA alkalines and an LDO.** Fresh they give 6 V, but an LDO with 0.3 V of dropout stops regulating once the pack falls below 5.3 V, about 1.33 V per cell. Alkalines spend much of their capacity below that voltage, so only roughly the first third of the charge is usable: about 5 hours.

**Option C: a USB power bank.** It is already a lithium cell, a charger, protection and a 5 V boost converter in one box. Check one detail: many power banks switch themselves off when the current is very low, so a project that sleeps at a few milliamps may find its power gone.

The lesson in the comparison: count the regulator's losses, and check the battery's voltage over its whole discharge against what the regulator needs.

## 11. Common mistakes

- **Motors or LED strips on the Uno's 5V pin.** The board browns out and resets, or the USB fuse trips.
- **5 V into VIN.** VIN goes through the board's regulator, which needs about 7 V. Feed a regulated 5 V into the 5V pin instead.
- **A linear regulator from 12 V at high current.** It overheats; use a buck converter.
- **A 9 V battery for anything hungry.** It sags and dies within hours.
- **Missing regulator capacitors**, or none at the chips: oscillation, resets and noise.
- **A lithium cell run flat, or charged without a proper charger.**

## 12. Practice

1. Which Uno pin would you use to power a 5 V sensor module, and which must you never use to power a motor?
2. How long will a 2000 mAh battery run a project drawing 80 mA?
3. A 9 V battery with 1.5 Ω inside supplies 400 mA. What voltage reaches the load?
4. Why can you not regulate one Li-ion cell straight down to 5 V?
5. A 7805 drops 9 V to 5 V at 250 mA. How much heat does it make, and how hot is the junction in a 25 °C room with no heatsink at 50 °C/W?
6. A 90% efficient buck converter supplies 5 V at 1 A from 12 V. What current does it take from the 12 V supply?
7. What does a 100 nF capacitor next to a chip's supply pins do?
8. You need to measure a project's current. Where does the meter go, and what must you do afterwards?

## 13. Answers

1. The 5V pin for the sensor. Never a motor from the 5V pin, or from any I/O pin.
2. $t ≈ 0.8 × 2000 / 80 = 20 h$.
3. $V_load = 9 − 0.4 × 1.5 = 8.4 V$.
4. A cell is 3.0 to 4.2 V, which is below 5 V for its whole range. A regulator can only drop voltage, so use a boost converter.
5. $P = (9 − 5) × 0.25 = 1 W$, and $T_j = 25 + 1 × 50 = 75 °C$: warm but within its rating.
6. $I_in ≈ 5 × 1 / (0.9 × 12) = 0.46 A$.
7. It supplies the chip's fast current spikes locally, so the supply voltage at the chip does not dip.
8. In series with the supply lead, on the milliamp range. Afterwards, move the lead back to the voltage socket.

## 14. Before moving on

[] I know what each Uno power pin can supply, and that loads need their own supply
[] I can estimate runtime from capacity and current
[] I measure a battery under load, because internal resistance makes it sag
[] I follow the lithium safety rules and charge with a proper charger
[] I can check a linear regulator's dropout, heat and junction temperature
[] I choose a switching regulator when the drop and the current are both large
[] I protect against reversed power and decouple every chip
[] I measure both the average and the peak current of a project

## 15. Programs to build

++ Measure the current your Arduino project draws while idle and while it is busiest, and work out its runtime from four AAs and from a 9 V battery.
++ Load a 9 V battery with a 100 Ω resistor, measure the voltage with and without the load, and calculate its internal resistance.
++ Power an Arduino and an LED strip or motor from one 12 V adapter: a buck module to 5 V for the board, the load straight from 12 V, and the grounds joined.
++ Simulate a 7805 regulator's heat in LTspice (LTspice 2) by Alt+clicking it, at 7 V and at 12 V in.
++ Design the power for your own portable project: its average and peak current, the battery, the regulator, and the runtime.


---


## Electricity 4 — Driving Loads: MOSFETs, Motors & Relays

*Lesson version 1*

!! FULL LESSON. Covers why a microcontroller pin cannot drive a real load, the low-side switch, sizing a BJT switch, logic-level MOSFETs with gate resistors and pull-downs, the flyback diode, relays, DC motors and their stall current, H-bridge drivers for direction, servos and steppers, high-side switching with a P-channel MOSFET, and wiring for current. Pairs with the "Electricity 4" deck. Budget about 2 hours. Assumes Electricity 1, Electricity 3, Semiconductors 1 and Bench 1.

A microcontroller decides; something else has to do the lifting. This lesson is about that something else: the transistor between your pin and the motor, the diode that keeps it alive, and the wiring that keeps the motor's current out of your logic.

## 1. Why a pin cannot drive a load

An Uno's pin is rated for 20 mA, with 40 mA as the absolute maximum, and all the pins together for 200 mA (Bench 1). Real loads need far more:

@@@
load                       typical current
small DC motor             100 mA running, several times that when it starts
5 V relay coil             about 70 mA
servo                      several hundred mA, more when it is stalled
12 V LED strip, 1 metre    0.5 to 2 A
12 V fan                   100 to 300 mA
@@@

Many loads also want more than 5 V. So the pin controls a transistor, and the transistor carries the load's current from the load's own supply.

## 2. The low-side switch

The simplest and most useful arrangement puts the load between its supply and the transistor, and the transistor between the load and ground:

@@@
+12 V ──── load ──── transistor ──── ground
                         │
              pin ───────┘  (through a resistor)
@@@

It is called **low-side** because the switch sits on the ground side of the load. Its great advantage is that the transistor's control terminal is driven relative to ground, which is exactly what a microcontroller pin does.

!! The load's supply and the microcontroller must share a ground. Without a common ground the pin's 5 V has nothing to be measured against, and the transistor never switches properly.

## 3. Sizing a BJT switch

A BJT switch is fully on, **saturated**, when its base current is generous. The rule that always works is a forced gain of 10:

@@@ math
I_B ≈ I_C / 10
R_B = (V_pin − 0.7) / I_B
P = I_C × V_{CE(sat)}     the heat while it is on
@@@

### Worked example: a 5 V relay coil

The coil draws 70 mA from 5 V.

@@@ math
I_B ≈ 70 mA / 10 = 7 mA
R_B = (5 − 0.7) / 0.007 = 614 Ω     use 560 Ω
P ≈ 0.07 × 0.2 = 14 mW     a 2N3904 barely notices
@@@

A small-signal NPN such as the 2N3904 is good to 200 mA. Past that, a MOSFET is better than a bigger BJT. A Darlington such as the TIP120 switches amps from a tiny base current, but it keeps 1 to 2 V across itself when on, so at 2 A it burns several watts.

## 4. MOSFET switches

An N-channel MOSFET is switched by the voltage between its gate and source, $V_GS$, and draws no steady current from the pin at all. When fully on, it behaves as a small resistor, $R_{DS(on)}$:

@@@ math
P = I^2 × R_{DS(on)}
@@@

Two datasheet numbers matter, and they are easy to confuse:

- **The threshold**, $V_{GS(th)}$, is where the MOSFET only just begins to conduct, a fraction of a milliamp. It says nothing about being fully on.
- **The on-resistance**, $R_{DS(on)}$, is quoted at a stated gate voltage. For a 5 V Arduino, look for it at $V_GS$ = 4.5 V; for a 3.3 V board, at 2.5 V. A MOSFET whose $R_{DS(on)}$ is only given at 10 V is not a **logic-level** part and will barely turn on from a pin.

### Two resistors around the gate

@@@
pin ── 100 to 220 Ω ──┬── gate
                      │
                  10k to 100k
                      │
                    source ── ground
@@@

- **The series resistor** limits the brief current that charges the gate's capacitance and damps ringing.
- **The pull-down** holds the gate at 0 V while the microcontroller is resetting and its pins are floating, so the load cannot switch itself on at power-up.

### Worked example: a 12 V LED strip at 2 A

With a logic-level MOSFET whose $R_{DS(on)}$ is 0.03 Ω at 4.5 V:

@@@ math
P = 2^2 × 0.03 = 0.12 W     no heatsink needed
@@@

With a standard MOSFET driven by only 5 V, $R_{DS(on)}$ might be ten times higher or worse: over a watt, a hot part, and a dim strip.

### Choosing a MOSFET

- $V_DS$ rated at least twice the supply voltage.
- $I_D$ comfortably above the load current, including start-up surges.
- $R_{DS(on)}$ specified at your gate voltage.
- A package you can solder and cool: TO-220 for through-hole boards, SOT-23 for small surface-mount ones.

## 5. Coils and the flyback diode

Relay coils, solenoids and motors are inductors, and an inductor resists any change in its current (Electricity 1). Switch it off and the current keeps flowing for an instant, so the voltage across the transistor leaps to whatever it takes: tens or hundreds of volts, enough to destroy the transistor.

A **flyback diode** across the coil, cathode to the supply side, gives that current a path and clamps the spike to about 0.7 V above the supply. LTspice 2 simulates exactly this.

- A 1N4001 to 1N4007 suits relays and solenoids.
- A fast Schottky such as the 1N5819 suits motors switched with PWM.

### Relays

A relay is a switch worked by a coil, so it isolates the load completely from your circuit. Check two ratings: the **coil** voltage and current, which your transistor must handle, and the **contact** rating, which the load must stay inside. Relay modules come with the transistor and diode fitted; some switch on when their input is driven LOW.

!! Relays can switch mains, but wiring mains is outside these lessons. Keep projects to low-voltage DC, or use a ready-made, certified mains switching product.

## 6. DC motors

A motor at rest has no back-EMF, the voltage it generates while spinning, so only the winding resistance limits its starting current:

@@@ math
I_stall ≈ V / R_winding
@@@

Measure the winding resistance with a meter. A motor that runs at 200 mA can easily pull 1 to 2 A for a moment at start-up or when it jams, and the transistor, the diode and the supply all have to survive that.

- **Speed**: PWM from `analogWrite` (C++ 7) through a MOSFET. The Uno's default PWM frequency of about 490 Hz is audible as a whine in some motors.
- **Noise**: solder a 100 nF ceramic capacitor straight across the motor's terminals.

### Direction: H-bridge drivers

Reversing a motor needs four switches arranged as an **H-bridge**. Build that from discrete parts only as an exercise; use a driver chip instead, such as the DRV8833 or the TB6612FNG, sold on small breakout boards with two bridges each. The old L298N still appears in kits, but it wastes about 2 V of your supply as heat.

### Servos and steppers

- **A hobby servo** contains its own motor driver. Give it its own 5 V supply, join the grounds, and send it a pulse of 1 to 2 ms every 20 ms with the Servo library.
- **A stepper motor** needs a stepper driver module, which takes step and direction signals from the board.

## 7. High-side switching

Sometimes the load has to stay connected to ground, and the switch must go on the supply side: switching power to a whole module, say. That is a **high-side** switch, and it uses a P-channel MOSFET:

- Its source connects to the supply and its drain to the load.
- A pull-up resistor from gate to source holds it **off**.
- Pulling the gate down towards ground turns it **on**.

When the supply is higher than the logic voltage, a pin cannot pull the gate high enough to turn it off, so a small NPN or N-channel MOSFET does the pulling down instead. Keep $V_GS$ inside its rating, typically ±20 V.

## 8. Power and ground wiring

High currents need a layout that keeps them out of the logic:

- Run the load's current straight from its supply to the load and back, with wires thick enough for it (Fusion 2 gives trace widths).
- Join the load ground and the logic ground at one point, close to the supply, so the motor's return current does not flow through the microcontroller's ground wire.
- Put a bulk capacitor, 100 µF or more, across the supply near the driver.

## 9. Worked design: a PWM-controlled 12 V fan

A 12 V fan draws 250 mA. The Arduino sets its speed.

1. **Switch**: a logic-level N-channel MOSFET, low-side. Its heat is $0.25^2 × 0.05 ≈ 3 mW$ for an $R_{DS(on)}$ of 0.05 Ω.
2. **Gate**: 220 Ω from the PWM pin, and 10k from gate to ground.
3. **Flyback**: a 1N5819 across the fan, cathode to +12 V.
4. **Noise**: 100 nF across the fan, and 100 µF across the 12 V supply.
5. **Power**: a 12 V adapter feeds the fan directly. The Uno can take 12 V into VIN, since it draws only a few tens of milliamps, or use a buck module to 5 V.
6. **Ground**: the adapter's ground, the MOSFET's source and the Uno's GND meet at one point.

Then `analogWrite(pin, 128)` gives about half speed. Some fans stall at low duty cycles; find the lowest value that still starts the fan reliably and keep above it.

## 10. Common mistakes

- **No common ground.** The pin's signal means nothing to the transistor, and the load flickers or never switches.
- **A standard MOSFET driven from 5 V.** It is only half on and runs hot. Check $R_{DS(on)}$ at 4.5 V.
- **No flyback diode.** The transistor dies after a few switchings, or the microcontroller resets on every one.
- **Sizing the switch for the running current instead of the stall current.**
- **No gate pull-down.** The load switches on by itself while the board boots.
- **Motor current through the logic ground.** Readings jump and the board resets when the motor starts.

## 11. Practice

1. What are an Uno pin's recommended and absolute maximum currents?
2. Why is a low-side switch the easiest kind to drive from a microcontroller?
3. Size the base resistor for a BJT switching a 150 mA load from a 5 V pin.
4. A datasheet gives $V_{GS(th)}$ = 2 V. Is that MOSFET fully on with 3.3 V on its gate?
5. A MOSFET with $R_{DS(on)}$ = 0.05 Ω carries 3 A. How much heat does it make?
6. Which way round does a flyback diode go, and what does it protect?
7. A motor's winding measures 6 Ω. What current does it draw at the moment it starts from 12 V?
8. What do the series gate resistor and the gate pull-down each do?

## 12. Answers

1. 20 mA recommended, 40 mA absolute maximum, and 200 mA for all the pins together.
2. The transistor's control terminal is driven relative to ground, which is what a pin's output is.
3. $I_B ≈ 15 mA$ and $R_B = (5 − 0.7) / 0.015 ≈ 287 Ω$: use 270 Ω.
4. Not necessarily. The threshold is where conduction only begins; check $R_{DS(on)}$ at 2.5 V or 3.3 V in the datasheet.
5. $P = 3^2 × 0.05 = 0.45 W$.
6. Across the coil, cathode to the supply side. It protects the transistor from the voltage spike when the coil is switched off.
7. $I = 12 / 6 = 2 A$.
8. The series resistor limits the current that charges the gate and damps ringing; the pull-down keeps the MOSFET off while the pin is floating.

## 13. Before moving on

[] I never drive a load straight from a pin
[] I wire low-side switches with a common ground
[] I can size a BJT switch with a forced gain of 10
[] I choose logic-level MOSFETs by $R_{DS(on)}$ at my gate voltage
[] I fit a gate resistor, a gate pull-down and a flyback diode every time
[] I size switches and supplies for a motor's stall current
[] I use a driver chip for direction, and give servos their own supply
[] I keep load current out of the logic ground

## 14. Programs to build

++ Switch a 12 V LED strip or fan from an Arduino with a logic-level MOSFET, and fade it with analogWrite.
++ Drive a relay from a pin through a 2N3904, with a flyback diode, and measure the coil current.
++ Measure a small motor's winding resistance, calculate its stall current, then measure the current while you hold the shaft for a moment.
++ Run a motor forwards and backwards with a DRV8833 or TB6612FNG breakout.
++ Build the fan controller from section 9 and find the lowest duty cycle that still starts the fan.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: Electricity 3 — Powering a project

Power pins, batteries, runtime, lithium safety, regulators, protection and decoupling.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Current limit of the Uno's 3.3V pin | 50 mA | 50mA, 50 | Power sources |
| Recommended input range for an Uno's VIN or barrel jack | 7 to 12 V | 7-12 V, 7 to 12, 7-12V | Power sources |
| Should a motor be powered from the Uno's 5V pin? | No | no | Power sources |
| Nominal voltage of one Li-ion cell | 3.7 V | 3.7, 3.7V | Batteries |
| Full-charge voltage of one Li-ion cell | 4.2 V | 4.2, 4.2V | Batteries |
| What do cells in series add? | Their voltages | voltage, voltages | Batteries |
| Runtime of 2400 mAh at 60 mA, with an 80% margin | 32 hours | 32 h, 32 | Batteries |
| Why does a battery's voltage fall when the load current rises? | Its internal resistance drops part of the voltage inside it |  | Batteries |
| Lowest voltage to discharge a Li-ion cell to | About 3.0 V | 3.0 V, 3 V, 3.0 | Lithium safety |
| What should you charge a single lithium cell with? | A proper lithium charger, such as a TP4056 module with protection |  | Lithium safety |
| Write the formula for the heat in a linear regulator | $P = (V_in − V_out) × I$, the whole dropped voltage times the current |  | Linear regulators |
| Typical dropout of a 7805 | About 2 V | 2 V, 2V, 2 | Linear regulators |
| Best possible efficiency of a linear regulator | $V_out / V_in$ | Vout/Vin, Vout / Vin | Linear regulators |
| Write the formula for a chip's junction temperature | $T_j = T_a + P × θ_JA$: ambient plus watts times the thermal resistance |  | Linear regulators |
| Typical efficiency of a switching regulator | 80 to 95% | 80-95%, 90%, 80 to 95 | Switching regulators |
| Regulator that steps a voltage up | A boost converter | boost, boost converter | Switching regulators |
| Drawback of a switching regulator for audio | Switching noise | noise, ripple, switching ripple | Switching regulators |
| Part that blocks reversed power with about 0.3 V of drop | A Schottky diode | Schottky, schottky diode, 1N5817 | Protection and decoupling |
| Capacitor placed at every IC's supply pins | 100 nF ceramic | 100 nF, 100nF, 0.1 uF, 0.1 µF | Protection and decoupling |
| Which current sets battery life: average or peak? | Average | the average | Measuring and choosing |
| Where does a meter go to measure current? | In series | series, in series with the supply | Measuring and choosing |


---


## Deck: Electricity 4 — Driving loads

Pin limits, low-side switches, BJTs and MOSFETs, flyback diodes, relays, motors and wiring.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Recommended current from one Uno I/O pin | 20 mA | 20mA, 20 | Pins and low-side switches |
| Where does a low-side switch sit? | Between the load and ground | between load and ground, on the ground side | Pins and low-side switches |
| What must the load supply and the microcontroller share? | A common ground | ground, common ground, a ground | Pins and low-side switches |
| Base current rule for a saturated BJT switch | $I_B ≈ I_C / 10$ | Ic/10, IC/10, a tenth of Ic | BJT switches |
| Base resistor for 7 mA from a 5 V pin | About 614 Ω, use 560 Ω | 560, 560 ohms, 614, 620 | BJT switches |
| Collector current limit of a 2N3904 | 200 mA | 200mA, 200 | BJT switches |
| What does a MOSFET's threshold voltage tell you? | Where it only just starts to conduct |  | MOSFET switches |
| Gate voltage at which to read $R_{DS(on)}$ for a 5 V Arduino | 4.5 V | 4.5, 4.5V | MOSFET switches |
| Write the formula for the heat in a MOSFET that is fully on | $P = I^2 R_{DS(on)}$, with the on-resistance at your gate voltage |  | MOSFET switches |
| Why fit a pull-down from gate to source? | It keeps the MOSFET off while the pin floats at reset |  | MOSFET switches |
| Which way round does a flyback diode go? | Cathode to the supply side | cathode to supply, cathode to the positive | Coils and flyback |
| Which diode suits a motor switched with PWM? | A fast Schottky such as the 1N5819 | Schottky, 1N5819 | Coils and flyback |
| Typical coil current of a 5 V relay | About 70 mA | 70 mA, 70mA, 70 | Coils and flyback |
| What limits a DC motor's current at the moment it starts? | Only its winding resistance |  | Motors |
| Stall current of a 6 Ω motor on 12 V | 2 A | 2, 2A | Motors |
| Circuit that lets a motor run in both directions | An H-bridge | H-bridge, H bridge | Motors |
| What pulse does a servo expect, and how often? | 1 to 2 ms every 20 ms | 1-2 ms every 20 ms | Motors |
| Transistor for a high-side switch | A P-channel MOSFET | P-channel MOSFET, P-channel, PMOS | High-side and wiring |
| What holds a high-side P-channel MOSFET off? | A pull-up from gate to source | pull-up, a pull-up resistor | High-side and wiring |
| Where should load ground and logic ground join? | At one point near the supply | one point, at one point, star point | High-side and wiring |
| In the fan controller, which way does the flyback diode's cathode face? | Towards +12 V | to +12 V, +12 V, the supply, to the supply | Worked fan controller |
| analogWrite value for about half speed | 128 | 127, 127 or 128 | Worked fan controller |
| Why find the lowest duty cycle that still starts a fan? | Below it some fans stall instead of turning |  | Worked fan controller |
