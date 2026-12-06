# Study Material — Bass Electronics (Bass 6)

Bass 6, a tuner built on an Arduino. Its module map, prerequisites and
questions are in structure_bass.md. The sketch in section 8 was compiled for an
Arduino Uno, and its pitch detector was tested on synthetic bass notes, before
it went into the lesson. See AUTHORING.md.


# PART 1 — LESSONS


---


## Bass 6 — A Bass Tuner with an Arduino

*Lesson version 1*

!! FULL LESSON. Covers what a tuner measures, notes, frequencies and cents, the signal chain from pickup to the Arduino's analog input, sampling at a steady rate, why counting zero crossings fails on a bass, finding the period with the normalised square difference, turning a frequency into a note and cents, the complete sketch, calibrating against a reference tone, and showing the result. Pairs with the "Bass 6" deck. Budget about 3 hours, plus building time. Do Electricity 5, C++ 7 and Bass 1 first.

A tuner is a small project that uses almost everything so far: the pickup's signal (Bass 1), an op-amp preamp (Electricity 5), steady sampling with `analogRead` and `micros()` (C++ 7), arrays and integer sizes (C++ 2 and C++ 4), and one genuinely useful piece of signal processing. The finished tuner reads a bass's open strings to within a cent or two, three times a second.

## 1. What a tuner measures

A tuner measures the **fundamental frequency** of a note: how many times per second the waveform repeats. That sounds simple, but a plucked bass string is far from a sine wave. Its harmonics are strong, they fade at different rates, and on the low strings the second harmonic can be louder than the fundamental itself. A good pitch detector has to find the repetition of the whole waveform, not just its loudest component.

Tuning accuracy is measured in **cents**: a hundredth of a semitone. Two strings a few cents apart beat slowly against each other when played together, which is why a tuner that reads to a cent or two is worth having.

## 2. Notes, frequencies and cents

Notes are numbered in semitones, with note 69 at A4, 440 Hz. Each semitone multiplies the frequency by $2^(1/12)$:

@@@ math
n = 69 + 12 log2(f / 440)     the note number, not rounded
f = 440 × 2^((n − 69) / 12)
cents = 1200 log2(f / f_note)     how far f is from the nearest note
@@@

@@@
string     note    number    frequency
5th, low   B0      23        30.87 Hz
4th        E1      28        41.20 Hz
3rd        A1      33        55.00 Hz
2nd        D2      38        73.42 Hz
1st        G2      43        98.00 Hz
@@@

### Worked example: how sharp is it?

A low E string measures 41.5 Hz.

@@@ math
cents = 1200 log2(41.5 / 41.203) ≈ +12.4     about an eighth of a semitone sharp: loosen it
@@@

## 3. The signal chain

Use the pickup preamp from Electricity 5 (Building it right): an MCP6002 on the Arduino's 5 V, with a 1 MΩ input, a gain of 11 and its output centred on 2.5 V, straight into A0.

- With no note playing, A0 reads about 512.
- A normal note swings the input across most of the 0 to 5 V range. A hard pluck clips at the rails, which does not matter for finding the pitch.
- Join the bass's ground, the preamp's ground and the Arduino's GND.

## 4. Sampling at a steady rate

The detector needs samples taken at an exactly even rate. `analogRead` takes about 112 µs on an Uno, so 4000 samples a second, one every 250 µs, leaves time to spare. The sketch waits for each sample's moment with `micros()`, using the overflow-safe comparison from C++ 7:

@@@
unsigned long next = micros();
for (int i = 0; i < N; i++) {
  while ((long)(micros() - next) < 0) { }  // wait for this sample's moment
  next += SAMPLE_US;
  buf[i] = analogRead(INPUT_PIN) >> 2;      // 10 bits down to 8
}
@@@

- **512 samples** at 4 kHz is 128 ms: almost four cycles of the low B, which the detector needs.
- **8 bits per sample** keeps the buffer to 512 bytes of the Uno's 2 KB (C++ 5, Memory on an Uno). The low two bits are mostly noise anyway.
- **Half the sample rate**, 2 kHz, is the highest frequency the samples can represent. Harmonics above it fold back as false frequencies, called **aliasing**. The preamp's treble roll-off keeps most of them out; a second RC low-pass at about 1 kHz keeps out more.

## 5. Why counting zero crossings fails

The obvious method is to count how often the signal crosses its midpoint. On a sine wave it works perfectly. On a bass it does not: strong harmonics add extra crossings within each cycle, and as the harmonics fade at different rates, the number of extra crossings changes from one cycle to the next. The reading jumps between the right note and an octave or a fifth above it. Heavy filtering helps, but a better method is simpler than the filtering.

## 6. Finding the period: the normalised square difference

Compare the signal with a copy of itself delayed by τ samples. When τ is exactly one period, the two line up and every peak meets a peak. The **normalised square difference** measures how well they line up, from 1 for a perfect match down to −1:

@@@ math
n(τ) = 2 Σ x_i x_{i+τ} / (Σ (x_i^2 + x_{i+τ}^2))     x is each sample minus the block's average
@@@

The normalisation matters. The plain correlation, the top line alone, also peaks at the period, but each step of delay leaves fewer samples overlapping, which drags the peak towards shorter delays. In testing on synthetic bass notes, that bias put the low strings out by 5 cents on a typical reading and nearly 30 cents on a bad one. Dividing by the energy of the overlapping parts removes it.

To read the period off $n(τ)$:

1. **Skip the first lobe.** Near τ = 0 the signal matches itself trivially. Start the search after $n(τ)$ first goes negative.
2. **Find the strongest peak**, then take the **first** peak within 90% of it. Two periods match almost as well as one, and this rule picks the single period.
3. **Interpolate.** The true peak lies between two samples. Fitting a parabola through the peak value b and its neighbours a and c finds the fraction:

@@@ math
δ = (a − c) / (2 (a − 2b + c))
f = f_s / (τ + δ)     f_s is the sample rate, 4000 Hz
@@@

On synthetic notes for every string, with strong and with weak fundamentals, noise and 8-bit samples, single readings were typically within a cent, and nearly always within about 3 cents. The sketch averages four readings, which steadies the display further.

## 7. From frequency to note and cents

@@@
float n = 69 + 12 * log(f / 440.0) / log(2.0);
int note = (int)floor(n + 0.5);           // nearest note
float cents = (n - note) * 100;
// name: NAMES[note % 12]; octave: note / 12 - 1
@@@

Note 28 gives `NAMES[4]`, "E", and octave `28 / 12 - 1`, which in integer arithmetic is 1: E1.

## 8. The complete sketch

It needs the Electricity 5 preamp on A0 and, optionally, three LEDs with 220 Ω resistors on pins 2, 3 and 4 for flat, in tune and sharp.

@@@
// Bass tuner: samples the pickup preamp on A0 (Electricity 5), finds the pitch
// with the normalised square difference method, and shows the note and cents.
const uint8_t INPUT_PIN = A0;
const uint8_t LED_FLAT = 2, LED_OK = 3, LED_SHARP = 4;
const unsigned long FS = 4000;               // samples per second
const unsigned long SAMPLE_US = 1000000UL / FS;
const int N = 512;                           // samples per reading: 128 ms
const int MINLAG = 8;                        // 500 Hz
const int MAXLAG = 160;                      // 25 Hz
const float CAL = 1.000;                     // set against a reference tone (section 9)

uint8_t buf[N];
int16_t nsdf[MAXLAG + 2];
const char* const NAMES[12] = {"C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"};

float history[4];
int count = 0;

void setup() {
  Serial.begin(115200);
  pinMode(LED_FLAT, OUTPUT);
  pinMode(LED_OK, OUTPUT);
  pinMode(LED_SHARP, OUTPUT);
}

// Fill buf with N samples taken exactly SAMPLE_US apart.
void sampleBlock() {
  unsigned long next = micros();
  for (int i = 0; i < N; i++) {
    while ((long)(micros() - next) < 0) { }  // wait for this sample's moment
    next += SAMPLE_US;
    buf[i] = analogRead(INPUT_PIN) >> 2;      // 10 bits down to 8
  }
}

// Returns the frequency in hertz, or 0 when there is no clear note.
float detectPitch() {
  long sum = 0;
  for (int i = 0; i < N; i++) sum += buf[i];
  int mean = sum / N;

  int peak = 0;
  for (int i = 0; i < N; i++) {
    int d = abs(buf[i] - mean);
    if (d > peak) peak = d;
  }
  if (peak < 8) return 0;                    // too quiet: no note

  // m holds the sum of squares of both overlapping parts; it shrinks with the lag
  long m = 0;
  for (int i = 0; i < N; i++) {
    int d = buf[i] - mean;
    m += 2L * d * d;
  }
  for (int lag = 1; lag <= MAXLAG + 1; lag++) {
    int a = buf[lag - 1] - mean;
    int b = buf[N - lag] - mean;
    m -= (long)a * a + (long)b * b;          // the overlap loses one sample at each end
    if (lag < MINLAG - 1) continue;
    long r = 0;
    for (int i = 0; i + lag < N; i++) {
      int d0 = buf[i] - mean;
      int d1 = buf[i + lag] - mean;
      r += (long)d0 * d1;
    }
    nsdf[lag] = (m > 0) ? (int16_t)(60000.0 * r / m) : 0;   // 2r/m, scaled to ±30000
  }

  // skip the lobe around lag 0, then find the strongest peak
  int start = MINLAG;
  while (start < MAXLAG && nsdf[start] > 0) start++;
  int best = 0;
  for (int L = start; L <= MAXLAG; L++) {
    if (nsdf[L] > nsdf[L - 1] && nsdf[L] >= nsdf[L + 1] && nsdf[L] > best) best = nsdf[L];
  }
  if (best < 15000) return 0;                // no clear repetition: no note

  // the first peak within 90% of the strongest is the period
  for (int L = start; L <= MAXLAG; L++) {
    if (nsdf[L] > nsdf[L - 1] && nsdf[L] >= nsdf[L + 1] && nsdf[L] >= 0.9 * best) {
      float a = nsdf[L - 1], b = nsdf[L], c = nsdf[L + 1];
      float den = a - 2 * b + c;
      float delta = (den != 0) ? 0.5 * (a - c) / den : 0;   // parabolic interpolation
      return CAL * FS / (L + delta);
    }
  }
  return 0;
}

void showNote(float f) {
  float n = 69 + 12 * log(f / 440.0) / log(2.0);
  int note = (int)floor(n + 0.5);
  float cents = (n - note) * 100;

  Serial.print(f, 2);
  Serial.print(" Hz  ");
  Serial.print(NAMES[note % 12]);
  Serial.print(note / 12 - 1);
  Serial.print("  ");
  if (cents >= 0) Serial.print('+');
  Serial.print(cents, 1);
  Serial.println(" cents");

  digitalWrite(LED_FLAT, cents < -3);
  digitalWrite(LED_OK, cents >= -3 && cents <= 3);
  digitalWrite(LED_SHARP, cents > 3);
}

void loop() {
  sampleBlock();
  float f = detectPitch();
  if (f <= 0) {
    count = 0;
    digitalWrite(LED_FLAT, LOW);
    digitalWrite(LED_OK, LOW);
    digitalWrite(LED_SHARP, LOW);
    return;
  }
  // a jump of more than a semitone is a new note: start the average again
  if (count > 0) {
    float last = history[(count - 1) % 4];
    if (fabs(1200 * log(f / last) / log(2.0)) > 100) count = 0;
  }
  history[count % 4] = f;
  count++;
  int k = (count < 4) ? count : 4;
  float avg = 0;
  for (int i = 0; i < k; i++) avg += history[i];
  showNote(avg / k);
}
@@@

Things to notice:

- **`(long)d0 * d1`**: each product fits in an `int`, but the sum of hundreds of them does not (C++ 2, Overflow and conversions), so the products are added into a `long`.
- **`nsdf` is stored as `int16_t`**, the ratio scaled to ±30000, which halves its memory compared with `float`.
- **Memory**: compiled for an Uno it uses about 6.7 KB of program space and 1.1 KB of the 2 KB of RAM.
- **Speed**: each reading is 128 ms of sampling and roughly as long again of arithmetic, about three readings a second.

## 9. Calibrating against a reference tone

An Uno's processor runs from a ceramic resonator, accurate to a few tenths of a percent. That is enough to put every reading out by several cents:

@@@ math
A clock 0.5% fast: 1200 log2(1.005) ≈ 8.6 cents     every note reads that much flat
@@@

Correct it once against a reference whose frequency you trust: a tone generator app on a phone or computer, whose audio clock is far more accurate.

1. Play a 110 Hz tone (A2) into the preamp's input, from the device's headphone output, at low volume so it does not clip.
2. Read the frequency the tuner reports, say 110.35 Hz.
3. Set `CAL` to $110 / 110.35 = 0.99683$ and upload again.

Use 110 Hz rather than 440 Hz: at 4 kHz, 440 Hz has a period of only 9 samples, too few for precise interpolation, while 110 Hz has 36.

## 10. Showing the result

- **The Serial Monitor** shows each reading: `41.21 Hz  E1  +0.4 cents`.
- **Three LEDs** show flat, in tune within ±3 cents, and sharp at a glance.
- **The Serial Plotter** or Python (Bridge 1 and Bridge 3) draws the cents as you play, which shows how a note's pitch settles after the pluck.
- **A small display** works, with one catch: a graphics library for a 128 × 64 OLED keeps a 1 KB screen buffer, which will not fit beside this sketch's buffers. Use a 128 × 32 display, a character LCD, or a text-only OLED library that keeps no buffer (C++ 8, Libraries).

## 11. Common mistakes

- **The input not centred on 2.5 V**, so one side of every wave clips flat and the detector sees a distorted shape.
- **Too quiet an input**: below the `peak < 8` threshold the tuner shows nothing.
- **Summing products into an `int`**: it overflows, and the readings become nonsense.
- **Skipping calibration**: everything reads a few cents out, consistently.
- **Measuring during the attack**: the first moments of a pluck are noisy. The averaging hides most of this; let the note ring.

## 12. Practice

1. What is the note number of a 55 Hz A, and how many cents is 55.5 Hz away from it?
2. Why does counting zero crossings misread a bass note?
3. What does $n(τ)$ = 1 mean?
4. Why does the plain correlation read the low strings sharp?
5. Why take the first peak within 90% of the strongest, rather than the strongest itself?
6. At 4 kHz, what period in samples does a 41.2 Hz note have, and what does one sample of error cost in cents?
7. Why are the products summed into a `long`?
8. The tuner reads a 110 Hz reference as 109.6 Hz. What value goes into `CAL`?

## 13. Answers

1. Note 33. $1200 log2(55.5 / 55) ≈ +15.7$ cents.
2. Strong harmonics add extra crossings, and their number changes as the harmonics fade, so the count jumps between the true note and higher ones.
3. The signal and its copy delayed by τ match perfectly: τ is a whole number of periods.
4. Each step of delay leaves fewer samples overlapping, which pulls the correlation's peak towards shorter delays, and so higher frequencies.
5. Two periods match almost as well as one; the first strong peak is the single period.
6. About 97 samples. One sample is about $1200 log2(97/96) ≈ 18$ cents, which is why the interpolation matters.
7. A single product fits an `int`, but the sum of hundreds of them overflows one.
8. $110 / 109.6 = 1.00365$.

## 14. Before moving on

[] I can convert between frequency, note number and cents
[] I can feed a pickup into the Arduino through the preamp, centred on 2.5 V
[] I sample at a steady rate with micros(), and know why aliasing matters
[] I can explain why zero crossings fail on a bass and how the normalised square difference works
[] I can pick the period's peak and interpolate it to a fraction of a sample
[] I calibrate the tuner against a reference tone
[] I know the sketch's memory use and what fits beside it

## 15. Programs to build

++ Build the tuner from sections 3 and 8, calibrate it at 110 Hz, and tune a bass with it against another tuner.
++ Print the cents for a whole note as it rings, plot them in Python (Bridge 3), and look at how the pitch settles after the pluck.
++ Implement the zero-crossing method for comparison and record how often it reads the wrong note on each string.
++ Prototype the detector in Python with NumPy (Python Unit 8) on a recorded note, and try sample rates of 2, 4 and 8 kHz.
++ Add a 128 × 32 OLED or a character LCD to show the note name and a cents bar.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: Bass 6 — Tuner

Cents and note numbers, sampling, why zero crossings fail, the normalised square difference, and calibration.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| What does a tuner measure? | The fundamental frequency | fundamental, the fundamental, pitch | Notes and cents |
| How many cents in a semitone? | 100 | a hundred, one hundred | Notes and cents |
| Note number of A4 | 69 | sixty-nine | Notes and cents |
| Note number of a bass's low E | 28 | twenty-eight | Notes and cents |
| Formula for how many cents f is from a note | $1200 log2(f / f_note)$ | 1200 log2(f/fnote), 1200*log2(f/f_note) | Notes and cents |
| Sample rate the tuner uses | 4 kHz | 4000 Hz, 4kHz, 4000 | Getting the signal in |
| Time analogRead takes on an Uno | About 112 µs | 112 us, 112 µs, 112 | Getting the signal in |
| Highest frequency 4 kHz samples can represent | 2 kHz | 2000 Hz, 2kHz, 2000 | Getting the signal in |
| What are harmonics above half the sample rate turned into? | Aliases: false lower frequencies | aliasing, aliases | Getting the signal in |
| Why store each sample in 8 bits? | To fit the buffer in the Uno's RAM | to save RAM, RAM, memory | Getting the signal in |
| Why does counting zero crossings fail on a bass? | Harmonics add extra crossings that change as they fade |  | Finding the period |
| Value of the normalised square difference at a perfect match | 1 | one | Finding the period |
| Why skip the first lobe of n(τ)? | Near zero delay the signal trivially matches itself |  | Finding the period |
| Which peak does the tuner take as the period? | The first peak within 90% of the strongest |  | Finding the period |
| What does parabolic interpolation find? | The fraction of a sample where the true peak lies |  | Finding the period |
| Why are the products summed into a long? | The sum of hundreds overflows an int | overflow, an int overflows | Note, cents and the sketch |
| RAM the tuner sketch uses on an Uno | About 1.1 KB | 1.1 KB, 1120 bytes, 1.1KB | Note, cents and the sketch |
| Why calibrate an Uno-based tuner? | Its ceramic resonator can be off by several cents |  | Calibrate and display |
| Reference tone the lesson calibrates with | 110 Hz | A2, 110, 110Hz | Calibrate and display |
| CAL for a 110 Hz reference read as 110.35 Hz | 0.99683 | 0.9968, 0.997 | Calibrate and display |
| Why does a 128 × 64 OLED graphics library not fit beside the tuner? | Its screen buffer needs 1 KB of RAM |  | Calibrate and display |
