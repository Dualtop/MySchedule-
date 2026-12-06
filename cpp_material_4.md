# Study Material — C++ (lessons 7 and 8: Arduino)

Part of the C++ topic; see cpp_material.md for how the files fit together.
Both lessons assume an Arduino Uno or a compatible board; Electricity 1 covers
the resistor and transistor maths they lean on.


# PART 1 — LESSONS


---


## C++ 7 — Arduino: Pins, Timing & Serial

*Lesson version 1*

!! FULL LESSON. Covers the sketch structure, digital outputs, digital inputs and INPUT_PULLUP, analogRead and the 10-bit ADC, PWM with analogWrite, Serial for talking to your laptop, why delay() blocks everything, timing with millis() that survives overflow, and debouncing a button. Pairs with the "C++ 7" deck. Budget about 2.5 hours. Needs an Arduino Uno, a breadboard, an LED, a 220 Ω resistor and a push button. Assumes Electricity 1.

An Arduino sketch is C++ with a small library on top. The library gives you functions for pins, time and serial; the C++ is everything from lessons 1 to 6. This lesson is the core of almost every project: read inputs, decide, drive outputs, report to your laptop, and do all of it without ever stopping.

## 1. The sketch structure

@@@
const uint8_t LED_PIN = 13;

void setup() {                 // runs once, after reset or power-on
    pinMode(LED_PIN, OUTPUT);
    Serial.begin(115200);
}

void loop() {                  // runs again and again, forever
    digitalWrite(LED_PIN, HIGH);
    delay(500);
    digitalWrite(LED_PIN, LOW);
    delay(500);
}
@@@

Behind the scenes the Arduino core supplies `main()`. It sets up the hardware, calls `setup()` once, then calls `loop()` in an endless loop. Globals declared above `setup()` are how the two share state.

Pin 13 drives the LED on the Uno's board, so this sketch needs no wiring at all.

## 2. Digital outputs

`pinMode(pin, OUTPUT)` makes a pin drive. `digitalWrite(pin, HIGH)` sets it to 5 V on an Uno, or 3.3 V on a 3.3 V board; `LOW` sets it to 0 V.

An external LED needs a series resistor (Electricity 1):

@@@
R = (V_supply - V_led) / I = (5 - 2.0) / 0.015 = 200 ohms    ->  use 220
@@@

!! Design for about 20 mA per pin; 40 mA is the absolute maximum, and the whole chip has a total limit of about 200 mA. Motors, relays, buzzers and LED strips need a transistor or MOSFET between the pin and the load (Electricity 1, the transistor as a switch).

## 3. Digital inputs and pull-ups

`digitalRead(pin)` returns `HIGH` or `LOW`. An input connected to nothing **floats**: it picks up noise and reads at random. Every input needs a defined level, which is what a pull-up or pull-down resistor gives it.

The Uno has pull-up resistors built in:

@@@
const uint8_t BUTTON_PIN = 2;

void setup() {
    pinMode(BUTTON_PIN, INPUT_PULLUP);     // internal pull-up to 5 V
}

void loop() {
    bool pressed = (digitalRead(BUTTON_PIN) == LOW);   // button wired to GND
}
@@@

Wire the button between the pin and GND. Released, the pull-up holds the pin HIGH; pressed, the button connects it to ground and it reads LOW. The logic is inverted, so name the variable for what it means, as above.

## 4. Analog input

`analogRead(pin)` measures the voltage on A0 to A5 and returns 0 to 1023: the Uno's analog-to-digital converter has 10 bits.

@@@
int counts = analogRead(A0);              // 0 to 1023
long mv = counts * 5000L / 1023;          // millivolts, in integer maths
@@@

Each count is about 4.9 mV (5 V / 1023), and nothing finer exists, however many decimals you print (Bridge 4, the resolution floor). The reference is the 5 V supply itself, so if the supply sags, every reading shifts with it.

A voltage divider (Electricity 1), or a sensor such as a thermistor placed in one, turns most sensors into a voltage that analogRead can measure. Never put more than 5 V, or less than 0 V, on an analog pin.

## 5. PWM output with analogWrite

`analogWrite(pin, value)` does not output an analog voltage. It switches the pin on and off rapidly, which is PWM (Electricity 2), with a duty cycle from 0 (always off) to 255 (always on).

@@@
analogWrite(9, 64);      // 25% duty: an LED at roughly quarter brightness
@@@

Only the pins marked `~` can do this: 3, 5, 6, 9, 10 and 11 on an Uno. The frequency is about 490 Hz, or about 980 Hz on pins 5 and 6. `analogWrite` sets the pin to output itself.

To fade an LED, change the duty a little at a time. To control a motor's speed, drive a MOSFET's gate from a PWM pin and let the MOSFET switch the motor's current.

## 6. Serial: talking to your laptop

@@@
void setup() {
    Serial.begin(115200);            // baud rate: must match the other end
}

void loop() {
    int counts = analogRead(A0);
    Serial.print(millis());
    Serial.print(',');
    Serial.println(counts);          // println ends the line
    delay(100);
}
@@@

`Serial.print` sends text over USB and `println` adds a line ending. Open **Tools > Serial Monitor** with the same baud rate, or read the lines from Python with pySerial exactly as in Bridge 1. One comma-separated line per reading is precisely the format Bridge 2 logs to CSV. `Serial.print(3.14159, 3)` prints a float with 3 decimals.

Reading single-character commands from the laptop:

@@@
if (Serial.available() > 0) {
    char c = Serial.read();          // one byte
    if (c == '1') digitalWrite(LED_PIN, HIGH);
    if (c == '0') digitalWrite(LED_PIN, LOW);
}
@@@

!! Pins 0 and 1 are the serial port's RX and TX. Anything wired to them interferes with uploading and with Serial, so keep them free.

## 7. Why delay() is a trap

`delay(500)` stops the whole program for half a second. Nothing else happens: buttons are not read, serial input piles up, every other output freezes. One blinking LED with delay() is fine. Two things blinking at different rates, or a blink plus a button that responds immediately, is impossible with delay().

The fix is never to wait. Check the time on every pass through `loop()`, and act only when enough of it has passed.

## 8. Timing with millis()

`millis()` returns the number of milliseconds since the board started, as an `unsigned long`.

@@@
const unsigned long BLINK_MS = 500;
unsigned long last_blink = 0;
bool led_on = false;

void loop() {
    unsigned long now = millis();
    if (now - last_blink >= BLINK_MS) {      // enough time has passed
        last_blink = now;
        led_on = !led_on;
        digitalWrite(LED_PIN, led_on ? HIGH : LOW);
    }
    // nothing waited, so code here runs thousands of times a second
}
@@@

Copy this pattern exactly. Two details matter:

- **Store times in unsigned long.** An int overflows after 32.767 seconds (lesson 2).
- **Subtract, then compare.** `millis()` wraps back to 0 after about 49.7 days. `now - last_blink >= BLINK_MS` still gives the right answer across the wrap, because unsigned subtraction wraps the same way. `now >= last_blink + BLINK_MS` breaks at the wrap.

For several independent timers, give each one its own `last_` variable and interval.

## 9. Debouncing a button

A mechanical button does not switch cleanly. Its contacts bounce for a few milliseconds, so one press reads as several fast presses; count presses without debouncing and you get three or four per click.

Accept a new state only after it has been stable for a short time:

@@@
const unsigned long DEBOUNCE_MS = 30;
bool stable = HIGH;              // the accepted state; HIGH means released, with INPUT_PULLUP
bool last_raw = HIGH;
unsigned long last_change = 0;
int presses = 0;

void loop() {
    bool raw = digitalRead(BUTTON_PIN);
    if (raw != last_raw) {             // it moved: restart the timer
        last_change = millis();
        last_raw = raw;
    }
    if (millis() - last_change >= DEBOUNCE_MS && raw != stable) {
        stable = raw;                  // held steady long enough: accept it
        if (stable == LOW) {           // a new press
            presses++;
            Serial.println(presses);
        }
    }
}
@@@

20 to 50 ms suits most buttons. The same idea, noticing the change and acting on the edge rather than the level, is how you make anything happen once per event instead of continuously.

## 10. Common mistakes, with the actual error text

- Upload fails with `avrdude: ser_open(): can't open device` and an access error: another program holds the port, usually a Serial Monitor in another window or your Python script (Bridge 1).
- `avrdude: stk500_recv(): programmer is not responding`: the wrong board or port is selected, or something is wired to pins 0 and 1.
- Garbled text in the Serial Monitor: its baud rate does not match `Serial.begin`.
- An input that reads HIGH and LOW at random: you forgot `INPUT_PULLUP` or an external resistor.
- A blink that stops after half a minute: the timer variable is an int and overflowed. Use unsigned long.

## 11. Practice

1. What does the Arduino core's hidden main() do with setup() and loop()?
2. Why does an unconnected input pin read at random, and what fixes it?
3. With INPUT_PULLUP and a button to GND, what does digitalRead return while the button is pressed?
4. analogRead(A0) returns 614. Roughly what voltage is on the pin?
5. Which Uno pins can do analogWrite, and what does analogWrite(9, 191) produce?
6. Why does `now - last >= interval` survive millis() wrapping when `now >= last + interval` does not?
7. Why can you not blink two LEDs at different rates with delay()?
8. One button press counts as three. What is happening, and what fixes it?

## 12. Answers

1. Sets up the hardware, calls setup() once, then calls loop() forever.
2. Nothing sets its voltage, so it picks up noise. A pull-up or pull-down resistor, such as INPUT_PULLUP.
3. LOW.
4. 614 × 5000 / 1023 ≈ 3001 mV, about 3.0 V.
5. 3, 5, 6, 9, 10 and 11. A PWM signal at 191/255, about 75% duty.
6. Unsigned subtraction wraps the same way millis() does, so the difference is still the true elapsed time; the addition overflows and compares wrongly.
7. delay() stops the whole program, so while one LED waits the other cannot change.
8. Contact bounce. Debounce it: accept a new state only after it has held steady for 20 to 50 ms.

## 13. Before moving on

[] I can write setup() and loop() and say what each one is for
[] I put a resistor in series with every LED and keep pin current near 20 mA
[] I wire buttons to GND and use INPUT_PULLUP
[] I can turn analogRead counts into millivolts in integer maths
[] I know which pins do PWM, and that analogWrite takes 0 to 255
[] I time everything with millis() and never block with delay() in a real project
[] I can debounce a button and act on the press, not the level

## 14. Programs to build

++ Blink two LEDs at 300 ms and 700 ms at the same time, using millis() and no delay().
++ Make a button toggle an LED on each press, with debouncing, and print the running press count over Serial.
++ Read a potentiometer on A0 and use it to set an LED's brightness with analogWrite (divide by 4 to go from 0–1023 to 0–255), printing both numbers over Serial.
++ Print `millis,reading` lines from a sensor on A0 every 100 ms, then log them with your Bridge 2 Python logger and plot them with Bridge 3.
++ Send '1' and '0' from the Serial Monitor, or from Python, to switch an LED, and reply with the new state each time.


---


## C++ 8 — Arduino: Sensors, Libraries & Interrupts

*Lesson version 1*

!! FULL LESSON. Covers installing and using libraries, starting from their example sketches, the I2C bus with Wire, SPI in brief, interrupts with attachInterrupt and volatile, reading shared data safely, structuring a whole project as a state machine, and keeping a project inside the Uno's memory. Pairs with the "C++ 8" deck. Budget about 2.5 hours. Do C++ 7 first.

Lesson 7 gave you pins, time and serial. Real projects add parts that talk a protocol (a temperature sensor, a display, an accelerometer) and events that cannot wait for the next pass through loop(). This lesson covers the three tools for that: libraries, the I2C and SPI buses, and interrupts. It ends by putting everything into one structure that scales to any project: a state machine driven by millis().

## 1. Libraries

A library is a class (lesson 6) that someone wrote for a part, usually with example sketches. Install one with **Tools > Manage Libraries**, search for the part's name, and prefer one from the part's maker (Adafruit, SparkFun, the chip vendor) or one that is widely used.

@@@
#include <Servo.h>         // angle brackets: an installed library

Servo arm;                 // a global object, constructed before setup()

void setup() {
    arm.attach(9);         // this library's begin(): connect to pin 9
}

void loop() {
    arm.write(90);         // an angle in degrees, 0 to 180
}
@@@

To aim the servo with a potentiometer, a reading of 0 to 1023 has to become an angle of 0 to 180. Arduino's `map()` rescales a value from one range to another: `int angle = map(analogRead(A0), 0, 1023, 0, 180);`. It works in whole numbers, so it drops any fraction, and it does not clamp: an input outside the first range gives an output outside the second, which `constrain()` fixes.

Every library follows the pattern you built in lesson 6: create a global object, call its begin method (here `attach`) in `setup()`, and call its other methods in `loop()`. Its header file (`.h`) is the class declaration, so reading it shows you every method and its parameters.

!! Start every new part from its library's example sketch, under **File > Examples > the library's name**. Get the example working unchanged first, then adapt it. If the unchanged example fails, the problem is the wiring or the part, not your code.

## 2. I2C with Wire

I2C connects many parts using two signal wires plus power: **SDA** (data) and **SCL** (clock). On an Uno they are A4 and A5, also brought out as two pins near AREF on newer boards. Each part has a 7-bit address, often fixed or set by a jumper: 0x76 for a BME280 sensor, 0x3C for a small OLED display.

A library usually does the talking. Underneath it uses the Wire library, which is also all you need for the first sketch to run when an I2C part does nothing, a scanner:

@@@
#include <Wire.h>

void setup() {
    Wire.begin();                         // join the bus as the controller
    Serial.begin(115200);
    for (uint8_t addr = 1; addr < 127; addr++) {
        Wire.beginTransmission(addr);
        if (Wire.endTransmission() == 0) {     // 0 means a part answered
            Serial.print(F("Found a device at 0x"));
            Serial.println(addr, HEX);
        }
    }
}

void loop() {}
@@@

If no address appears, check that SDA and SCL are not swapped, that the part has power and ground, and that the bus has pull-up resistors. Most breakout boards include them; a bare chip needs about 4.7 kΩ from each line to the supply.

!! Check every part's voltage before wiring it. Many modern sensors are 3.3 V parts. On a 5 V Uno, use a breakout board that says it is 5 V safe (it has a regulator and level shifting), or a 3.3 V microcontroller.

## 3. SPI in brief

SPI is faster than I2C and uses four wires: **SCK** (clock), **MOSI** (controller out), **MISO** (controller in) and **CS** (chip select), with one CS pin per device. On an Uno, SCK is pin 13, MISO pin 12 and MOSI pin 11; CS can be any pin and is usually 10. SD card modules and many displays use SPI. You will almost always use it through a library (`SD.h`, a display library) and only choose the CS pin yourself.

## 4. Interrupts

Polling in loop() checks an input once per pass. If loop() is busy, a brief event, such as a pulse from a flow sensor or a step of a rotary encoder, can come and go between two checks. An **interrupt** makes the hardware call a function the instant a pin changes.

@@@
const uint8_t SENSOR_PIN = 2;          // on an Uno, only pins 2 and 3 can interrupt
volatile unsigned long pulses = 0;

void count_pulse() {                   // the interrupt service routine, or ISR
    pulses++;
}

void setup() {
    pinMode(SENSOR_PIN, INPUT_PULLUP);
    attachInterrupt(digitalPinToInterrupt(SENSOR_PIN), count_pulse, FALLING);
    Serial.begin(115200);
}
@@@

The last argument says which change triggers it: `RISING`, `FALLING`, `CHANGE` or `LOW`.

The rules for an ISR:

- **Keep it tiny.** Set a flag or bump a counter, and return. Do the real work in loop().
- **No delay(), no Serial.** Other interrupts are paused while an ISR runs, so millis() stops advancing and serial output can hang.
- **Mark shared variables volatile.** It tells the compiler the value can change at any moment, so it must re-read it every time instead of keeping a cached copy.

## 5. Reading shared data safely

On an 8-bit chip, reading an `unsigned long` takes several instructions. If the interrupt fires halfway through, you get half the old value and half the new one. Copy a multi-byte shared variable with interrupts switched off for a moment:

@@@
unsigned long last_report = 0;

void loop() {
    if (millis() - last_report >= 1000) {
        last_report = millis();
        noInterrupts();                 // pause interrupts for a few microseconds
        unsigned long count = pulses;   // a clean copy
        pulses = 0;
        interrupts();
        Serial.println(count);          // pulses in the last second
    }
}
@@@

A single byte, a `uint8_t` or a `bool`, is read in one instruction and needs none of this.

## 6. One project, one state machine

Put lessons 6 to 8 together and a project of any size takes the same shape: named states, a `switch` in `loop()`, and millis() timers instead of delays.

@@@
enum class State { Idle, Logging, Error };
State state = State::Idle;
unsigned long last_sample = 0;

void loop() {
    bool pressed = button_pressed();           // debounced, as in lesson 7

    switch (state) {
        case State::Idle:
            if (pressed) { state = State::Logging; Serial.println(F("start")); }
            break;

        case State::Logging:
            if (millis() - last_sample >= 500) {
                last_sample = millis();
                if (!log_reading()) state = State::Error;
            }
            if (pressed) { state = State::Idle; Serial.println(F("stop")); }
            break;

        case State::Error:
            blink_error();                     // a fast, non-blocking blink
            if (pressed) state = State::Idle;
            break;
    }
}
@@@

`button_pressed()`, `log_reading()` and `blink_error()` are your own small functions. Each state handles its own inputs and decides the next state. Nothing ever waits, so the button stays responsive in every state, and when the project grows you add a state rather than a tangle of flags. (Digital Logic's state machines module has the theory.)

## 7. Staying inside 2 KB

Lesson 5 listed the Uno's memory. With a few libraries it fills up fast. Every library object and buffer takes SRAM: a 128×64 OLED display needs a 1 KB buffer, half the Uno's SRAM, and the common display library allocates it when you call begin(), so it does not even show in the compile-time memory report.

Habits for a project with several parts:

- `F()` around every constant string you print.
- Fixed char buffers and snprintf instead of String (lesson 4).
- The smallest integer type that fits.
- Check what `begin()` returns. Many libraries return false when they cannot find the part or allocate their buffer.

When the Uno is simply too small, a board with more memory runs the same code: an Arduino Mega (8 KB of SRAM, still 5 V), or an ESP32 or Raspberry Pi Pico (hundreds of kilobytes, with 3.3 V logic).

## 8. Common mistakes, with the actual error text

- The library is not installed: `fatal error: Adafruit_BME280.h: No such file or directory`. Install it with the Library Manager.
- The I2C part is not found: the scanner prints nothing. SDA and SCL swapped, no power, or no pull-ups.
- attachInterrupt on a pin that cannot interrupt: no error, and the ISR never runs. On an Uno, use pin 2 or 3.
- A counter changed in an ISR but not marked volatile: loop() keeps reading a stale copy, and the value seems frozen.
- A 3.3 V sensor on 5 V logic: it may work for a while and then fail. Check the voltage before you wire it.

## 9. Practice

1. Where do you start when using a new part's library, and why?
2. Which Uno pins are SDA and SCL, and what does an I2C scanner tell you?
3. An I2C scanner finds nothing. List three things to check.
4. Which Uno pins support attachInterrupt?
5. Why must a variable that an ISR changes be volatile?
6. Why copy an unsigned long counter with interrupts paused, but not a bool flag?
7. Name two things you must not do inside an ISR.
8. Your logger needs Idle, Logging and Error behaviour. Describe the shape of loop().

## 10. Answers

1. The library's example sketch, unchanged: it proves the wiring and the part before your own code is involved.
2. A4 is SDA and A5 is SCL. The scanner prints the 7-bit address of every part that answered.
3. Any three: SDA and SCL swapped; the part's power and ground; pull-up resistors on both lines; the part's voltage; a loose wire.
4. Pins 2 and 3.
5. So the compiler re-reads it every time instead of using a cached copy, since it can change at any moment.
6. A 4-byte value takes several instructions to read, and an interrupt can fire between them. A single byte is read in one instruction.
7. Any two: call delay(); use Serial; do slow work. Set a flag or bump a counter, and return.
8. An enum class of states and a switch on the current state; each case handles its inputs and picks the next state, with millis() timers and no delay().

## 11. Before moving on

[] I can install a library and run its example sketch unchanged
[] I can read a library's header to find its methods
[] I can wire an I2C part and find it with a scanner
[] I check every part's voltage before connecting it
[] I can attach an interrupt to pin 2 or 3 and keep the ISR tiny
[] I mark ISR variables volatile and copy multi-byte ones with interrupts paused
[] I structure projects as a state machine with millis() timers
[] I watch SRAM use and check what begin() returns

## 12. Programs to build

++ Run the I2C scanner with whatever I2C part you have, then get its library's example working unchanged.
++ Count pulses from a button or a hall-effect sensor on pin 2 with an interrupt, and print pulses per second, once a second.
++ Build the three-state logger from section 6: a button starts and stops logging a sensor every 500 ms over Serial, and the error state blinks the LED when a reading is out of range.
++ Make a servo follow a potentiometer: read A0, rescale 0–1023 to 0–180 with map(), and write the angle to the servo.
++ Combine everything: a sensor read through its library, a debounced button for modes, an LED for status, and Serial output that your Bridge logger can save.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: C++ 7 — Arduino pins, timing & serial

Outputs, inputs and pull-ups, the ADC, PWM, Serial, millis() timing and debouncing.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Function that runs once after reset | setup | setup() | Sketch structure |
| Function that runs again and again forever | loop | loop() | Sketch structure |
| Make pin 13 an output | pinMode(13, OUTPUT); |  | Sketch structure |
| Current to design for on one Uno pin | 20 mA | 20mA, 20 milliamps | Sketch structure |
| Absolute maximum current on one Uno pin | 40 mA | 40mA | Sketch structure |
| pinMode setting that turns on the internal pull-up | INPUT_PULLUP |  | Inputs |
| With INPUT_PULLUP and a button to GND, what does a press read? | LOW | low | Inputs |
| What is a floating input? | An input connected to nothing, which picks up noise and reads at random |  | Inputs |
| Range returned by analogRead on an Uno | 0 to 1023 | 0-1023 | Inputs |
| Bits in the Uno's ADC | 10 | 10 bits | Inputs |
| Approximate millivolts per ADC count at 5 V | 4.9 | 4.9 mV, 4.89 | Inputs |
| Range of the value analogWrite takes | 0 to 255 | 0-255 | PWM and Serial |
| Which Uno pins support analogWrite? | 3, 5, 6, 9, 10 and 11 | 3 5 6 9 10 11 | PWM and Serial |
| Approximate PWM frequency on most Uno pins | 490 Hz | 490, 490Hz | PWM and Serial |
| Start Serial at 115200 baud | Serial.begin(115200); | Serial.begin(115200) | PWM and Serial |
| Serial function that says how many bytes are waiting | Serial.available | Serial.available() | PWM and Serial |
| Uno pins to keep free because Serial uses them | 0 and 1 | 0 1, D0 and D1, pins 0 and 1 | PWM and Serial |
| Type for storing millis() values | unsigned long | uint32_t | Timing without delay |
| Overflow-safe test for "interval has passed" | now - last >= interval | millis() - last >= interval | Timing without delay |
| Days until millis() wraps back to 0 | 49.7 | about 49.7, 49.7 days, 50 | Timing without delay |
| What does delay() do to the rest of the sketch? | Stops all of it until the time is up |  | Timing without delay |
| A typical debounce interval | 20 to 50 ms | 30 ms, 20-50 ms, 30 | Debouncing |
| Why does one button press count several times? | The contacts bounce for a few milliseconds | contact bounce, bounce | Debouncing |
| Garbled text in the Serial Monitor usually means | The baud rates do not match | baud rate mismatch | Debouncing |


---


## Deck: C++ 8 — Libraries, buses & interrupts

Libraries and their examples, I2C and SPI, interrupts, and the shape of a whole project.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Where do you install libraries in the Arduino IDE? | Tools > Manage Libraries | Library Manager, Manage Libraries | Libraries |
| First sketch to run for a new part's library | Its example sketch, unchanged | the example sketch, the example | Libraries |
| What does a library's .h file show you? | Every class and method you can use, with its parameters |  | Libraries |
| The two I2C signal wires | SDA and SCL | SCL and SDA | Buses |
| Uno pins for SDA and SCL | A4 and A5 | A4 A5 | Buses |
| Arduino library for I2C | Wire | Wire.h | Buses |
| Wire.endTransmission() value that means a part answered | 0 | zero | Buses |
| Typical I2C pull-up resistor value | 4.7 kΩ | 4.7k, 4k7, 4.7 kohm | Buses |
| Uno pin for the SPI clock | 13 | D13, pin 13 | Buses |
| SPI line that selects which device is listening | CS | chip select, SS | Buses |
| Uno pins that can use attachInterrupt | 2 and 3 | 2 3, pins 2 and 3 | Interrupts |
| Function that turns a pin number into an interrupt number | digitalPinToInterrupt | digitalPinToInterrupt() | Interrupts |
| Keyword for a variable that an ISR changes | volatile |  | Interrupts |
| Trigger mode for a pin going from HIGH to LOW | FALLING |  | Interrupts |
| The two calls that pause and resume interrupts | noInterrupts() and interrupts() | noInterrupts and interrupts | Interrupts |
| Why copy a shared unsigned long with interrupts paused? | Reading its 4 bytes takes several instructions, and an interrupt between them gives a torn value |  | Interrupts |
| What two things should you never do inside an ISR, and why? | delay() and Serial: interrupts are paused inside an ISR, so neither works reliably |  | Interrupts |
| SRAM needed by a 128×64 OLED display's buffer | 1 KB | 1024 bytes, 1KB | Project structure |
| Arduino function that rescales a value from one range to another | map | map() | Libraries |
| What is the shape of loop() in a project with several modes? | A switch on an enum class state, with millis() timers and no delay() |  | Project structure |
| Board to move to when an Uno runs out of SRAM but you want 5 V logic | Arduino Mega | Mega, Mega 2560 | Project structure |
