# Study Material — Electronics (Electricity 5)

Electricity 5, op-amps. Module maps, prerequisites and questions are in
structure_electronics.md. See AUTHORING.md.


# PART 1 — LESSONS


---


## Electricity 5 — Op-Amps: Buffers, Gain & Filters

*Lesson version 1*

!! FULL LESSON. Covers what an op-amp is, the two rules that analyse almost every circuit, the voltage follower, non-inverting and inverting amplifiers, the mixer, running from a single supply with a virtual ground and coupling capacitors, real limits (output swing, input range, gain-bandwidth, slew rate), choosing a part, simple active filters, decoupling and pinouts, and a worked preamp that feeds a bass pickup into an Arduino. Pairs with the "Electricity 5" deck. Budget about 2.5 hours. Assumes Electricity 1 and Electricity 2.

An op-amp is the most useful analog part you can own. With two resistors it becomes a buffer, an amplifier with exactly the gain you choose, a mixer or a filter. Every bass preamp, effects pedal and sensor amplifier in the following lessons is built from the handful of circuits here.

## 1. What an op-amp is

An **operational amplifier** has two inputs, marked + (non-inverting) and − (inverting), one output, and two supply pins. It amplifies the difference between its inputs by an enormous amount, typically 100,000 to over a million:

@@@ math
V_out = A (V_{+} − V_{−})     with A around 10^5 to 10^6
@@@

That gain is far too large and too unpredictable to use directly. Instead, part of the output is fed back to the − input. This **negative feedback** trades the huge gain for a smaller one set by resistors alone, which is what makes op-amp circuits so dependable.

## 2. The two rules

With negative feedback in place, two rules describe almost every op-amp circuit:

1. **No current flows into either input.** Real inputs draw nano- or picoamps, which you can ignore.
2. **The output does whatever it takes to make the two inputs equal.** It drives the − input until $V_{−} = V_{+}$.

The second rule only holds while the output can do what it is asked. An output cannot go beyond its supply rails, and in practice not quite to them, so when a circuit asks for more, the output simply clips there (section 7).

## 3. The voltage follower

Connect the output straight to the − input, and the signal to the + input. Rule 2 forces the output to equal the input:

@@@ math
V_out = V_in
@@@

A gain of one sounds useless, but the follower's value is in what it does to impedance. Its input draws almost nothing, so it does not load whatever drives it; its output can drive a load hundreds of times heavier. That is a **buffer**.

### Worked example: a divider that sags under load

A 10k and 10k divider makes 2.5 V from 5 V. Connect a 1k load and the bottom half becomes 10k in parallel with 1k (Electricity 1, Kirchhoff and dividers):

@@@ math
Loaded: R_bottom = 10k × 1k / (10k + 1k) = 909 Ω
V_out = 5 × 909 / (10000 + 909) = 0.42 V     instead of 2.5 V
With a follower: V_out = 2.5 V     the divider only feeds the op-amp's input
@@@

The same thing happens to a bass pickup driving a long cable, and a buffer is the cure there too (Bass 3).

## 4. The non-inverting amplifier

Feed the output back to the − input through a divider, $R_f$ on top and $R_g$ to ground. The − input sees a fraction of the output, and rule 2 makes that fraction equal the input:

@@@ math
V_{−} = V_out × R_g / (R_f + R_g)     the feedback divider
V_{−} = V_in     rule 2
G = V_out / V_in = 1 + R_f / R_g
@@@

The gain is always at least 1, the output is in phase with the input, and the input impedance stays very high. With $R_f$ = 100k and $R_g$ = 10k, $G = 1 + 100/10 = 11$.

## 5. The inverting amplifier and the mixer

Tie the + input to ground and feed the signal into the − input through $R_in$, with $R_f$ from output back to the − input. Rule 2 holds the − input at 0 V, a **virtual ground**, so the input current is set by $R_in$ alone, and all of it flows on through $R_f$:

@@@ math
I = V_in / R_in
V_out = −I R_f
G = −R_f / R_in
@@@

The minus sign means the output is upside down, inverted. The gain can be less than one, which makes this stage useful as an attenuator, but its input impedance is only $R_in$, so it loads whatever drives it.

### The mixer

Because the − input sits at a virtual ground, several inputs can each feed it through their own resistor without disturbing one another. The output is their weighted sum, inverted:

@@@ math
V_out = −R_f (V_1 / R_1 + V_2 / R_2)
@@@

With all the resistors equal, it simply adds the signals. That is how a mixer, or a blend between a clean and an effected signal, works.

## 6. Running from one supply

Op-amps are drawn with a positive and a negative supply, so that a signal can swing either side of 0 V. A battery-powered project has only one supply, so you make a middle point and treat it as the signal's zero:

- **The virtual ground**, $V_mid$: two equal resistors from the supply to ground, 10k to 100k each, with 10 to 47 µF from their junction to ground to hold it steady. From 9 V it sits at 4.5 V.
- **An input coupling capacitor** blocks DC, and a **bias resistor** from the + input to $V_mid$ centres the signal on 4.5 V.
- **The gain resistor** $R_g$ goes to $V_mid$ through a capacitor, so the stage has a gain of one at DC and does not amplify the bias.
- **An output coupling capacitor** removes the 4.5 V before the next stage, with a resistor to ground after it so the output sits at 0 V.

Every coupling capacitor makes a high-pass filter with the resistance it feeds (Electricity 2, Filters):

@@@ math
f_c = 1 / (2π R C)
For 100 nF into 1 MΩ: f_c = 1 / (2π × 1M × 100n) = 1.6 Hz     well below a bass's lowest note, 41 Hz
@@@

Choose each one ten times or more below the lowest frequency you care about. For bass that means a few hertz, not the 20 Hz you would use for a voice.

## 7. Real op-amps and their limits

- **Output swing.** Many op-amps cannot get within 1 to 2 V of either rail. A TL072 on 9 V swings roughly from 1.5 V to 7.5 V, so about 3 V either side of 4.5 V before it clips. **Rail-to-rail** parts get within millivolts.
- **Input range.** Each part has a range of input voltages it handles properly. Some, such as the TL072, misbehave badly when an input goes near the negative rail, which is one more reason to bias signals at $V_mid$.
- **Gain-bandwidth product.** The gain falls as the frequency rises. The product of gain and bandwidth is roughly constant:

@@@ math
f_max ≈ GBW / G
TL072 at a gain of 100: f_max ≈ 3 MHz / 100 = 30 kHz
@@@

- **Slew rate**, in volts per microsecond, is how fast the output can move. A slow part cannot swing a large, high-frequency signal:

@@@ math
f = SR / (2π V_peak)     the highest full-swing frequency
LM358 at 3 V peak: f = 0.3 V/µs / (2π × 3 V) = 16 kHz     it starts to distort the treble
TL072 at 3 V peak: f = 13 V/µs / (2π × 3 V) = 690 kHz     no problem at all
@@@

- **Noise and supply current** are in the datasheet's typical characteristics. Low noise matters for small signals; low current matters on batteries.

## 8. Choosing a part

@@@
part      what it is good for                                     notes
TL072     audio, pedals, bass preamps                             JFET inputs, 3 MHz, 13 V/µs, about 1.4 mA per amplifier
TL062     battery preamps                                         low power: about 0.2 mA per amplifier, noisier
NE5532    low-noise audio, driving heavier loads and headphones   10 MHz, about 8 mA for the pair
MCP6002   3.3 V and 5 V microcontroller projects                  rail-to-rail in and out, 1.8 to 6 V supply, 1 MHz
LM358     slow DC work: sensors, battery monitors                 input range includes ground; poor for audio
@@@

All five come as dual op-amps in an 8-pin package with the same pinout, so swapping one for another is usually just a matter of checking the supply range.

## 9. Active filters

An op-amp makes a filter whose corner does not move when you load it.

- **A buffered RC filter**: any RC low-pass or high-pass followed by a follower. The filter sees only the op-amp's input, so its corner stays exactly where you calculated.
- **A capacitor across $R_f$** in an inverting stage makes a low-pass with gain, $f_c = 1 / (2π R_f C_f)$. Above the corner the gain keeps falling.
- **The same capacitor in a non-inverting stage** only brings the gain down to 1, never below, so it tames the treble without removing it.
- **A capacitor in series with $R_g$** makes the gain rise only above $f_c = 1 / (2π R_g C_g)$: a treble boost.

One RC section rolls off at 20 dB per decade. Two-pole designs such as the Sallen–Key give 40 dB per decade from a single op-amp; take their values from a filter calculator and check them with an AC analysis (LTspice 2).

## 10. Decoupling, pinouts and spare sections

- **Decouple** every op-amp with 100 nF across its supply pins, right at the chip (Electricity 3).
- **The standard dual pinout**, looking at the top with the notch to the left:

@@@
pin 1  output A       pin 8  V+
pin 2  input A −      pin 7  output B
pin 3  input A +      pin 6  input B −
pin 4  V− or ground   pin 5  input B +
@@@

- **Unused sections** must not float: wire a spare op-amp as a follower with its + input tied to $V_mid$. A floating section can oscillate and inject noise into its neighbour.
- **Capacitive loads**, such as a long cable, can make an op-amp oscillate. A 100 Ω resistor in series with the output isolates them.

## 11. Worked design: a pickup into an Arduino

A bass pickup gives a few hundred millivolts centred on 0 V. An Arduino's analog input reads 0 to 5 V (C++ 7). To use the pickup's signal, for a tuner say, it has to be amplified and centred on 2.5 V.

- **Op-amp**: an MCP6002, rail-to-rail on the Arduino's 5 V.
- **Virtual ground**: two 100k resistors and 10 µF make $V_mid$ = 2.5 V.
- **Input**: 100 nF in series, then 1 MΩ to $V_mid$. That is a light load for the pickup, with a 1.6 Hz corner.
- **Gain**: a non-inverting stage with $R_f$ = 100k and $R_g$ = 10k in series with 10 µF to $V_mid$.
- **Treble**: 1 nF across $R_f$ keeps high-frequency noise out of the measurement.

@@@ math
G = 1 + 100k / 10k = 11
Gain corner: f = 1 / (2π × 10k × 10µ) = 1.6 Hz
Treble roll-off: f = 1 / (2π × 100k × 1n) = 1.6 kHz     the gain falls back towards 1 above this
Output: 2.5 V ± 11 × 0.2 V = 0.3 V to 4.7 V     a 0.2 V peak note fills the ADC's range
@@@

The output goes straight to A0, which reads about 512 with no note playing. A hard pluck clips at the rails, which does not matter for finding a note's pitch.

## 12. Common mistakes

- **No DC path to an input.** An input with only a capacitor feeding it drifts until the output sticks at a rail. Every input needs a bias resistor.
- **Using the 0 V rail as the signal's zero on a single supply.** Half of every wave is cut off. Bias at $V_mid$.
- **Expecting the output to reach the rails.** Check the datasheet's output swing, or use a rail-to-rail part.
- **Coupling capacitors too small for bass.** A 20 Hz corner takes several decibels off a low E at 41 Hz.
- **No decoupling, or a floating spare section.** Oscillation, hiss and strange readings.
- **The wrong pinout.** Nearly all duals share one, but check the datasheet before soldering.

## 13. Practice

1. State the two rules for an op-amp with negative feedback.
2. Why does a voltage follower help when a signal source is loaded?
3. What is the gain of a non-inverting amplifier with $R_f$ = 47k and $R_g$ = 4.7k?
4. An inverting amplifier has $R_in$ = 10k and $R_f$ = 22k. What is its gain, and what is its input impedance?
5. How do you make a virtual ground from a 9 V battery?
6. A 1 µF coupling capacitor feeds a 100k input. Is its corner low enough for bass?
7. What bandwidth does a 1 MHz GBW op-amp have at a gain of 20?
8. Why should a spare op-amp section never be left floating?

## 14. Answers

1. No current flows into the inputs, and the output drives the − input until the two inputs are equal.
2. Its input draws almost no current, so it does not load the source, and its output can drive a much heavier load.
3. $G = 1 + 47/4.7 = 11$.
4. $G = −22/10 = −2.2$, and the input impedance is $R_in$, 10 kΩ.
5. Two equal resistors from 9 V to ground, with 10 to 47 µF from their junction to ground. The junction sits at 4.5 V.
6. $f_c = 1 / (2π × 100k × 1µ) = 1.6 Hz$, far below 41 Hz: yes.
7. $f_max ≈ 1 MHz / 20 = 50 kHz$.
8. A floating section can oscillate and inject noise into the section beside it. Wire it as a follower tied to $V_mid$.

## 15. Before moving on

[] I can analyse a circuit with the two op-amp rules
[] I use a follower wherever a signal must not be loaded
[] I can design non-inverting and inverting stages for a chosen gain
[] I can mix signals with a summing amplifier
[] I can run an op-amp from one supply with a virtual ground and coupling capacitors
[] I choose coupling capacitors whose corners sit well below 41 Hz for bass
[] I check output swing, input range, gain-bandwidth and slew rate in the datasheet
[] I decouple every op-amp and tie off spare sections

## 16. Programs to build

++ Build the loaded divider from section 3 on a breadboard, measure it with and without a follower, and compare with the calculation.
++ Build a non-inverting stage with a gain of 11 from a single 9 V supply, feed it a small sine from a signal generator or your phone, and look at the output with an oscilloscope or the Arduino.
++ Simulate the same stage in LTspice (LTspice 2) and step the input coupling capacitor through 10n, 100n and 1µ to see the low-frequency corner move.
++ Build the pickup preamp from section 11, plug a bass into it, and print A0's readings to the Serial Plotter while you play a note.
++ Mix two signals with a summing amplifier and confirm the output is their inverted sum.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: Electricity 5 — Op-amps

The two rules, followers, gain stages, mixers, single supplies, limits, parts and filters.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| What does an op-amp amplify? | The difference between its two inputs | the difference between its inputs, the difference | The two rules |
| How much current flows into an op-amp's inputs, by rule 1? | None | none, zero, 0 | The two rules |
| With negative feedback, what does the output do to the two inputs? | Makes them equal | makes them equal, equalises them | The two rules |
| Gain of a voltage follower | 1 | one, unity | Buffers |
| Why is a follower called a buffer? | It does not load its source, and can drive a heavy load |  | Buffers |
| Gain of a non-inverting amplifier | $1 + R_f / R_g$ | 1 + Rf/Rg, 1+Rf/Rg | Gain stages |
| Gain of an inverting amplifier | $−R_f / R_in$ | -Rf/Rin, -Rf/R1 | Gain stages |
| Input impedance of an inverting amplifier | $R_in$ | Rin, the input resistor | Gain stages |
| Gain of a non-inverting stage with 100k and 10k | 11 | eleven | Gain stages |
| Circuit that adds several signals with an op-amp | A summing amplifier | summing amplifier, a mixer, mixer | Gain stages |
| Voltage of a virtual ground from a 9 V supply | 4.5 V | 4.5, 4.5V | One supply |
| Corner of 100 nF feeding 1 MΩ | 1.6 Hz | 1.6, 1.59 Hz | One supply |
| Why must every op-amp input have a bias resistor? | Without a DC path the input drifts and the output sticks at a rail |  | One supply |
| Approximate bandwidth from gain-bandwidth product | $GBW / G$ | GBW/G, GBW / gain | Real limits |
| Op-amp output that can swing to within millivolts of the supplies | Rail-to-rail | rail to rail, rail-to-rail output | Real limits |
| Slew rate of a TL072 | 13 V/µs | 13 V/us, 13 | Real limits |
| Dual op-amp for 5 V Arduino projects, rail-to-rail | MCP6002 | the MCP6002 | Real limits |
| Roll-off of one RC section | 20 dB per decade | 20 dB/decade, 20 dB, 6 dB per octave | Active filters |
| What does a capacitor across Rf do in a non-inverting stage? | Brings the gain down towards 1 at high frequencies |  | Active filters |
| Pin 8 of a standard dual op-amp | V+ | positive supply, V+ supply | Building it right |
| What should you do with an unused op-amp section? | Wire it as a follower tied to the virtual ground |  | Building it right |
| Gain of the worked pickup preamp | 11 | eleven | Building it right |
