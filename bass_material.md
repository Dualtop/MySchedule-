# Study Material — Bass Electronics (Bass 1 to 3)

Bass Electronics is split across bass_material.md (Bass 1 to 3: pickups,
passive wiring and active preamps) and bass_material_2.md (Bass 4 and 5:
pedals, amps, DI and headphones). Module maps, prerequisites and questions are
in structure_bass.md. See AUTHORING.md.

Scope: what you need to wire, modify, design and build electronics for your
own bass: pickups and controls, a preamp, a pedal, and the gear the signal goes
into. The response figures quoted for pickups and filters were checked with an
AC analysis of the circuits as drawn.


# PART 1 — LESSONS


---


## Bass 1 — Pickups: How a Bass Makes Its Signal

*Lesson version 1*

!! FULL LESSON. Covers how a magnetic pickup turns a vibrating string into a voltage, the frequencies of a bass's notes and harmonics, single coils, split coils and humbuckers, the pickup as a circuit of resistance, inductance and capacitance, the resonant peak that sets a bass's brightness and how the cable and the load move it, measuring a pickup, hum and noise, and simulating a pickup in LTspice. Pairs with the "Bass 1" deck. Budget about 2 hours. Assumes Electricity 1 and Electricity 2.

A passive bass has no battery and no amplifier inside it, yet it puts out a signal strong enough to drive an amp. All of it comes from a coil of wire, a magnet and a vibrating steel string. The same few components also decide the bass's tone, long before any knob is turned, and once you can see them as a circuit you can predict what a new pickup, a longer cable or a different pot will do.

## 1. From a string to a voltage

A magnetic pickup is a coil of thousands of turns of very fine wire wound around magnets. The magnets magnetise the steel string above them. When the string vibrates, its magnetised section moves through the pickup's field, the magnetic flux through the coil changes, and the changing flux induces a voltage in the coil:

@@@ math
V = −N dΦ / dt     N turns, and the rate at which the flux through them changes
@@@

Three consequences follow from that one equation:

- **Only a moving string makes a voltage.** The output follows the string's velocity, not its position.
- **More turns make more voltage**, and, as section 4 shows, more inductance too.
- **Only steel strings work.** Nylon and pure bronze strings are invisible to a magnetic pickup.

## 2. The notes in numbers

A four-string bass in standard tuning:

@@@
string      note    frequency
4th         E1      41.2 Hz
3rd         A1      55.0 Hz
2nd         D2      73.4 Hz
1st         G2      98.0 Hz
5-string    B0      30.9 Hz
@@@

Each fret raises the pitch by a semitone, a factor of $2^(1/12)$, so twelve frets double the frequency:

@@@ math
f_n = f_open × 2^(n / 12)
Fifth fret of the E string: f_5 = 41.2 × 2^(5/12) = 55.0 Hz     the open A, which is why the fifth fret tunes the next string
@@@

A plucked string vibrates at its fundamental and at whole-number multiples of it, the **harmonics**, at 2f, 3f, 4f and upwards. The fundamental of a low E is 41 Hz, but the harmonics that make a bass sound like a bass, its growl and attack, reach into the kilohertz. A pickup near the bridge hears relatively more of the high harmonics and sounds brighter; one near the neck hears more of the fundamental and sounds rounder.

## 3. Single coils, split coils and humbuckers

- **A single coil**, as in a J-style pickup, is one coil under all the strings. It is clear and bright, and it picks up hum.
- **A split coil**, as in a P-style pickup, is two half-pickups, each under two strings. The halves have opposite magnetic polarity and opposite winding direction, and are wired in series. A string's signal comes out in phase from both, while hum, which arrives at both coils alike, comes out in opposite phase and cancels.
- **A humbucker** puts two complete coils side by side, wound and magnetised the same opposite way, so it also cancels hum. Soapbar and MM-style pickups are usually humbuckers.

A J-style bass gets the same cancellation from its two single coils: the bridge pickup is made with its winding and its magnets reversed relative to the neck pickup, so with both turned up equally the hum cancels. Solo either one and the hum returns.

## 4. The pickup as a circuit

Electrically, a pickup is a voltage source, the induced signal, in series with the resistance of its wire and the inductance of its coil:

@@@
signal ── R_dc ── L ──┬── output
                      │
                  C_total   R_load
                      │        │
ground ───────────────┴────────┘
@@@

- **$R_dc$**, the DC resistance of the winding, is what a meter reads: a J-style single coil is often around 7 kΩ, a P-style split coil around 10 kΩ.
- **$L$**, the inductance, is a few henries, and it is the part that shapes the tone.
- **$C_total$** is every capacitance across the output: the winding's own, about 100 pF, plus the cable, roughly 100 pF per metre, plus the amplifier's input.
- **$R_load$** is everything that loads the pickup: the volume and tone pots and the amplifier's input resistance, all in parallel.

The inductance and the capacitance are an LC circuit, so the pickup has a resonance (Electricity 2, Resonance):

@@@ math
f_r = 1 / (2π √(L C_total))
A 3 H pickup with 450 pF: f_r = 1 / (2π √(3 × 450p)) = 4.3 kHz     a 3 m cable plus the pickup's own capacitance
@@@

Below the resonance the pickup passes everything evenly. Around it, the response rises to a peak. Above it, the response falls away at 40 dB per decade, much faster than one RC filter. That peak, a few kilohertz up, is a large part of what you hear as a pickup's character.

## 5. The load decides the brightness

The resistance across the pickup damps the resonance, exactly as a parallel resistance lowers the Q of any resonant circuit (Electricity 2). A heavier load, a smaller $R_load$, means a lower, flatter peak and a darker sound. A longer cable adds capacitance and moves the peak down.

For the 7 kΩ, 3 H pickup above, an AC analysis gives:

@@@
load on the pickup                          resonant peak
250k volume and 250k tone, 3 m cable        about 3.7 kHz, +2 dB
500k volume and 500k tone, 3 m cable        about 4.1 kHz, +6 dB
250k pots, 6 m cable                        about 3.1 kHz, +3.6 dB
a 1 MΩ buffer and nothing else, 3 m cable   about 4.3 kHz, +15 dB in theory
@@@

Real pickups peak less than the last line suggests, because eddy currents in their magnets and metal parts add losses that the simple model leaves out. The pattern is what matters, and it is why:

- **500k pots sound brighter than 250k pots** with the same pickups.
- **A long or cheap, high-capacitance cable sounds duller.** Coiled cables are the worst.
- **A buffer right after the pickups** fixes the tone regardless of the cable (Bass 3).

## 6. Measuring a pickup

**DC resistance.** Measure across the pickup's own two leads, disconnected from the controls. Measured at the jack, you read the pickups in parallel with the pots, which tells you much less. An open circuit means a broken winding; a value far below normal means shorted turns.

**Inductance** needs an LCR meter; many inexpensive component testers measure henries too. It is the better guide to tone: two pickups with the same DC resistance can sound quite different if one has more turns of thicker wire.

**Polarity and phase.** A compass held near the pole pieces shows which magnetic pole faces up. With two pickups on together, a sound that turns thin and quiet means one is out of phase with the other; reverse one pickup's two leads to fix it. If one of those leads is also the pickup's shield or cover ground, swap the connections so the shield stays on ground.

## 7. Hum and noise

Two different kinds of noise reach a bass, and they have different cures:

- **Magnetic hum** is mains-frequency magnetic field from transformers, power supplies and screens, at 50 or 60 Hz and its harmonics. A single coil picks it up like a radio, and turning the bass changes it. Only hum-cancelling coils, or distance from the source, remove it.
- **Electrostatic buzz** couples capacitively into the wiring from mains cables and lights, and it falls when you touch the strings. Shielding and grounding remove it (Bass 2).

## 8. Simulating a pickup

The circuit in section 4 is easy to simulate (LTspice 2). Use a voltage source with an AC amplitude of 1, a 7k resistor, a 3 H inductor, a capacitor and a load resistor, then:

@@@
.ac dec 100 20 20k
.step param RL list 111k 200k 1Meg
@@@

with the load resistor's value set to `{RL}`. Plot the output and you see the peaks from the table in section 5 move and grow. Step the capacitor instead to see what a longer cable does.

## 9. Common mistakes

- **Measuring DC resistance at the jack** and blaming a pickup for what the pots are doing.
- **Judging output by DC resistance alone.** Inductance and magnet strength matter as much.
- **Ignoring the cable.** A 6 m cable changes the tone as much as many pickup swaps.
- **Two pickups out of phase**: thin, nasal and quiet with both on.
- **Expecting shielding to stop hum.** It stops buzz; hum needs humbucking coils.

## 10. Practice

1. Why does a magnetic pickup produce no signal from a nylon string?
2. What is the frequency of the open A string, and of the A an octave above it?
3. How does a split-coil pickup cancel hum while keeping the string's signal?
4. A pickup has L = 4 H and sees 500 pF in total. Where is its resonance?
5. Will 250k pots or 500k pots make the same pickups sound brighter, and why?
6. What does a longer cable do to the resonant peak?
7. Where should you measure a pickup's DC resistance?
8. Touching the strings reduces a buzz. Is it magnetic hum or electrostatic noise, and what cures it?

## 11. Answers

1. The pickup only senses magnetised material moving through its field, and nylon cannot be magnetised.
2. 55 Hz, and 110 Hz an octave above.
3. Its two halves have opposite magnetic polarity and opposite winding, so the string's signal adds while hum, which reaches both alike, cancels.
4. $f_r = 1 / (2π √(4 × 500p)) ≈ 3.6 kHz$, a little lower once the load damps it.
5. 500k pots: they load the pickup less, so the resonant peak is higher and taller.
6. Its extra capacitance moves the peak to a lower frequency, so the sound gets darker.
7. Across the pickup's own leads, disconnected from the controls.
8. Electrostatic noise. Shielding the cavities and grounding properly cure it.

## 12. Before moving on

[] I can explain how a moving steel string induces a voltage in a coil
[] I know the frequencies of a bass's open strings and how frets and octaves change them
[] I know how split coils and humbuckers cancel hum
[] I can draw a pickup as resistance, inductance and capacitance with a load
[] I can calculate a pickup's resonance and explain how the load and cable move it
[] I measure a pickup across its own leads, and check phase between pickups
[] I can tell hum from buzz, and know which cure fits which

## 13. Programs to build

++ Measure the DC resistance of each pickup in a bass across its own leads, and compare with the reading at the jack with the controls on full.
++ Simulate the pickup from section 8 in LTspice, stepping the load through 111k, 200k and 1Meg, then the capacitance through 450p and 750p.
++ Record the same note through a 3 m and a 6 m cable and compare them by ear, or with a spectrum view in Python (Bridge 3).
++ Find the hum direction of a single-coil pickup by turning the bass slowly near a laptop power supply, then check that a split coil or a pair of J pickups on together cancels it.


---


## Bass 2 — Passive Controls: Volume, Tone & Wiring

*Lesson version 1*

!! FULL LESSON. Covers what is in a bass's control cavity, potentiometers and their tapers, how the volume and tone controls actually work on a pickup, two-pickup wiring with two volumes, independent volumes, blend pots and series switching, the output jack and the stereo jack as a battery switch, grounding, shielding, soldering to pots, a complete J-style wiring job, and troubleshooting. Pairs with the "Bass 2" deck. Budget about 2 hours. Do Bass 1 first.

The controls of a passive bass are a handful of resistors and one capacitor, and every one of them is also a load on the pickups. This lesson explains what each part does to the circuit from Bass 1, so that you can rewire a bass, change its pots or add a switch knowing what you will hear.

## 1. What is in the control cavity

A typical passive bass has pickups, one or two volume pots, a tone pot with its capacitor, an output jack, and a ground wire to the bridge. Two common layouts:

- **P-style**: one split-coil pickup, one volume, one tone.
- **J-style**: two single coils, a volume for each, and one master tone. Some basses replace the two volumes with a volume and a blend.

## 2. Potentiometers

A pot is a resistive track between two end lugs, 1 and 3, with a wiper, lug 2, that slides along it. Used with all three lugs, it is a variable voltage divider. Used with the wiper and one end, it is a variable resistor.

- **Value**: 250k is usual for single coils, 500k is brighter (Bass 1). Active circuits use much lower values, often 25k to 50k.
- **Taper**: how resistance changes with rotation. An **audio** (logarithmic) taper changes slowly at first, which suits volume, because hearing works in ratios. A **linear** taper suits blends and many tone controls. Pots are usually marked A for audio and B for linear, but some makers use other letters, so measure: at half rotation an audio pot reads about 10 to 15% of its total from lug 1 to the wiper, a linear one about 50%.

## 3. The volume control

The pickup's output goes to lug 3, the wiper goes to the output, and lug 1 goes to ground. The pot is then a divider between the pickup and ground (Electricity 1, Kirchhoff and dividers), and turning it down moves the wiper towards ground.

Two consequences:

- **The pot always loads the pickup** with its full resistance, at every setting. This is why its value changes the tone even at full volume.
- **Turning down partway loses treble.** The pot's resistance now sits in series between the pickup and the cable's capacitance, which is an RC low-pass (Electricity 2, Filters). A **treble bleed**, a small capacitor of about 470 pF to 1 nF from lug 3 to the wiper, lets high frequencies bypass the pot and keeps the tone steadier as you turn down.

## 4. The tone control

The tone control is a variable resistor in series with a capacitor, connected from the pickup's output to ground: the pot's lug 3 to the output, its wiper to the capacitor, and the capacitor to ground. 47 nF is the usual value; 100 nF gives a darker range.

- **On full**, the pot's 250k is in series with the capacitor, and the capacitor's reactance is tiny at audio frequencies, so the tone control is just another 250k load on the pickup.
- **Turned down**, the resistance falls and the capacitor connects more and more directly across the pickup. With the pickup's inductance it forms a new resonance, far lower.

With the 7 kΩ, 3 H pickup from Bass 1, a 250k volume pot and a 47 nF tone capacitor, an AC analysis gives:

@@@
tone pot resistance     at 1 kHz     at 3 kHz     what you hear
250k (full)             0 dB         +1.8 dB      the open, bright sound
50k                     −1.6 dB      −4.2 dB      a gentle softening
10k                     −7 dB        −16 dB       dark
0 (fully down)          −14 dB       −34 dB       a low, honky peak near 330 Hz
@@@

The fully-down "tone off" sound is not just treble removed: it is the pickup and the 47 nF capacitor resonating at a few hundred hertz.

@@@ math
Undamped: f_r = 1 / (2π √(3 × 47n)) ≈ 420 Hz     damping by the pickup's resistance pulls the peak down to about 330 Hz
@@@

## 5. Two pickups: volumes, blends and series

**Two volumes, standard wiring.** Each pickup goes to lug 3 of its own volume pot, and the two wipers are joined to make the output. The snag: turning either volume fully down connects the shared output to ground through that wiper, which silences both pickups.

**Independent volumes.** Wire each pickup to its pot's wiper instead, and take the output from lug 3. Turned fully down, that pickup is shorted to ground, but the output is still connected to the other pickup through the first pot's full resistance, so the other pickup keeps playing. The volume taper feels different, and each pot still loads the output.

**A blend pot** is a dual-gang pot, often with a click at the centre, that fades from one pickup to the other with a separate master volume.

**Series wiring** joins the two pickups end to end instead of in parallel: their voltages and inductances add, so the output is louder and the resonance lower, a fatter and darker sound. A push-pull pot or a mini toggle switches between the two.

## 6. The output jack

A mono jack has two connections: the **tip** carries the signal and the **sleeve** is ground.

A stereo jack adds a **ring**. Active basses use it as a battery switch: the battery's negative goes to the ring instead of to ground. A mono cable's plug has one long sleeve that touches both the ring and sleeve contacts, so plugging in connects the battery's negative to ground and turns the electronics on (Bass 3). That is why an active bass should be unplugged when you are done.

## 7. Grounding

Everything that is ground returns to one point, usually the back of a pot: the pickups' ground leads, lug 1 of each volume pot, the tone capacitor, the jack's sleeve, the shielding, and the wire to the bridge.

The **bridge ground** connects the strings to ground. With it in place your hands become part of the shield, which is why buzz drops when you touch the strings, and why a bass that buzzes whenever you let go has lost that wire. With properly earthed modern equipment this is safe. Never use an amplifier with a damaged mains lead or a removed earth pin.

## 8. Shielding

Shielding stops electrostatic buzz (Bass 1); it does nothing for magnetic hum.

- Line the control cavity, and the pickup cavities if you like, with copper foil tape or conductive paint.
- Make it one continuous surface. Foil tape needs conductive adhesive, or a dab of solder across each seam.
- Shield the back of the control-cavity cover too, so it contacts the cavity lining when screwed down.
- Connect the shield to the ground point with one wire, and check with a meter that every part of it reads 0 Ω to ground.

## 9. Soldering to pots and jacks

The basics are in Fusion 3. Pots add two problems: the metal case is a large heat sink, and the track inside does not like long heating.

- Scrape or sand a small spot on the pot's back before soldering a ground wire to it.
- Use a larger tip and work quickly: enough heat to flow the solder in a few seconds, not a long, slow heat that cooks the pot.
- Tin wires and lugs before joining them, and keep the joints shiny and small.
- Keep the wiring short and tidy, and route the jack and pickup wires away from each other.

## 10. Worked wiring: a J-style bass, volume, volume, tone

Two 250k audio pots for volume, one 250k pot for tone, a 47 nF capacitor, a mono jack.

1. **Neck pickup**: its signal lead to lug 3 of volume 1; its ground lead to the ground point.
2. **Bridge pickup**: its signal lead to lug 3 of volume 2; its ground lead to the ground point.
3. **Volume pots**: lug 1 of each to ground. Join the two wipers with a short wire: this is the output node.
4. **Tone**: the output node to lug 3 of the tone pot; the tone pot's wiper to one leg of the 47 nF capacitor; the capacitor's other leg to ground.
5. **Jack**: the output node to the jack's tip; the jack's sleeve to ground.
6. **Grounds**: the bridge wire, the shielding and every ground lead to the back of one pot.
7. **Check before stringing up**: with a meter, tip to sleeve should read the two pickups through the pots, a few kilohms; tap each pickup's pole pieces with a screwdriver through an amp at low volume and listen for both.

## 11. Troubleshooting

@@@
symptom                                  first thing to check
no sound at all                          tip and sleeve swapped or broken at the jack; continuity from tip to the output node
one pickup dead                          its DC resistance across its own leads: open means a broken winding or lead
buzz that stops when you touch strings   the bridge ground wire
buzz that never stops                    shielding not connected to ground, or a cold ground joint
crackle when a knob turns                a dirty pot: contact cleaner, or replace it
thin, quiet sound with both pickups on   one pickup out of phase
sound cuts in and out                    a cold joint, or a worn jack contact
@@@

## 12. Common mistakes

- **Lugs 1 and 3 swapped on a volume pot**, so it turns down as you turn it up.
- **A linear pot for volume**: nearly all the change happens in the first quarter of the turn.
- **Pot casings overheated** by a slow, cold iron.
- **Shielding with gaps**, or never connected to ground.
- **Standard two-volume wiring** that kills both pickups when one is turned down, when independent volumes were wanted.

## 13. Practice

1. Which lug of a volume pot does the pickup connect to, and which goes to the output?
2. Why does a volume pot change the tone even when it is on full?
3. How do you tell an audio-taper pot from a linear one with a meter?
4. What happens electrically when a tone pot is turned fully down?
5. In standard J wiring, why does turning one volume fully down silence both pickups?
6. What do series-wired pickups sound like compared with parallel, and why?
7. Why does an active bass use a stereo jack?
8. A bass buzzes until you touch the strings. What has probably come loose?

## 14. Answers

1. The pickup to lug 3, the wiper (lug 2) to the output, and lug 1 to ground.
2. Its full resistance always loads the pickup, which damps the resonant peak.
3. At half rotation, measure from lug 1 to the wiper: about 10 to 15% of the total for audio, about 50% for linear.
4. The capacitor connects almost directly across the pickup and resonates with its inductance at a few hundred hertz, so the highs are cut and a low, honky peak is left.
5. The two wipers are joined, so the turned-down wiper connects the shared output to ground.
6. Louder, fatter and darker: their voltages and inductances add, which raises the output and lowers the resonance.
7. Its ring connects the battery's negative to ground only while a mono plug is inserted, so the plug acts as the power switch.
8. The bridge ground wire.

## 15. Before moving on

[] I can identify a pot's lugs and choose its value and taper
[] I know that every pot is also a load on the pickups
[] I can explain what a tone control does in terms of resonance and filters
[] I can wire two pickups with standard or independent volumes, a blend or a series switch
[] I can wire a mono jack, and a stereo jack as a battery switch
[] I ground everything to one point and include the bridge wire
[] I can shield a cavity so that it is continuous and grounded
[] I can wire a J-style volume, volume, tone layout and troubleshoot it

## 16. Programs to build

++ Wire the J-style layout from section 10 on a piece of cardboard with real pots, a jack and a pickup, and test it through an amp before it goes into a bass.
++ Measure a volume pot's resistance at every quarter turn and plot the taper with Python (Bridge 3).
++ Simulate the tone control in LTspice with the Bass 1 pickup model, stepping the tone pot through 250k, 50k, 10k and 0, and compare with the table in section 4.
++ Add a series and parallel switch to a two-pickup bass with a push-pull pot.
++ Shield a control cavity with copper tape and confirm every surface reads 0 Ω to ground.


---


## Bass 3 — Active Preamps: Buffers, EQ & Batteries

*Lesson version 1*

!! FULL LESSON. Covers why a bass goes active, buffering the pickups, a single-supply gain stage, a boost-and-cut Baxandall EQ with tested values, headroom on 9 V and 18 V, battery power with the stereo jack switch, the output stage and where the volume control goes, installing a preamp, and a complete worked preamp. Pairs with the "Bass 3" deck. Budget about 2.5 hours. Do Bass 2 and Electricity 5 first.

An active bass puts a small amplifier inside the instrument, right after the pickups. It fixes the tone so that the cable no longer matters, it can add gain, and it can boost or cut bass and treble rather than only taking treble away. This lesson builds one from parts you already know: a buffer, a gain stage and a tone control, all on a single 9 V battery.

## 1. Why go active

A passive bass's tone depends on everything it is plugged into (Bass 1): the cable's capacitance, the pots, the amp's input. An active preamp changes three things:

- **A buffer** isolates the pickups, so the cable and amp no longer load them.
- **Gain** makes the signal stronger and less sensitive to noise along the way.
- **Active EQ** can boost as well as cut, at chosen frequencies.

The costs are a battery, a little noise, and silence when the battery dies, unless you fit a switch that bypasses the preamp.

## 2. The buffer

A voltage follower with a 1 MΩ bias resistor (Electricity 5, Buffers) presents a very light load to the pickups. The tone you get is the pickup's own, close to the bottom line of the table in Bass 1, section 5: a strong resonant peak, no longer moved by the cable. Its output impedance is a few ohms, so even a long cable has no effect on the tone.

If that is brighter than you like, load the pickup deliberately: a resistor from the input to $V_mid$ smaller than 1 MΩ, such as 470k, or a passive tone control before the buffer, brings the peak back down.

## 3. A single-supply gain stage

From one 9 V battery, everything is centred on a virtual ground of 4.5 V (Electricity 5, One supply).

@@@
input ── 100 nF ──┬── op-amp + input
                  │
                1 MΩ
                  │
                V_mid (4.5 V)
@@@

A non-inverting stage gives gain without loading the pickups. Its gain resistor goes to $V_mid$ through a capacitor, so the 4.5 V bias is not amplified:

@@@ math
G = 1 + R_f / R_g
With 10k for both: G = 2     +6 dB
Input corner: f = 1 / (2π × 1M × 100n) = 1.6 Hz
Gain corner, 10 µF in series with the 10k: f = 1 / (2π × 10k × 10µ) = 1.6 Hz
@@@

Both corners sit far below a bass's 41 Hz low E, so the lowest notes keep their full weight.

## 4. Active EQ: the Baxandall

The classic boost-and-cut tone control is the **Baxandall** circuit, built around one inverting op-amp stage whose input and feedback networks both change with the knobs. At the centre of each pot the stage has a gain of exactly −1: a flat response, upside down, which you cannot hear.

**The bass network.** From the stage's input, R1 = 10k leads to one end of a 100k linear bass pot, and from the pot's other end R2 = 10k leads to the op-amp's output. A 47 nF capacitor bridges each half of the pot, from each end to the wiper, and the wiper feeds the op-amp's − input through R3 = 4.7k. At high frequencies the capacitors short out the pot and the bass control has no effect; at low frequencies they are open, and moving the wiper towards the input end makes the gain rise towards $(100k + 10k)/10k = 11$, or fall towards $1/11$ at the other end.

**The treble network.** A second 100k linear pot has 4.7 nF capacitors from its ends to the input and to the output, and its wiper feeds the − input through R4 = 4.7k. At low frequencies those capacitors are open, so the treble control acts only on the highs.

**The + input** goes to $V_mid$. The buffer before the stage also sits at 4.5 V, so the two connect directly without a coupling capacitor.

An AC analysis of exactly these values:

@@@
setting          41 Hz       100 Hz      1 kHz       3 kHz       10 kHz
both centred     0 dB        0 dB        0 dB        0 dB        0 dB
bass full up     +16 dB      +10 dB      +0.2 dB     0 dB        0 dB
bass full down   −16 dB      −10 dB      −0.2 dB     0 dB        0 dB
treble full up   −0.1 dB     −0.2 dB     +0.8 dB     +5 dB       +12 dB
treble full down +0.1 dB     +0.2 dB     −0.8 dB     −5 dB       −12 dB
@@@

For a bass control that acts lower down, raise the 47 nF capacitors: with 100 nF the bass boost is +12 dB at 41 Hz but only +5 dB at 100 Hz. Drive the Baxandall from a buffer, because at full boost its input impedance falls to about 10k.

## 5. Headroom: 9 V or 18 V

A TL072 on 9 V can swing its output about 3 V either side of 4.5 V before it clips (Electricity 5, Real limits). Full bass boost multiplies the low notes by about 6:

@@@ math
Full boost, 16 dB: 10^(16/20) = 6.3     times the signal
A 0.5 V peak low note at full boost: 0.5 × 6.3 = 3.2 V peak     more than 9 V can swing
@@@

Either keep the boost moderate, or run the preamp from 18 V, two 9 V batteries in series, which allows about 7.5 V either side of a 9 V midpoint. Many commercial preamps offer 18 V for exactly this reason.

## 6. Battery and the stereo jack switch

- The battery's **positive** goes to the preamp's supply, through a 1N5817 Schottky diode in case the clip is touched on backwards.
- Its **negative** goes to the **ring** of a stereo output jack. Plugging in a mono cable joins ring and sleeve, which completes the circuit (Bass 2).
- **Decouple** with 100 µF and 100 nF across the supply, and make $V_mid$ from two 100k resistors with 47 µF.

Battery life follows from the current (Electricity 3):

@@@ math
TL072, about 2.8 mA in all: t ≈ 0.8 × 500 / 2.8 ≈ 140 h
TL062, about 0.4 mA in all: t ≈ 0.8 × 500 / 0.4 = 1000 h     quieter on the battery, slightly hissier
@@@

## 7. The output and the volume control

- **Output stage**: a 100 Ω resistor in series with the op-amp's output (it keeps the op-amp stable into cable capacitance), then 10 µF to the jack's tip, with 100k from the tip side to ground so the output rests at 0 V and does not thump when plugged in.
- **Volume before the preamp**: a 250k audio pot feeding the buffer, as in a passive bass. Simple, but it loads the pickups.
- **Volume after the preamp**: a 10k to 50k audio pot at the output. The preamp's output impedance is low, so the pot's value hardly matters and it no longer loads the pickups. This is the usual active arrangement.

## 8. Building and installing it

- Build it on stripboard or a small PCB (Fusion 1 to 3), sized for the control cavity.
- Test it on the bench first with a battery, a pickup or a signal source, and an amp, before it goes near the bass.
- Keep the input wiring short and away from the output wiring, and keep the cavity shielded (Bass 2).
- Fit a **passive/active switch**, a mini toggle or push-pull pot that routes the pickups straight to the jack, so the bass still plays when the battery is flat.

## 9. Worked design: the complete preamp

1. **Power**: 9 V battery, positive through a 1N5817, negative to the stereo jack's ring. 100 µF and 100 nF across the supply. $V_mid$: two 100k and 47 µF.
2. **Input and buffer with gain** (TL072, half A): 100 nF in, 1 MΩ to $V_mid$, non-inverting with $R_f$ = 10k and $R_g$ = 10k in series with 10 µF to $V_mid$. Gain 2.
3. **Baxandall** (TL072, half B), driven straight from half A: R1 = R2 = 10k, 100k linear bass pot with two 47 nF, R3 = 4.7k; 100k linear treble pot with two 4.7 nF, R4 = 4.7k; + input to $V_mid$.
4. **Output**: 100 Ω, then 10 µF to lug 3 of a 25k audio volume pot, whose lug 1 goes to ground and whose wiper goes to the jack's tip. The pot also holds the output at 0 V, so it replaces the 100k.
5. **Check on the bench**: 4.5 V at $V_mid$ and at both op-amp outputs with no signal; about 3 mA from the battery; flat response with both knobs centred.

The low-frequency corners are all below 2 Hz, the EQ matches the table in section 4, and the total gain at centre is 2, so the active bass sounds like the passive one, a little louder and no longer at the mercy of its cable.

## 10. Common mistakes

- **No bias resistor at the input.** The op-amp drifts to a rail and nothing comes out.
- **The battery wired to ground instead of the jack's ring.** It runs flat in days.
- **Too much boost on 9 V**, which clips the lowest notes.
- **Coupling capacitors sized for a voice**: a 20 Hz corner thins out a low E.
- **No passive bypass**, so a dead battery ends the gig.

## 11. Practice

1. What does a buffer right after the pickups change, and what stays the same?
2. Design a non-inverting stage with a gain of 3 and say where its gain resistor connects.
3. Why does the Baxandall's gain at centre come out as exactly −1?
4. Roughly how much boost does the worked Baxandall give at 41 Hz and at 100 Hz?
5. A note peaks at 0.4 V and the bass control adds 12 dB. Will a 9 V TL072 preamp clip?
6. How long will a TL072 preamp drawing 2.8 mA run from a 500 mAh battery?
7. Why does the output have 100k to ground after its coupling capacitor?
8. Why is the volume control usually placed after an active preamp?

## 12. Answers

1. The cable and amp no longer load the pickups, so the tone stops changing with them. The pickups' own tone, set by their light load, stays.
2. $G = 1 + R_f / R_g = 3$, for example $R_f$ = 20k and $R_g$ = 10k. $R_g$ goes to $V_mid$ through a capacitor.
3. With the pot centred the input and feedback networks are identical, so $R_f = R_in$ at every frequency and $G = −1$.
4. About +16 dB at 41 Hz and +10 dB at 100 Hz.
5. 12 dB is $10^(12/20) ≈ 4$ times, so the note becomes about 1.6 V peak, inside the roughly 3 V a 9 V supply allows: no.
6. $t ≈ 0.8 × 500 / 2.8 ≈ 140 h$.
7. It holds the output at 0 V, so there is no thump when a cable is plugged in.
8. The preamp's low output impedance makes the pot's value unimportant, and the pot no longer loads the pickups.

## 13. Before moving on

[] I can explain what a buffer does to a pickup and to its cable
[] I can build a single-supply gain stage with corners well below 41 Hz
[] I can explain how a Baxandall boosts and cuts, and use the tested values
[] I check headroom, and use 18 V when the boost demands it
[] I wire the battery through the stereo jack's ring, with reverse protection
[] I can design the output stage and place the volume control
[] I fit a passive bypass and test the preamp on the bench before installing it

## 14. Programs to build

++ Build the buffer and gain stage on a breadboard from a 9 V battery and confirm 4.5 V at the bias points before plugging in a bass.
++ Simulate the Baxandall in LTspice with the values from section 4 and reproduce the table, then try 100 nF bass capacitors.
++ Build the complete preamp from section 9 on stripboard and measure its current, then work out the battery life.
++ Run the same preamp from 18 V and find the bass boost at which a hard-played low E starts to clip on 9 V but not on 18 V.
++ Install a preamp in a bass with a passive/active switch and a stereo jack.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: Bass 1 — Pickups

Induction, note frequencies, coil types, the pickup as a circuit, resonance, measuring and noise.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| What does a moving steel string change in a pickup's coil? | The magnetic flux through it | flux, the flux, magnetic flux | From string to signal |
| Does a pickup's output follow the string's position or its velocity? | Its velocity | velocity, speed | From string to signal |
| Frequency of a bass's open low E | 41.2 Hz | 41.2, 41 Hz, 41.2Hz | From string to signal |
| Frequency of a bass's open A | 55 Hz | 55, 55.0 Hz, 55Hz | From string to signal |
| How many frets double a string's frequency? | 12 | twelve, 12 frets | From string to signal |
| Which pickup position sounds brighter, neck or bridge? | Bridge | the bridge, bridge pickup | From string to signal |
| How does a split-coil pickup cancel hum? | Its halves have opposite polarity and winding, so hum cancels while the string's signal adds |  | Pickup types and hum |
| Noise that drops when you touch the strings | Electrostatic buzz | electrostatic, buzz, electrostatic noise | Pickup types and hum |
| What cures magnetic hum? | Hum-cancelling coils, or distance from the source |  | Pickup types and hum |
| What does a meter read across a pickup's leads? | Its DC resistance | DC resistance, DCR, resistance | The pickup as a circuit |
| Rough capacitance of instrument cable per metre | About 100 pF | 100 pF, 100pF, 100 | The pickup as a circuit |
| Write the formula for a pickup's resonant frequency | $f_r = 1 / (2π √(L C))$, with C the total capacitance across it |  | The pickup as a circuit |
| Roll-off above a pickup's resonance, in dB per decade | 40 dB per decade | 40, 40 dB, -40 dB/decade | The pickup as a circuit |
| Do 500k pots make a bass brighter or darker than 250k? | Brighter | brighter | The pickup as a circuit |
| What does a longer cable do to a pickup's resonant peak? | Moves it lower in frequency | lowers it, moves it down, lower | The pickup as a circuit |
| Where should a pickup's DC resistance be measured? | Across its own leads, disconnected | across its own leads, at its leads | Measuring a pickup |
| What does a thin, quiet sound with two pickups on suggest? | One pickup is out of phase | out of phase, phase | Measuring a pickup |
| Meter that measures a pickup's inductance | An LCR meter | LCR meter, LCR, component tester | Measuring a pickup |
| LTspice analysis that shows a pickup's resonant peak | An AC analysis | .ac, AC analysis, ac | Simulating a pickup |
| What should a load resistor's value be set to for .step param RL? | {RL} | braces, {RL} | Simulating a pickup |


---


## Deck: Bass 2 — Passive controls & wiring

Pots and tapers, volume, tone, two-pickup wiring, jacks, grounding, shielding and troubleshooting.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Which pot lug is the wiper? | Lug 2 | 2, the middle lug, middle | Potentiometers |
| Taper for a volume control | Audio, logarithmic | audio, log, logarithmic, A | Potentiometers |
| What does an audio pot read from lug 1 to the wiper at half rotation? | About 10 to 15% of its total | 10 to 15%, 10-15%, 10% | Potentiometers |
| Usual pot value for single-coil basses | 250k | 250 k, 250 kΩ, 250kΩ | Potentiometers |
| On a volume pot, which lug takes the pickup? | Lug 3 | 3, lug three | Volume and tone |
| Why does a volume pot shape the tone even on full? | Its full resistance always loads the pickup |  | Volume and tone |
| Part that keeps treble as the volume is turned down | A treble bleed capacitor | treble bleed, treble bleed cap | Volume and tone |
| Usual tone capacitor in a bass | 47 nF | 47nF, 0.047 µF, 0.047 uF, 47 | Volume and tone |
| What do the tone control and pickup do when the tone is fully down? | Resonate at a few hundred hertz, cutting the highs |  | Volume and tone |
| In standard J wiring, what does one volume at zero do? | Silences both pickups | kills both, mutes both | Two pickups |
| Wiring that lets each volume turn its own pickup off | Independent volumes | independent volume, independent | Two pickups |
| What does series wiring do to two pickups' sound? | Louder, fatter and darker | louder and darker, fatter | Two pickups |
| Which part of a mono plug carries the signal? | The tip | tip | Jack, ground and shielding |
| Which stereo jack contact does an active bass's battery negative go to? | The ring | ring | Jack, ground and shielding |
| Wire that makes buzz drop when you touch the strings | The bridge ground | bridge ground, bridge wire, string ground | Jack, ground and shielding |
| Does shielding stop magnetic hum? | No | no | Jack, ground and shielding |
| What must every part of a cavity's shielding read to ground? | 0 Ω | 0 ohms, zero, 0 | Jack, ground and shielding |
| What do you do to a pot's back before soldering a ground to it? | Scrape or sand a spot | scrape it, sand it, scrape or sand it | Wiring it up |
| What do you check first when one pickup is dead? | Its DC resistance across its own leads |  | Wiring it up |
| What usually causes a crackle as a knob turns? | A dirty pot | dirty pot, dirt in the pot | Wiring it up |


---


## Deck: Bass 3 — Active preamps

Buffers, single-supply gain, the Baxandall, headroom, battery switching and the output stage.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| What does a buffer after the pickups stop the cable from doing? | Loading the pickups and changing the tone |  | The buffer |
| Bias resistor at a bass preamp's input | 1 MΩ to the virtual ground | 1 MΩ, 1M, 1 Meg, 1 megohm | The buffer |
| Virtual ground of a 9 V preamp | 4.5 V | 4.5, 4.5V | Gain on one supply |
| Gain of a non-inverting stage with Rf = Rg = 10k | 2 | two, 6 dB | Gain on one supply |
| Why does Rg go to the virtual ground through a capacitor? | So the stage does not amplify the 4.5 V bias |  | Gain on one supply |
| Corner of 10 µF with 10k | 1.6 Hz | 1.6, 1.59 Hz | Gain on one supply |
| Gain of a Baxandall with both knobs centred | −1 | -1, minus one, 0 dB | Active EQ |
| Pot taper used in a Baxandall | Linear | linear, B | Active EQ |
| Bass boost of the worked Baxandall at 41 Hz | About 16 dB | 16 dB, +16 dB, 16 | Active EQ |
| Treble boost of the worked Baxandall at 10 kHz | About 12 dB | 12 dB, +12 dB, 12 | Active EQ |
| What do the capacitors across the bass pot do at high frequencies? | Short it out, so the bass control has no effect |  | Active EQ |
| Factor by which +16 dB multiplies a signal | About 6.3 | 6.3, 6 | Headroom and power |
| Why do some preamps run from 18 V? | More headroom before the output clips | headroom, more headroom | Headroom and power |
| Battery life of 2.8 mA from 500 mAh, with an 80% margin | About 140 hours | 140 h, 140, 143 hours | Headroom and power |
| Low-power op-amp for a long battery life | TL062 | the TL062 | Headroom and power |
| Resistor in series with a preamp's output | 100 Ω | 100 ohms, 100, 100R | Output and installing |
| Why does the output have 100k to ground after its capacitor? | So it rests at 0 V and does not thump | to stop a thump, no thump | Output and installing |
| Usual place for the volume pot in an active bass | After the preamp | after, at the output | Output and installing |
| Switch that lets an active bass play with a flat battery | A passive bypass switch | passive/active switch, passive bypass, bypass switch | Output and installing |
| Current drawn by the worked preamp | About 3 mA | 3 mA, 3mA, 3 | Worked preamp |
| What should you measure at the op-amp outputs before plugging in a bass? | About 4.5 V, the virtual ground | 4.5 V, 4.5, the bias | Worked preamp |
