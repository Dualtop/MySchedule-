# Study Material — LTspice 3 and 4

LTspice 1 and 2 are in circuit_design_material.md (written as LTspice 1 and 2,
renamed in scope.md). These two go further: audio circuits, noise and
distortion, then RF for wireless projects. Module maps, prerequisites and
questions are in structure_ltspice.md. See AUTHORING.md.

Menu names move between LTspice versions; directives typed on the schematic
do not, so the lessons lean on directives. Where a directive's details vary
between versions, the lesson says so: check it in LTspice's Help.


# PART 1 — LESSONS


---


## LTspice 3 — Op-Amps, Noise & Distortion

*Lesson version 1*

!! FULL LESSON. Covers why LTspice is worth learning, op-amp models and their supplies, checking a single-supply circuit's bias, gain, bandwidth and clipping, measuring distortion with .four and the FFT, noise analysis and integrating noise to an RMS value, feeding a recorded bass note in from a WAV file and listening to the result, tolerances with Monte Carlo runs and temperature steps, behavioural sources, and hierarchical blocks. Pairs with the "LTspice 3" deck. Budget about 2.5 hours. Do LTspice 2 and Electricity 5 first.

LTspice is worth the time. It is free, it runs on modest computers, and it is one of the most widely used circuit simulators in courses, labs and industry. Analog Devices maintains it and ships models of its own parts, and other manufacturers publish SPICE models that load into it. The skills carry over: every SPICE-family simulator speaks the same language of netlists and dot-directives. What it does not do is lay out boards (Fusion 1 to 3) or simulate electromagnetic fields (LTspice 4 says where that line falls).

LTspice 1 and 2 covered the core. This lesson is about the circuits in Electricity 5 and Bass 3 to 5: op-amps, and the questions an audio circuit raises. Will it clip, how much does it distort, how noisy is it, and what does it actually sound like?

## 1. Op-amps in LTspice

There are two kinds of model to choose from:

- **A generic op-amp** from LTspice's op-amp library. It is quick and well behaved, and its speed can be set, which makes it good for learning how a circuit works before you have chosen a part.
- **A manufacturer's model** of the part you will build with, such as a TL072 from its maker's website. It reproduces that part's output swing, input range and speed, which is what you need to check a real design.

A manufacturer's model usually arrives as a `.subckt` in a `.lib` file. Include it and give it a symbol as in LTspice 2 (Models and convergence), and check that the order of the pins on the `.subckt` line matches the symbol's: input +, input −, positive supply, negative supply, output is the most common order, but not the only one.

!! An op-amp model needs its supply pins connected to real sources. Unlike a breadboard, nothing is powered unless you draw the battery: add a 9 V source to the supply pins, and ground.

## 2. Checking the bias

Build the single-supply gain stage from Electricity 5: a 9 V source, a virtual ground from two 100k resistors and 10 µF, 100 nF and 1 MΩ at the input, $R_f$ = 100k and $R_g$ = 10k in series with 10 µF.

Run `.op` first, before any signal. Every op-amp input and output should sit at 4.5 V, exactly the check you make on the bench before plugging in a bass (Bass 4, Testing and debugging). An output at 0 V or 9 V means a bias path is missing, and it is far easier to find on screen than on stripboard.

## 3. Gain, bandwidth and clipping

**Bandwidth**: give the input source an AC amplitude of 1 and run `.ac dec 100 10 10Meg`. The gain sits at 11 (21 dB) across the audio band and falls away at high frequencies, close to the gain-bandwidth estimate from Electricity 5:

@@@ math
f_max ≈ GBW / G = 3 MHz / 11 ≈ 270 kHz     for a TL072
@@@

**Clipping**: step the input's amplitude and watch the output flatten against the rails:

@@@
SINE(0 {A} 1k)
.step param A list 0.1 0.3 0.5
.tran 5m
@@@

At 0.1 V the output is a clean 1.1 V either side of 4.5 V. At 0.3 V it would need 3.3 V either side, more than a TL072 can swing on 9 V, so its peaks are cut off. A manufacturer's model shows where the clipping really starts; a generic model may let the output reach the rails.

## 4. Distortion: .four and the FFT

Clipping adds harmonics, and LTspice measures them two ways.

**`.four`** prints the harmonics of a waveform and the **total harmonic distortion** (THD) to the SPICE Error Log:

@@@
.four 1k 9 V(out)
@@@

That is: fundamental 1 kHz, the first 9 harmonics, of V(out). Run enough whole periods for the circuit to settle; `.four` analyses the last period of the run.

**The FFT view** (right-click the waveform window and look under View) draws the spectrum: a tall spike at the fundamental and smaller ones at each harmonic.

!! LTspice compresses its waveform data to save space, which smears an FFT. Add `.options plotwinsize=0` to turn the compression off, and set a small maximum timestep in `.tran`, for an FFT you can trust.

### Worked example: the pedal's gain stage

Simulate the gain stage from Bass 4 with its two 1N4148 diodes, a `SINE(4.5 0.3 41)` input riding on the virtual ground, and `.step` the gain pot through 1k, 50k and 500k. Read the THD from `.four 41 9 V(out)` at each step: it climbs from almost nothing at the lowest setting to tens of percent as the diodes take over, and the FFT shows the odd harmonics that symmetrical clipping makes. Swap in red LEDs and watch the clipping level, and the spectrum, change.

## 5. Noise

A **noise analysis** works out the random noise every resistor and semiconductor adds, and how much of it reaches the output:

@@@
.noise V(out) V1 dec 100 20 20k
@@@

That is: noise at V(out), referred to source V1, from 20 Hz to 20 kHz. Plot `V(onoise)`, the output noise density in volts per root hertz. Then **Ctrl+click its trace label**: LTspice integrates it over the plotted band and shows the total RMS noise. Typed as a measurement, the same result goes to the error log:

@@@
.meas NOISE vnoise INTEG V(onoise)
@@@

To see where noise comes from, start with the one source every circuit has, resistor thermal noise:

@@@ math
e_n = √(4 k T R)     k is Boltzmann's constant, T the temperature in kelvin
A 1 MΩ resistor at room temperature: e_n ≈ 130 nV/√Hz
Over 20 kHz: 130 nV × √20000 ≈ 18 µV RMS
Against a 0.3 V RMS bass: SNR = 20 log10(0.3 / 18µ) ≈ 84 dB
@@@

In a real preamp the pickup sits in parallel with that 1 MΩ and shorts most of its noise at low frequencies, so the noise analysis usually comes out lower. Simulate it with the Bass 1 pickup model at the input and see.

## 6. Listening: WAV in, WAV out

LTspice can read a sound file as a signal and write its results back as one, so you can hear a circuit before you build it.

**In**: record a bass note through an audio interface as a mono 16-bit WAV, put the file in the same folder as the schematic, and set a voltage source's value to:

@@@
wavefile="bass_E.wav"
@@@

The file's full scale is ±1 V, which suits a passive bass's level.

**Out**: add a directive that writes a node to a WAV file:

@@@
.wave "pedal_out.wav" 16 44.1K V(out)
@@@

16 bits, 44.1 kHz, one channel per node listed. The output's full scale is also ±1 V, so take it from after the output coupling capacitor, or scale it down with a behavioural source (section 8) so it does not clip.

**Run** `.tran` for the length of the recording, with a maximum timestep small enough for the sample rate:

@@@
.tran 0 2 0 10u
@@@

That simulates two seconds with steps no longer than 10 µs. It takes a while; start with a short clip.

!! Feed the WAV through the circuit's input coupling capacitor exactly as a real bass would be, and listen to the output at low volume first. A simulated clipping stage can be very loud.

## 7. Tolerances and temperature

LTspice 2 stepped resistors through chosen values. A **Monte Carlo** run picks random values inside each part's tolerance instead, many times over:

@@@
R1 value:  {mc(10k, 0.05)}        a 10k part anywhere within ±5%
.step param run 1 50 1            50 runs, new random values each time
@@@

The `run` parameter does nothing itself except force 50 runs. Every trace lands on one plot, so the spread shows at a glance, and a `.meas` line lists the result of every run in the error log.

**Temperature** changes semiconductor behaviour. `.temp 0 25 50` runs everything at 0, 25 and 50 °C: try it on a diode clipping stage, whose clipping level moves by about 2 mV per degree.

## 8. Behavioural sources

A **behavioural source** (the `bv` symbol) outputs whatever expression you give it, of any node voltage, any current, and `time`:

@@@
V=V(in)*0.5                 scale a signal down
V=tanh(3*V(in))             an ideal soft clipper, to compare with real diodes
V=V(a)*V(b)                 a perfect multiplier: the heart of a mixer (LTspice 4)
V=0.3*sin(2*pi*41.2*time)   a test signal written as a formula
@@@

They are ideal, so use them to model what a block should do, to scale or combine signals, or to stand in for a part you have not chosen yet, not to predict real hardware.

## 9. Hierarchical blocks

A large schematic becomes unreadable. LTspice lets you draw a block, such as the preamp, in its own schematic file and place it in another as a single symbol: give the block's schematic and its symbol the same name, in the same folder, and connect the block's ports with net labels. The top-level schematic then shows the signal chain, pickup, preamp, tone, output, and each block opens to its own circuit.

## 10. Common mistakes

- **An op-amp with no supply connected**: the output sits at 0 V and nothing works.
- **A manufacturer's model with its pins in a different order** from the symbol's: strange results with no error.
- **An FFT of compressed data**: smeared spectra. Use `.options plotwinsize=0` and a small maximum timestep.
- **A WAV output that clips at ±1 V**, which sounds like distortion that the circuit does not have.
- **`mc()` without a `.step` line**: one random run, which proves nothing.
- **Trusting a generic model's clipping level** for a real part.

## 11. Practice

1. Name one thing LTspice is worth learning for, and one thing it does not do.
2. Why must an op-amp model's supply pins be connected to sources?
3. What should `.op` show at the op-amp outputs of a 9 V single-supply circuit?
4. Write the directive that measures the first 9 harmonics of V(out) for a 1 kHz fundamental.
5. Why add `.options plotwinsize=0` before taking an FFT?
6. How do you get the total RMS noise from a `.noise` analysis?
7. What thermal noise density does a 1 MΩ resistor have at room temperature?
8. Write the value for a 10k resistor that Monte Carlo should vary by ±5%, and the line that runs it 50 times.

## 12. Answers

1. Checking a circuit before building it, with real part models, in a free and widely used tool. It does not lay out boards or simulate electromagnetic fields.
2. A model is unpowered until its supply pins see a voltage, so its output sits at 0 V.
3. 4.5 V, the virtual ground.
4. `.four 1k 9 V(out)`.
5. It stops LTspice compressing the waveform data, which would smear the spectrum.
6. Ctrl+click the `V(onoise)` trace label, or add `.meas NOISE vnoise INTEG V(onoise)`.
7. About 130 nV/√Hz.
8. `{mc(10k, 0.05)}`, and `.step param run 1 50 1`.

## 13. Before moving on

[] I can simulate an op-amp with a generic model or a manufacturer's model, with its supplies drawn
[] I check a single-supply circuit's bias with .op before anything else
[] I can find a stage's bandwidth and see where it clips
[] I can measure THD with .four and read an FFT that is not compressed
[] I can run a noise analysis and integrate it to an RMS value
[] I can feed a WAV file through a circuit and listen to the result
[] I can run Monte Carlo tolerances and temperature steps
[] I use behavioural sources and hierarchical blocks to keep large designs readable

## 14. Programs to build

++ Simulate the Electricity 5 gain-of-11 stage with a TL072 model: check the bias with .op, the bandwidth with .ac, and the clipping with .step.
++ Measure the THD of the Bass 4 gain stage at three gain settings, then swap the diodes for LEDs and measure again.
++ Run a noise analysis of the Bass 3 preamp with the Bass 1 pickup model at its input, and calculate its signal-to-noise ratio for a 0.3 V RMS note.
++ Record a bass note, run it through the simulated overdrive with the blend at three settings, and listen to the three WAV files.
++ Run 50 Monte Carlo passes of the Baxandall tone control with 5% capacitors, and see how far its centre response moves from flat.


---


## LTspice 4 — RF Basics for Wireless Projects

*Lesson version 1*

!! FULL LESSON. Covers when a circuit starts behaving as RF, wavelength and the one-tenth rule, real components at high frequency and self-resonance, 50 Ω systems, reflections, return loss and VSWR, S-parameters in LTspice with .net, an LC low-pass filter, an L-network that matches 200 Ω to 50 Ω at 433 MHz, transmission lines and reflections, oscillators and how to check one in simulation, mixing and modulation with behavioural sources, and the limits of SPICE at radio frequencies. Pairs with the "LTspice 4" deck. Budget about 2.5 hours. Do LTspice 2 first; Electricity 2's reactance, resonance and decibel modules are the theory.

Wireless projects meet radio frequencies sooner or later: a 433 MHz link, a filter in front of a receiver, an antenna that has to be matched. At these frequencies a wire is no longer just a wire and a capacitor is not quite a capacitor, and the habits from audio circuits mislead. LTspice handles the lumped-component side of RF well, and it is an excellent place to learn the ideas, provided you also learn where its answers stop.

## 1. When a circuit becomes RF

What changes is the **wavelength**: the distance a signal travels during one cycle.

@@@ math
λ = v / f     v is the speed of the signal: c in air, roughly half of c on an FR4 circuit board
@@@

@@@
frequency    wavelength in air    on an FR4 board, roughly
1 MHz        300 m                150 m
100 MHz      3 m                  1.6 m
433 MHz      69 cm                38 cm
2.4 GHz      12.5 cm              7 cm
@@@

A common rule of thumb: once a conductor is longer than about a tenth of a wavelength, treat it as a **transmission line**, not as a plain wire. At 433 MHz on FR4 that is about 4 cm; at 2.4 GHz, about 7 mm. The same thinking applies to fast digital edges, which contain high frequencies even when the clock is slow.

## 2. Real parts at high frequency

Every real component carries small parasitic extras, and at RF they take over:

- **A capacitor** has series inductance from its body and leads, its ESL. Together they resonate, and above that **self-resonant frequency** the capacitor behaves as an inductor.
- **An inductor** has capacitance between its turns, so it too has a self-resonant frequency, above which it behaves as a capacitor.
- **Leads and traces** add inductance, roughly 1 nH per millimetre.

@@@ math
A 100 pF capacitor with 0.7 nH of ESL: f_SRF = 1 / (2π √(100p × 0.7n)) ≈ 600 MHz
@@@

So that capacitor works at 100 MHz but is useless as a capacitor at 2.4 GHz. Datasheets for RF capacitors and inductors give the self-resonant frequency. In LTspice, model the parasitics directly: a capacitor's properties include a series inductance field, and an inductor's a parallel capacitance.

## 3. 50 Ω and reflections

RF systems are built around a **characteristic impedance**, $Z_0$, almost always 50 Ω: coax cables, connectors, test equipment and module inputs. When a line of impedance $Z_0$ ends in a load $Z_L$ that is different, part of the wave reflects back:

@@@ math
Γ = (Z_L − Z_0) / (Z_L + Z_0)     the reflection coefficient
Return loss = −20 log10(|Γ|)
VSWR = (1 + |Γ|) / (1 − |Γ|)
@@@

@@@
load on a 50 Ω line    Γ       return loss    VSWR
50 Ω                   0       infinite       1.0
75 Ω                   0.2     14 dB          1.5
200 Ω                  0.6     4.4 dB         4.0
open or short          ±1      0 dB           infinite
@@@

A return loss of 10 dB means $|Γ|^2$ = 0.1, so 10% of the power is reflected and 90% delivered; that is a common minimum for a decent match.

## 4. S-parameters

A two-port network, such as a filter or an amplifier, is described at RF by its **scattering parameters**, measured with 50 Ω on both ports:

- **S11**: how much of the wave reflects from the input. It is Γ, and it is usually given in dB; lower is better.
- **S21**: how much gets through from input to output, in dB. It is the network's gain or loss.

LTspice computes them during an AC analysis with the `.net` directive. Give the source a 50 Ω internal resistance and terminate the output in a 50 Ω resistor:

@@@
V1 value:  AC 1, with Rser=50
Rload:     50 Ω from the output to ground
.ac dec 200 10Meg 1G
.net I(Rload) V1
@@@

The trace list then offers S11, S21, the input impedance and more for the source V1. Plot S21 and S11 in dB. Forum reports disagree about `.net`'s argument order between versions, so if the traces make no sense, check `.net` in LTspice's Help and swap the order.

## 5. Worked example: an LC low-pass filter

A 50 Ω, third-order Butterworth low-pass with its corner at 100 MHz is two capacitors and an inductor, in a π:

@@@ math
C = 1 / (2π f_c Z_0) = 1 / (2π × 100M × 50) = 31.8 pF     one at each end
L = 2 Z_0 / (2π f_c) = 2 × 50 / (2π × 100M) = 159 nH     in the middle
@@@

An AC analysis of exactly that circuit gives:

@@@
frequency    S21          S11
10 MHz       0 dB         −60 dB
50 MHz       −0.07 dB     −18 dB
100 MHz      −3.0 dB      −3.0 dB
200 MHz      −18 dB       −0.1 dB
300 MHz      −29 dB       0 dB
@@@

Below the corner it passes almost everything and matches 50 Ω well; above it, the power is reflected back rather than absorbed. Filters for cleaning up a transmitter's harmonics use five or seven parts for a steeper edge; take their values from a filter calculator and check them exactly like this. Real parts come in standard values, 33 pF and 150 nH here, so simulate with those too.

## 6. Worked example: matching 200 Ω to 50 Ω at 433 MHz

A module's output or an antenna rarely presents exactly 50 Ω. An **L-network**, one series part and one shunt part, transforms one resistance into another at a chosen frequency. For a low-pass L-match, put the series inductor on the low-resistance side and the shunt capacitor across the high-resistance side:

@@@ math
Q = √(R_high / R_low − 1) = √(200 / 50 − 1) = 1.73
Series reactance: X_s = Q R_low = 86.6 Ω, so L = 86.6 / (2π × 433M) = 31.8 nH
Shunt reactance: X_p = R_high / Q = 115.5 Ω, so C = 1 / (2π × 433M × 115.5) = 3.2 pF
@@@

The AC analysis, with S11 seen from the 50 Ω side:

@@@
frequency    S11 with the match    S11 without
300 MHz      −8.8 dB               −4.4 dB
400 MHz      −19 dB                −4.4 dB
433 MHz      perfect, in theory    −4.4 dB
470 MHz      −18 dB                −4.4 dB
600 MHz      −4.9 dB               −4.4 dB
@@@

On a real board, an antenna's impedance is complex and the layout adds its own inductance and capacitance, so the simulated values are a starting point. Measure with a vector network analyser, which inexpensive hobby versions such as the NanoVNA make affordable, and tune the parts on the bench.

## 7. Transmission lines and reflections

LTspice's **`tline`** element is an ideal transmission line with an impedance and a delay. Drive a 50 Ω, 5 ns line from a 50 Ω source with a fast step, and probe the line's input:

@@@
V1: PULSE(0 2 1n 1n 1n 100n 200n), with Rser=50
T1: tline, Z0=50, Td=5n
.tran 0 50n 0 0.05n
@@@

- **Terminated in 50 Ω**: the input steps to 1 V, half of the 2 V source, and stays there. Nothing reflects.
- **Left open**: the input steps to 1 V, and 10 ns later, two trips along the line, the reflection arrives and lifts it to 2 V.
- **Terminated in 150 Ω**: $Γ = 0.5$, so the input steps to 1 V and then to 1.5 V.

A long, unterminated cable carrying a fast signal rings in exactly this way, which is why RF lines, and fast digital lines, are terminated in their impedance.

## 8. Oscillators

An oscillator is an amplifier whose output is fed back to its input through a frequency-selective network, so that at one frequency the loop has a gain of at least one and a total phase shift of 360°. An LC Colpitts oscillator, for example, runs close to the resonance of its inductor with its two capacitors in series:

@@@ math
f ≈ 1 / (2π √(L C_s))     with C_s = C1 C2 / (C1 + C2)
For 1 µH and two 470 pF: C_s = 235 pF, so f ≈ 10.4 MHz
@@@

A crystal replaces the LC network when the frequency has to be accurate to parts per million.

Oscillators are awkward to simulate, because a perfect simulation has no noise to start them. Help it:

- Add the `startup` option to the `.tran` line, or give a capacitor a small initial voltage with `.ic`.
- Set a maximum timestep of about a fiftieth of the period.
- Measure the frequency with `.meas` or the FFT once the amplitude has settled.

Start from an oscillator circuit in a datasheet or application note, rather than inventing one, and use the simulation to check that it starts, its frequency and its amplitude.

## 9. Mixing and modulation

A radio moves signals between frequencies by **multiplying** them. The trigonometry shows why:

@@@ math
sin(a) sin(b) = ½ [cos(a − b) − cos(a + b)]
@@@

Multiplying a 100 MHz signal by 110.7 MHz gives 10.7 MHz, the classic FM intermediate frequency, plus 210.7 MHz, which a filter removes. In LTspice, a behavioural source does the multiplying (LTspice 3):

@@@
B1: V=V(rf)*V(lo)
@@@

**Amplitude modulation** is the same idea with a slow signal riding on a fast one:

@@@
B2: V=(1+0.5*sin(2*pi*1k*time))*sin(2*pi*1Meg*time)
@@@

Its FFT shows the 1 MHz carrier and two **sidebands**, at 999 kHz and 1.001 MHz.

## 10. The limits of SPICE at RF

- SPICE works with **lumped** parts. Above a few hundred megahertz, the board itself, its traces, ground paths and coupling between them, often matters more than the components, and none of that is in the schematic.
- **Antennas and microstrip** need electromagnetic simulation or measurement. Measured S-parameter files and electromagnetic layout are the job of dedicated RF tools.
- So use LTspice to understand a circuit and get close, then **measure**: a vector network analyser for matching and filters, a spectrum analyser for what is actually transmitted.

!! Anything that transmits must follow the rules for its band where you live: power, frequency and certification. For most projects, a ready-made certified radio module, such as a 433 MHz module, an nRF24L01 or the radio built into an ESP32, is the sensible route, and the RF design you do is filtering, matching and layout around it.

## 11. Common mistakes

- **Treating a long wire as a wire** at RF: it is a transmission line, and it reflects.
- **Ideal parts in an RF simulation**: add the parasitics, or the results are optimistic.
- **Forgetting the 50 Ω source and load** when reading S-parameters: S11 and S21 mean nothing without them.
- **An oscillator that never starts** in simulation because nothing kicked it.
- **Trusting simulation above a few hundred megahertz** without measuring.

## 12. Practice

1. What is the wavelength of 433 MHz in air, and roughly how long can a trace on an FR4 board be before it needs treating as a transmission line?
2. Why does a 100 pF capacitor with 0.7 nH of ESL stop working as a capacitor at 2.4 GHz?
3. A 75 Ω load sits on a 50 Ω line. Give Γ, the return loss and the VSWR.
4. What do S11 and S21 tell you?
5. Write the directive that makes LTspice compute S-parameters for source V1 with a load resistor called Rload.
6. Design the parts of a third-order Butterworth π low-pass for 50 Ω at 50 MHz.
7. What happens at the input of an open-ended 5 ns line driven by a matched source, and when?
8. Why might an oscillator not start in a simulation, and how do you help it?

## 13. Answers

1. About 69 cm. A tenth of a wavelength on the board, roughly 4 cm.
2. It self-resonates at about 600 MHz, and above that frequency it behaves as an inductor.
3. $Γ = 25/125 = 0.2$, a return loss of 14 dB, and a VSWR of 1.5.
4. S11 is how much reflects from the input, the match; S21 is how much gets through, the gain or loss.
5. `.net I(Rload) V1`, with V1 given a 50 Ω internal resistance.
6. $C = 1 / (2π × 50M × 50) = 63.7 pF$ at each end, and $L = 100 / (2π × 50M) = 318 nH$ in the middle.
7. It steps to half the source voltage, then after 10 ns, two trips along the line, the reflection lifts it to the full source voltage.
8. A perfect simulation has no noise to start it. Use the startup option or an initial condition, and a small maximum timestep.

## 14. Before moving on

[] I can tell when a conductor must be treated as a transmission line
[] I model capacitors and inductors with their parasitics at RF
[] I can work out Γ, return loss and VSWR, and know a good match is better than 10 dB
[] I can simulate S11 and S21 with .net and 50 Ω terminations
[] I can design and check an LC filter and an L-network match
[] I can show reflections on a transmission line with tline
[] I know how to start and measure an oscillator in simulation
[] I use simulation to get close, then measure, and I use certified modules for transmitting

## 15. Programs to build

++ Simulate the 100 MHz low-pass from section 5 with ideal parts, then with standard values and 0.7 nH of ESL in each capacitor, and compare S21.
++ Build the L-match from section 6 in LTspice and step the capacitor through 2.7, 3.3 and 3.9 pF to see how standard values move the match.
++ Show reflections on a tline with 50 Ω, 150 Ω and open terminations, and check each step height against Γ.
++ Simulate AM with a behavioural source and find the carrier and both sidebands in the FFT.
++ If you have a NanoVNA, measure a real 433 MHz antenna or filter and compare it with your simulation.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: LTspice 3 — Op-amps, noise & distortion

Op-amp models, bias, clipping, .four and FFT, noise, WAV files, Monte Carlo, behavioural sources and blocks.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| What must every op-amp model have connected before it works? | Its supply pins | supply pins, supplies, power | Op-amp models |
| Usual pin order on an op-amp .subckt line | In+, in−, V+, V−, out | in+ in- V+ V- out | Op-amp models |
| Analysis to run first on a single-supply circuit | .op | op, an operating point | Bias, gain and clipping |
| Bandwidth of a gain-of-11 TL072 stage | About 270 kHz | 270 kHz, 270kHz, 270 | Bias, gain and clipping |
| Directive that prints harmonics and THD of V(out) at 1 kHz | .four 1k 9 V(out) | .four 1k V(out) | Distortion |
| What does THD stand for? | Total harmonic distortion | total harmonic distortion | Distortion |
| Option that stops LTspice compressing waveforms before an FFT | .options plotwinsize=0 | plotwinsize=0 | Distortion |
| Write the directive for noise at V(out) from source V1, 20 Hz to 20 kHz | .noise V(out) V1 dec 100 20 20k |  | Noise |
| How do you get total RMS noise from V(onoise)? | Ctrl+click its trace label | ctrl-click, ctrl click the label, ctrl+click | Noise |
| Thermal noise density of 1 MΩ at room temperature | About 130 nV/√Hz | 130 nV/√Hz, 130 nV/rtHz, 128 nV/√Hz, 130 | Noise |
| Formula for resistor thermal noise density | $√(4 k T R)$ | sqrt(4kTR), √(4kTR) | Noise |
| Voltage source value that plays a WAV file | wavefile="bass_E.wav" | wavefile=, wavefile | WAV in and out |
| Full-scale range of LTspice's WAV files | ±1 V | 1 V, +-1 V, ±1V | WAV in and out |
| Directive that writes V(out) to a 16-bit, 44.1 kHz WAV | .wave "out.wav" 16 44.1K V(out) |  | WAV in and out |
| Value for a 10k resistor that Monte Carlo varies by ±5% | {mc(10k, 0.05)} | {mc(10k,0.05)}, mc(10k,0.05) | Tolerances and temperature |
| Line that forces 50 Monte Carlo runs | .step param run 1 50 1 |  | Tolerances and temperature |
| Directive that runs a circuit at 0, 25 and 50 °C | .temp 0 25 50 |  | Tolerances and temperature |
| Symbol for a behavioural voltage source | bv | bv, B source, a B source | Behavioural sources and blocks |
| Variable a behavioural source uses for simulation time | time | time | Behavioural sources and blocks |
| How does LTspice know a symbol is a hierarchical block? | Its symbol and schematic share a name and folder |  | Behavioural sources and blocks |


---


## Deck: LTspice 4 — RF basics

Wavelength, parasitics, 50 Ω, reflections, S-parameters, filters, matching, lines, oscillators and mixing.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Wavelength of 433 MHz in air | About 69 cm | 69 cm, 69cm, 0.69 m, 69 | When a circuit is RF |
| When should a conductor be treated as a transmission line? | When it is longer than about a tenth of a wavelength |  | When a circuit is RF |
| Signal speed on an FR4 board, roughly | About half the speed of light | half of c, 0.5c, half the speed of light | When a circuit is RF |
| What does a capacitor become above its self-resonant frequency? | An inductor | inductor, inductive | Parasitics |
| Self-resonance of 100 pF with 0.7 nH | About 600 MHz | 600 MHz, 600MHz, 602 MHz, 600 | Parasitics |
| Characteristic impedance used by nearly all RF gear | 50 Ω | 50 ohms, 50, 50 ohm | 50 Ω and reflections |
| Write the formula for the reflection coefficient | $Γ = (Z_L − Z_0) / (Z_L + Z_0)$ |  | 50 Ω and reflections |
| VSWR of a 75 Ω load on 50 Ω | 1.5 | 1.5:1, 1.5 to 1 | 50 Ω and reflections |
| Return loss usually taken as a decent match | 10 dB | 10 dB or better, 10, 10dB | 50 Ω and reflections |
| What does S11 measure? | Reflection from the input | the input reflection, input match, reflection | S-parameters |
| What does S21 measure? | Transmission from input to output | gain, the gain or loss, transmission | S-parameters |
| Directive that computes S-parameters for source V1 into Rload | .net I(Rload) V1 |  | S-parameters |
| Inductor in a 100 MHz, 50 Ω third-order Butterworth π low-pass | 159 nH | 159nH, 159, 160 nH | Filters and matching |
| Q of an L-match from 200 Ω to 50 Ω | 1.73 | √3, sqrt(3), 1.7 | Filters and matching |
| In a low-pass L-match, which side gets the series inductor? | The low-resistance side | low side, the 50 Ω side, low resistance side | Filters and matching |
| Affordable instrument for measuring a real antenna's match | A vector network analyser | VNA, NanoVNA, network analyser, network analyzer | Filters and matching |
| LTspice element for an ideal transmission line | tline | tline, T | Lines and oscillators |
| Reflection coefficient of an open end | +1 | 1, plus one | Lines and oscillators |
| Colpitts frequency with 1 µH and two 470 pF | About 10.4 MHz | 10.4 MHz, 10.4MHz, 10.4 | Lines and oscillators |
| Option that helps an oscillator start in a .tran run | startup | the startup option, .ic | Lines and oscillators |
| Frequencies produced by multiplying 100 MHz by 110.7 MHz | 10.7 MHz and 210.7 MHz | 10.7 and 210.7 MHz, 10.7 MHz | Mixing and limits |
| Sidebands of a 1 MHz carrier modulated at 1 kHz | 999 kHz and 1.001 MHz | 999 kHz and 1001 kHz | Mixing and limits |
| Sensible route for a project that has to transmit | A certified radio module | certified module, a radio module | Mixing and limits |
