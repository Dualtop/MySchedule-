# Study Material — Bass Electronics (Bass 4 and 5)

Bass 4 (a pedal) and Bass 5 (amps, DI and headphones). Module maps,
prerequisites and questions are in structure_bass.md. See AUTHORING.md.


# PART 1 — LESSONS


---


## Bass 4 — Building a Bass Pedal: Overdrive with a Clean Blend

*Lesson version 1*

!! FULL LESSON. Covers what a pedal is made of, 9 V pedal power with reverse-polarity protection, true bypass with a 3PDT footswitch and its LED, why distortion on bass needs a clean blend, the input buffer, a gain stage with soft diode clipping, a tone control after the distortion, the blend and level controls, simulating the circuit, building it into a box, and testing it. Pairs with the "Bass 4" deck. Budget about 3 hours, plus building time. Do Bass 3 and Electricity 5 first.

A pedal is a small, self-contained circuit in a metal box with a footswitch: everything from Bass 3 and Electricity 5, built so it can be stamped on. This lesson designs an overdrive for bass with a clean blend, because the obvious way to distort a bass, the way guitar pedals do it, throws away the low end that makes it a bass.

## 1. What a pedal is made of

@@@
input jack ── footswitch ── circuit ── footswitch ── output jack
                  │                         │
               bypass ──────────────────────┘
power jack ── protection ── circuit          LED ── footswitch
@@@

An input and an output jack, a footswitch that routes the signal through the circuit or around it, an LED that shows which, a DC power jack, and the circuit board, all in a die-cast aluminium box. The metal box is also the shield, so it must be connected to ground through the jacks.

## 2. Pedal power

The near-universal standard is **9 V DC on a 2.1 mm barrel, centre negative**: the pin in the middle is ground and the outside of the barrel is +9 V. That is the opposite of most other DC gear, so never assume.

- **Reverse-polarity protection**: a 1N5817 Schottky diode in series with the +9 V, dropping about 0.3 V (Electricity 3).
- **Bulk and decoupling**: 100 µF and 100 nF across the supply on the board.
- **Virtual ground**: two 10k resistors and 47 µF make $V_mid$ = 4.5 V (Electricity 5, One supply). Mains-powered, the extra current of a lower-value divider does not matter.
- **Current**: this pedal draws about 8 mA, mostly the four op-amps and the LED.

A battery can power it too, switched by a stereo input jack exactly as in Bass 3: $t ≈ 0.8 × 500 / 8 = 50 h$. On a pedalboard, several pedals chained from one supply share a ground and can hum; isolated multi-output supplies cure that.

## 3. True bypass with a 3PDT footswitch

A **3PDT** footswitch has three poles, each switching between two contacts, all changing together when you stamp on it:

- **Pole 1** connects the input jack either to the circuit's input or to the bypass path.
- **Pole 2** connects the output jack either to the circuit's output or to the bypass path.
- **Pole 3** switches the LED on and off.

In bypass the input jack is wired straight to the output jack, with nothing of the circuit in the way: **true bypass**. Many wirings also ground the circuit's input while it is bypassed, which stops it picking up noise.

The LED runs from 9 V through a resistor: $R = (9 − 2) / 0.0015 ≈ 4.7 kΩ$ for about 1.5 mA, which is plenty for a modern LED. Lug numbering varies between switches, so wire from a diagram for the one you have, then check every pole with a meter in both positions before anything else is connected.

## 4. Why distortion needs a clean blend on bass

Distortion clips the waveform, which adds harmonics and squashes the peaks. On a guitar that just sounds dirty. On a bass it also thins the sound: the clipped signal carries much less of its fundamental, so the low E's 41 Hz weight disappears and the bass drops out of the band.

The cure is to keep a clean copy of the signal and mix it back in: a **clean blend**. The distorted path adds grit and the clean path keeps the low end.

!! The two paths must be in phase. If one of them is inverted, mixing them cancels exactly the low frequencies you wanted to keep. Every stage in this design is non-inverting for that reason.

## 5. The input buffer

The first op-amp is a voltage follower (Electricity 5, Buffers): 100 nF in, 1 MΩ to $V_mid$, a light load on the bass and a corner at 1.6 Hz. Its low-impedance output feeds both paths, the clean one and the distortion, without either loading the other.

## 6. The gain stage with soft clipping

The second op-amp is a non-inverting stage whose gain is set by a pot, with clipping diodes across its feedback resistor:

@@@ math
Low corner, 4.7k with 4.7 µF: f = 1 / (2π × 4.7k × 4.7µ) = 7.2 Hz     the low E keeps its weight
Gain, 4.7k plus a 500k pot over 4.7k: G = 1 + R_f / R_g = 2 to 108     6 dB to 41 dB
Treble limit, 100 pF at full gain: f = 1 / (2π × 504.7k × 100p) = 3.2 kHz     tames the fizz
@@@

Two 1N4148 diodes, in parallel and pointing opposite ways, also sit across $R_f$. While the voltage across $R_f$ is under about 0.6 V they do nothing. Above that they conduct and hold it there (Electricity 1, Semiconductor parts), so the output can never get more than about 0.6 V away from the input:

@@@ math
V_out ≈ V_in + V_clip     where V_clip can never exceed about ±0.6 V
@@@

This is **soft clipping**. The clipped part rounds off gradually, and the clean input still passes through underneath it, which already keeps some low end. Red LEDs in place of the 1N4148s clip at about ±1.8 V instead: louder and more open.

## 7. Tone after the distortion

Clipping makes a lot of high harmonics, some of them harsh. A simple passive low-pass after the gain stage trims them: a 1k resistor and a 10k pot in series, then 22 nF to $V_mid$.

@@@ math
Pot at 0: f_c = 1 / (2π × 1k × 22n) = 7.2 kHz     bright
Pot at 10k: f_c = 1 / (2π × 11k × 22n) = 660 Hz     dark and smooth
@@@

## 8. Blend and level

- **Blend**: a 100k linear pot with the clean signal, from the input buffer, on one end and the distorted signal, after the tone control, on the other. Its wiper picks any mix between them.
- **Output buffer**: the third op-amp, a follower, takes the wiper's signal, so the level control and the cable do not load the blend.
- **Level**: a 10k audio pot at the output buffer, then 100 Ω, 10 µF, and the output jack.

Three op-amps are needed, so use a TL074 quad or two TL072s, and tie the spare section off as a follower to $V_mid$ (Electricity 5).

## 9. Simulate it first

Put the gain stage into LTspice before you buy anything (LTspice 1 and LTspice 2):

- A voltage source with `SINE(4.5 0.3 41)`: a 0.3 V low E riding on the 4.5 V virtual ground, and a separate 4.5 V source for $V_mid$.
- Two `D` symbols for the clipping diodes, changed to 1N4148 with Pick New Diode.
- An op-amp model. LTspice's own library is Analog Devices parts plus a universal op-amp; for the TL072 itself, include the manufacturer's model (LTspice 2, Models and convergence).
- `.tran 100m`, and `.step` the gain pot through 1k, 50k and 500k to watch the clipping arrive.

Then run an AC analysis on the tone control alone and read its corner at both ends of the pot.

## 10. Building it

- **Board**: stripboard, or a small PCB designed in Fusion and ordered (Fusion 1 to 3).
- **Off-board parts**: the jacks, the DC jack, the footswitch and the pots mount on the box and are wired to the board. Plan the layout on paper at full size, check that the jacks, the DC jack and the pots do not collide inside, then mark and drill.
- **Box**: a die-cast aluminium box of the common 125B size holds this circuit comfortably.
- **Ground**: the jacks' sleeves connect the box to ground. Keep the input wiring short and away from the output.

## 11. Testing and debugging

Before plugging in a bass, with the power on:

1. **Current**: about 8 mA. Much more means a short or a part in backwards: switch off and look.
2. **Bias**: 4.5 V at $V_mid$ and at the output of every op-amp. An output stuck at 0 V or 9 V points at a missing bias resistor or a wiring fault around that stage.
3. **Bypass**: with the pedal off, the bass should sound exactly as it does without the pedal. If not, the footswitch wiring is wrong.

Then trace the signal: an **audio probe**, a 100 nF capacitor in series with a lead into an amp's input, touched on each stage's output in turn, finds the point where the signal stops.

## 12. Common mistakes

- **A centre-positive adapter**, which the series diode fortunately blocks.
- **An inverting stage in one path of the blend**, which cancels the low end.
- **Coupling capacitors too small**, which thin out the clean path before it is even mixed.
- **Footswitch lugs wired from a diagram for a different switch.**
- **No ground on the box**, which makes it an antenna instead of a shield.

## 13. Practice

1. Which way round is the standard 9 V pedal supply, and what protects the circuit if an adapter is the other way round?
2. What three things does a 3PDT footswitch switch in this pedal?
3. Why does plain distortion thin out a bass, and what does a clean blend do about it?
4. Why must both paths of the blend be non-inverting?
5. What is the gain range of the gain stage, in times and in decibels?
6. What do the two 1N4148s across $R_f$ do?
7. Where is the tone control's corner with its pot at 0 and at 10k?
8. Before plugging in a bass, what two measurements tell you the circuit is healthy?

## 14. Answers

1. Centre negative: the centre pin is ground and the barrel is +9 V. A series Schottky diode blocks a reversed supply.
2. The input, the output and the LED.
3. Clipping removes much of the fundamental, so the low notes lose their weight. The clean blend mixes an undistorted copy back in, which keeps the low end.
4. If one path is inverted, mixing cancels the low frequencies the blend is meant to keep.
5. From 2 to 108 times, 6 dB to 41 dB.
6. Above about 0.6 V across $R_f$ they conduct, so the output can never get more than about 0.6 V from the input: soft clipping.
7. 7.2 kHz at 0, and 660 Hz at 10k.
8. The supply current, about 8 mA, and 4.5 V at the virtual ground and every op-amp output.

## 15. Before moving on

[] I can wire 9 V pedal power, centre negative, with reverse protection
[] I can wire and check a 3PDT true-bypass footswitch with an LED
[] I know why bass distortion needs a clean blend, and keep both paths in phase
[] I can design a gain stage with soft clipping and a treble limit
[] I can add a tone control, a blend and a level after it
[] I simulate the circuit before building it
[] I check the current and the bias voltages before plugging in

## 16. Programs to build

++ Simulate the gain stage with its diodes in LTspice, stepping the gain pot, and look at the output waveform at each step.
++ Breadboard the whole pedal from a 9 V supply and set the blend by ear for a low E that keeps its weight at full gain.
++ Swap the 1N4148s for red LEDs and compare the level and the sound.
++ Build the pedal into a 125B box with true bypass, and measure its current and bias voltages before the first plug-in.
++ Design the pedal's PCB in Fusion and order it (Fusion 1 to 3).


---


## Bass 5 — Amps, DI & Headphones: Getting the Signal Out

*Lesson version 1*

!! FULL LESSON. Covers signal levels in dBu and dBV, impedance bridging and why a passive bass needs a high-impedance input, balanced lines and XLR wiring, passive and active DI boxes, ground loops and the ground lift, a headphone practice amp built on the LM386, speaker impedance in series and parallel, and the safety limits of working with amplifiers. Pairs with the "Bass 5" deck. Budget about 2 hours. Do Bass 3 and Electricity 5 first.

A bass's signal ends up in an amplifier, a mixing desk, an audio interface or a pair of headphones, and each expects a particular level and impedance. Get that match right and the bass sounds like itself; get it wrong and the signal is dull, noisy or humming. This lesson covers those connections, and finishes with a practice amp to build.

## 1. Signal levels

Levels are given in decibels against a reference voltage (Electricity 2, Decibels):

@@@ math
dBu = 20 log10(V_rms / 0.775 V)
dBV = 20 log10(V_rms / 1 V)
@@@

@@@
level                         typical                                 used by
mic                           a few millivolts                        microphones, the output of a DI box
instrument                    tens of millivolts to about a volt      a passive bass or guitar
consumer line, −10 dBV        0.316 V RMS                             home audio, many interfaces
pro line, +4 dBu              1.23 V RMS                              mixers, studio gear
speaker                       volts to tens of volts                  an amplifier's output
@@@

## 2. Impedance bridging

A signal passes cleanly when the input it drives has a much higher impedance than the output driving it:

@@@ math
Z_load ≥ 10 × Z_source
@@@

A passive bass's output impedance is its DC resistance at low frequencies, but it rises with frequency because of the pickup's inductance:

@@@ math
At 3 kHz, for a 3 H pickup: X_L = 2π × 3000 × 3 = 57 kΩ
@@@

That is why bass and guitar amplifiers have inputs of about 1 MΩ. Plug a passive bass into a 10 kΩ line input instead and, for the Bass 1 pickup, an AC analysis gives −8 dB at 1 kHz and −15 dB at 3 kHz: a dull, choked sound. Use an instrument (Hi-Z) input, a buffer, an active bass or a DI box.

## 3. Balanced lines

Long cables pick up hum and noise. A **balanced** connection carries the signal on two wires, one the inverse of the other, with a separate shield:

- Noise picked up along the cable arrives equally on both wires.
- The receiver takes the difference between them. The signal doubles and the common noise cancels, which is called **common-mode rejection**.

An XLR connector carries a balanced signal on **pin 2, hot**, and **pin 3, cold**, with **pin 1** as the shield and ground. A balanced TRS jack uses tip for hot, ring for cold and sleeve for ground.

## 4. The DI box

A **DI** (direct injection) box turns a bass's unbalanced, high-impedance signal into a balanced, low-impedance, mic-level one that can run tens of metres to a mixing desk's mic input.

- **A passive DI** is a transformer. A typical turns ratio of 12:1 steps the voltage down by $20 log10(12) = 21.6 dB$ and the impedance by 144:1, so a 1.5 kΩ mic input looks like about 200 kΩ to the bass: a load similar to a 250k pot. No power is needed.
- **An active DI** is a buffer with a 1 MΩ or higher input and a balanced driver (Electricity 5). It loads a passive bass less, and runs on a battery or on **phantom power**, the 48 V a mixing desk can send up the XLR cable.
- **A thru output** passes the original signal on to your amp at the same time.

## 5. Ground loops and the ground lift

When two mains-powered devices, an amp and a mixer say, are connected both by their mains earths and by an audio cable's shield, the two paths make a loop. Mains current induced in that loop flows along the shield and appears as **hum** at 50 or 60 Hz and its harmonics.

A DI's **ground lift** switch disconnects pin 1 of its output from its input's ground, which breaks the loop while the signal still travels on pins 2 and 3.

!! Lift the signal ground only. Never break a mains earth: removing an earth pin or using a "cheater" plug to stop hum turns a fault inside an amplifier into a shock hazard.

## 6. A headphone practice amp

A small amplifier for headphones or a little speaker, built on the LM386, a power amplifier chip in an 8-pin package:

- **Input buffer**: the LM386's input is only about 50 kΩ, too low for a passive bass (section 2), so feed it from a TL072 follower with a 1 MΩ bias resistor, or from the Bass 3 preamp.
- **Volume**: a 10k audio pot between the buffer and the LM386's + input (pin 3); pin 2 to ground.
- **Gain**: 20 with pins 1 and 8 left open, 200 with 10 µF between them. 20 is plenty here.
- **Supply**: 9 V on pin 6, ground on pin 4, with 100 µF and 100 nF across them, and 10 µF from pin 7 to ground, which cleans up supply noise.
- **Output**: the output, pin 5, sits at half the supply, so it needs a coupling capacitor. A 10 Ω resistor in series with 47 nF from pin 5 to ground, the network the datasheet shows, keeps the chip stable.

The coupling capacitor makes a high-pass with the load, and bass needs it low:

@@@ math
Headphones, both earpieces joined, 16 Ω: f = 1 / (2π × 470µ × 16) = 21 Hz     with 470 µF
A small 8 Ω speaker: f = 1 / (2π × 1000µ × 8) = 20 Hz     with 1000 µF
@@@

For stereo headphones, join the jack's tip and ring so both earpieces get the mono signal. With sensitive headphones, a 33 to 100 Ω resistor in series brings the level, and the hiss, down to something comfortable. A small speaker cannot reproduce a low E's 41 Hz with any weight; headphones can, which makes them the better choice for bass practice.

## 7. Speakers and cabinets

Speakers are rated by impedance, usually 4, 8 or 16 Ω, and combine like resistors (Electricity 1, Series and parallel):

@@@ math
In series: Z = Z1 + Z2     two 8 Ω cabinets make 16 Ω
In parallel: Z = Z1 Z2 / (Z1 + Z2)     two 8 Ω cabinets make 4 Ω; a 4 Ω with an 8 Ω makes 2.7 Ω
@@@

- **Never go below the amp's minimum load.** An amp rated for 4 Ω minimum can take one 8 Ω cabinet, or two in parallel, but not a 4 Ω and an 8 Ω together.
- **Lower impedance draws more power** from a solid-state amp, since $P = V^2 / R$ for the same voltage, so check each cabinet's power handling against what the amp delivers into the total load.
- **Use speaker cables for speakers.** An instrument cable's thin conductors and shield are made for tiny signals, not amps of speaker current; Speakon connectors cannot be confused with instrument jacks.

## 8. Safety

- The inside of an amplifier is mains-powered, and a valve (tube) amp holds hundreds of volts on capacitors that stay charged long after it is unplugged. Repairing amplifiers is outside these lessons.
- Never run a valve amp with no speaker connected: its output transformer can be damaged.
- Never connect an amplifier's speaker output to an instrument, line or interface input. Speaker level is far too high; use a DI made for speaker level, or a load box.

## 9. Worked design: a practice setup

**Practising quietly**: bass, then the Bass 3 preamp or a TL072 buffer, then the LM386 headphone amp from section 6. The buffer gives the pickups the 1 MΩ load they expect; the amp's gain of 20 takes a few hundred millivolts to a comfortable headphone level, set by the volume pot.

**Recording**: bass, then an active DI, then an audio interface's mic input. In levels:

@@@ math
Bass: 0.3 V RMS = 20 log10(0.3 / 1) ≈ −10 dBV     about consumer line level, but from a high impedance
Through a 12 to 1 passive DI: 0.3 / 12 = 25 mV ≈ −32 dBV     a normal mic level, so 30 to 40 dB of preamp gain brings it up
@@@

The interface's own Hi-Z instrument input is the other option, and is fine as long as it really is about 1 MΩ.

## 10. Common mistakes

- **A passive bass into a line input**: dull and quiet.
- **Hum cured by lifting a mains earth** instead of the signal ground.
- **Cabinets wired in parallel below the amp's minimum impedance.**
- **An instrument cable used as a speaker cable.**
- **A coupling capacitor sized for a voice**, which takes the low notes out of the practice amp.

## 11. Practice

1. Convert +4 dBu and −10 dBV to RMS volts.
2. Why does a passive bass need an input of about 1 MΩ?
3. What does a balanced line cancel, and how?
4. Which XLR pin is hot, which is cold, and which is ground?
5. What does a 12:1 passive DI do to the level, and roughly what load does it put on the bass?
6. What does a ground lift disconnect, and what must never be disconnected?
7. What coupling capacitor does the LM386 amp need to keep a low E into 16 Ω headphones?
8. Two 8 Ω cabinets in parallel: what load does the amp see?

## 12. Answers

1. $0.775 × 10^(4/20) = 1.23 V$, and $10^(−10/20) = 0.316 V$.
2. Its output impedance rises with frequency, to tens of kilohms in the treble, so a lower input impedance cuts the highs.
3. Noise picked up equally on both wires. The receiver takes the difference between the wires, so the signal adds and the common noise cancels.
4. Pin 2 is hot, pin 3 cold, pin 1 ground.
5. It steps the level down by about 21.6 dB, and loads the bass with roughly 200 kΩ.
6. The signal ground between its input and output, on pin 1. Never a mains earth.
7. 470 µF, which puts the corner at about 21 Hz.
8. 4 Ω.

## 13. Before moving on

[] I can convert between dBu, dBV and volts
[] I match impedances with the ten-times rule, and use Hi-Z inputs for a passive bass
[] I know how balanced lines reject noise, and how XLR is wired
[] I can choose a passive or active DI and use its ground lift safely
[] I can build a headphone practice amp with a buffer and correctly sized capacitors
[] I can work out a speaker load in series and in parallel, and respect the amp's minimum
[] I stay out of amplifier internals and never connect speaker outputs to inputs

## 14. Programs to build

++ Build the LM386 practice amp from section 6 with a TL072 input buffer, and practise through it on headphones.
++ Plug a passive bass into a line input and an instrument input of the same interface, record the same note, and compare the spectra in Python (Bridge 3).
++ Build an active DI from a TL072 buffer and a balanced output stage, and check its output with an oscilloscope or the Arduino.
++ Work out the load and the power for every combination of the speaker cabinets you own or plan to buy, against your amp's ratings.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: Bass 4 — Building a pedal

Pedal power, true bypass, clean blend, buffering, soft clipping, tone, blend and testing.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Standard pedal supply | 9 V DC, centre negative | 9 V centre negative, 9V centre negative | Power for pedals |
| Which part of a centre-negative barrel is +9 V? | The outside of the barrel | the outside, outside, the sleeve | Power for pedals |
| What protects a pedal from a reversed adapter? | A series Schottky diode | Schottky, series diode, 1N5817 | Power for pedals |
| Number of poles on a true-bypass footswitch with an LED | 3 | three, 3PDT | True bypass |
| What connects the input jack to the output jack when bypassed? | The bypass wire, through the footswitch | the footswitch, a wire, the bypass | True bypass |
| LED resistor for 1.5 mA from 9 V | About 4.7 kΩ | 4.7k, 4.7 kΩ, 4k7 | True bypass |
| Why does distortion thin out a bass? | Clipping removes much of the fundamental, so the lows lose weight |  | Distortion on bass |
| What does a clean blend mix back in? | An undistorted copy of the signal | the clean signal, clean signal | Distortion on bass |
| What happens if one path of a blend is inverted? | The low frequencies cancel | the lows cancel, low end cancels | Distortion on bass |
| What does the input buffer feed? | Both the clean and the distorted paths | both paths, both | Distortion on bass |
| Gain range of the worked gain stage | 2 to 108 | 2-108, 6 dB to 41 dB | Gain and clipping |
| Diodes used for soft clipping | Two 1N4148s, back to back | 1N4148, 1N4148s | Gain and clipping |
| Roughly how far can the output get from the input with silicon clipping diodes? | About 0.6 V | 0.6 V, 0.6, 0.7 V | Gain and clipping |
| What does 100 pF across Rf do? | Limits the treble at high gain | tames fizz, cuts treble | Gain and clipping |
| Tone corner with the 10k pot fully in | About 660 Hz | 660 Hz, 660 | Gain and clipping |
| Pot taper for a blend control | Linear | linear, B | Blend and level |
| Why does an output buffer follow the blend pot? | So the level control and cable do not load the blend |  | Blend and level |
| Op-amp chip with four sections for this pedal | TL074 | a TL074, two TL072s | Blend and level |
| Current the worked pedal draws | About 8 mA | 8 mA, 8mA, 8 | Simulate, build, test |
| Voltage at every op-amp output before plugging in | 4.5 V | 4.5, 4.5V, half the supply | Simulate, build, test |
| Tool that finds where a signal stops in a circuit | An audio probe | audio probe, a probe | Simulate, build, test |


---


## Deck: Bass 5 — Amps, DI & headphones

Levels, bridging, balanced lines, DI boxes, ground loops, a practice amp, speakers and safety.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| RMS voltage of +4 dBu | 1.23 V | 1.23, 1.228 V, 1.23V | Levels and impedance |
| RMS voltage of −10 dBV | 0.316 V | 0.316, 0.32 V, 316 mV | Levels and impedance |
| Reference voltage for dBu | 0.775 V RMS | 0.775 V, 0.775 | Levels and impedance |
| What is the impedance bridging rule? | The load should be at least ten times the source impedance |  | Levels and impedance |
| Input impedance of a bass amp's input | About 1 MΩ | 1 MΩ, 1M, 1 megohm, 1 Meg | Levels and impedance |
| What happens to a passive bass plugged into a 10 kΩ line input? | It loses treble and sounds dull and quiet |  | Levels and impedance |
| XLR pin that carries the hot signal | Pin 2 | 2 | Balanced lines and DI |
| XLR pin for ground | Pin 1 | 1 | Balanced lines and DI |
| What lets a balanced line reject noise? | Common-mode rejection | common mode rejection, subtracting the two wires | Balanced lines and DI |
| Level change through a 12:1 DI transformer | About −21.6 dB | -21.6 dB, 21.6 dB, -22 dB | Balanced lines and DI |
| Power an active DI can take from a mixing desk | Phantom power, 48 V | phantom power, phantom, 48 V | Balanced lines and DI |
| What does a ground lift disconnect? | The signal ground, pin 1 of the output | pin 1, the signal ground | Balanced lines and DI |
| Should you ever remove a mains earth to stop hum? | No | no, never | Balanced lines and DI |
| Input impedance of an LM386 | About 50 kΩ | 50k, 50 kΩ, 50 | Headphone amp |
| LM386 gain with pins 1 and 8 open | 20 | twenty | Headphone amp |
| Coupling capacitor for 16 Ω headphones that keeps a low E | 470 µF | 470 uF, 470uF, 470 | Headphone amp |
| Why join a headphone jack's tip and ring in a mono amp? | So both earpieces get the signal | both earpieces, so both ears hear it | Headphone amp |
| Two 8 Ω cabinets in parallel | 4 Ω | 4 ohms, 4 | Speakers and safety |
| Two 8 Ω cabinets in series | 16 Ω | 16 ohms, 16 | Speakers and safety |
| May a valve amp run with no speaker connected? | No | no, never | Speakers and safety |
| Level of 0.3 V RMS in dBV | About −10 dBV | -10 dBV, -10, -10.5 dBV | Worked setup |
| Level after a 12:1 DI from 0.3 V | 25 mV | 25mV, 0.025 V, 25 | Worked setup |
