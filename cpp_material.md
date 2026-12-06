# Study Material — C++ (lessons 1 and 2)

C++ is split across cpp_material.md, cpp_material_2.md, cpp_material_3.md and
cpp_material_4.md, two lessons each, read in that order. Each file pairs its
lessons one-to-one with the decks in its Part 2. Module maps and questions
are in structure_cpp.md and structure_cpp_2.md. See AUTHORING.md.

The lessons assume you know Python up to Unit 4 and teach C++ against it.
Scope: enough to write your own desktop tools and Arduino projects, nothing
beyond that.


# PART 1 — LESSONS


---


## C++ 1 — Compiling, Running & Reading Errors

*Lesson version 1*

!! FULL LESSON. Covers what a compiler does, building and running your first program, the parts of a C++ file, reading compiler and linker errors, warnings, and what happens when the same code goes onto an Arduino. Pairs with the "C++ 1" deck. Budget about 1.5 hours. Assumes Python up to Unit 4.

Python reads your file and runs it line by line. C++ never runs your file. A **compiler** reads all of it first, checks it, and translates it into machine code: a separate executable file. You run that.

That one difference explains most of what feels strange about C++ coming from Python:

- Errors arrive before the program runs, all at once, from the compiler.
- Every variable has a fixed type the compiler must know in advance.
- The finished program is fast and small enough to run on a chip with 2 KB of memory, which is why Arduino uses it.

By the end of this lesson you can compile and run a program on your computer, read what the compiler tells you, and know which parts of the same process happen when you press Upload in the Arduino IDE.

## 1. From source to executable

A C++ build has three stages. You rarely run them separately, but each one has its own kind of error, so it pays to know which one is complaining.

@@@
main.cpp  --preprocessor-->  expanded source    (#include pastes files in)
          --compiler------>  main.o             (machine code for this file)
          --linker-------->  hello or hello.exe (all .o files and libraries joined)
@@@

**Preprocessor.** Handles every line that starts with `#`. `#include <iostream>` literally pastes the contents of the iostream header into your file before compiling.

**Compiler.** Checks syntax and types, then produces an object file of machine code for that one source file.

**Linker.** Joins your object files with the libraries you used and resolves calls between them. If you call a function that is declared but never defined anywhere, the linker is the one that notices.

!! Compile errors mean your file is not valid C++. Linker errors mean every file was fine on its own, but something you called does not exist anywhere. Different problems, different fixes.

## 2. Your first program

@@@
#include <iostream>

int main() {
    std::cout << "Hello, bench\n";
    return 0;
}
@@@

Line by line:

- `#include <iostream>` brings in the standard input and output library, the C++ equivalent of having `print` available.
- `int main()` is where every C++ program starts. There is exactly one. It returns an `int`, and 0 means success.
- `std::cout << ...` sends text to the screen. `std::` means "from the standard library".
- `"\n"` ends the line. Unlike Python's `print`, nothing adds a newline for you.
- Every statement ends with `;`. Braces mark blocks; the indentation is only for people.

Compile and run it:

@@@
g++ -Wall -Wextra -std=c++17 main.cpp -o hello
./hello            (on Windows: hello.exe)
@@@

`-o hello` names the output. `-std=c++17` picks the language version. `-Wall -Wextra` turns on warnings; leave them on for every build.

!! No compiler installed yet? On Windows, MSYS2 gives you g++. Or start in the browser with Compiler Explorer (godbolt.org), which compiles and runs short programs with no install.

## 3. Output and input

@@@
#include <iostream>
#include <string>

int main() {
    std::string name;
    int pin = 0;

    std::cout << "Sensor name: ";
    std::cin >> name;              // reads one word
    std::cout << "Pin number: ";
    std::cin >> pin;

    std::cout << name << " is on pin " << pin << "\n";
    return 0;
}
@@@

`<<` chains values into the output in order, whatever their type. `>>` reads from the keyboard into a variable and converts the text to that variable's type.

In Python you would write `print(f"{name} is on pin {pin}")`. Chaining with `<<` is the everyday C++ way. C++20 adds `std::format`, which works like an f-string, but you do not need it here.

!! `std::cin >> name` stops at the first space. To read a whole line, use `std::getline(std::cin, name);`.

## 4. The shape of a C++ file

@@@
#include <iostream>          // 1. includes: libraries this file uses

const int LED_COUNT = 8;     // 2. constants and globals (keep them few)

int square(int x) {          // 3. functions, defined before they are used
    return x * x;
}

int main() {                 // 4. main, where execution starts
    std::cout << square(LED_COUNT) << "\n";
    return 0;
}
@@@

The compiler reads top to bottom, and a function must be **declared** before the line that calls it. Python looks names up when the line runs; C++ must already have seen them. Lesson 3 shows how a one-line declaration at the top lets you put the definitions anywhere.

About `using namespace std;`: tutorials use it so they can write `cout` instead of `std::cout`. It is harmless in a tiny single-file program and a source of name clashes in bigger ones. These lessons write `std::` every time.

## 5. Reading compiler errors

The compiler reports the first problem it cannot get past, and often a cascade after it. **Fix the first error, recompile, repeat.** The later ones are frequently caused by the first.

### A missing semicolon

@@@
main.cpp: In function 'int main()':
main.cpp:5:33: error: expected ';' before 'return'
@@@

`main.cpp:5:33` is file, line, column. The compiler noticed at the start of the next statement, so the fault is usually at the end of the line before.

### A misspelled name

@@@
main.cpp:4:10: error: 'cuot' is not a member of 'std'; did you mean 'cout'?
@@@

Read the whole message. Modern g++ often tells you the fix.

### The wrong type

@@@
int pin = "13";
main.cpp:4:15: error: invalid conversion from 'const char*' to 'int'
@@@

`"13"` is text, not a number. Python would fail only when that line ran; C++ never builds the program at all.

!! The line in the error is where the compiler got confused, not always where you made the mistake. Look at that line and the one before it.

## 6. Linker errors

@@@
int read_sensor();          // declared...

int main() {
    return read_sensor();   // ...and called, but never defined
}
@@@

@@@
/usr/bin/ld: /tmp/ccX1.o: in function `main':
main.cpp:(.text+0x5): undefined reference to `read_sensor()'
collect2: error: ld returned 1 exit status
@@@

The compiler was satisfied: it saw a declaration, so it trusted that `read_sensor` exists somewhere. The linker searched every object file and library and found no body. The fixes are to write the function, add the `.cpp` file that defines it to the build, or link the library that provides it.

## 7. Warnings are bugs you have not met yet

A warning means the code is legal but probably not what you meant. With `-Wall -Wextra`, the compiler catches mistakes that Python would only show you while running, if ever.

@@@
int reading = 0;
if (reading = 5) {     // warning: suggest parentheses around assignment used as truth value
@@@

That is `=` (assign) where you meant `==` (compare). It compiles, stores 5, and the condition is always true.

@@@
int total;
total = total + 1;     // warning: 'total' is used uninitialized
@@@

A C++ variable you do not initialise holds whatever was already in that memory. Python would raise NameError; C++ hands you garbage silently. Initialise everything: `int total = 0;`.

!! Treat every warning as an error. While you are learning, add `-Werror` and the build refuses to finish until it is clean.

## 8. The same toolchain on an Arduino

When you press **Upload** in the Arduino IDE, it runs the same three stages with a cross-compiler, `avr-g++`, which produces machine code for the Uno's ATmega328P instead of your laptop's processor. Then a program called `avrdude` copies the result into the chip's flash memory over USB.

What changes for you:

- You do not write `main()`. The Arduino core supplies one that calls your `setup()` once and your `loop()` forever (lesson 7).
- There is no `std::cout`. Output goes through `Serial.print()`, and you read it in the Serial Monitor or from Python with pySerial (Bridge 1).
- Most of the standard library, including `std::string`, `std::vector` and `<iostream>`, is missing on AVR boards like the Uno. Every language rule in lessons 2 to 6 still applies.
- Errors look identical, because it is the same compiler underneath. Turn on **File > Preferences > Compiler warnings: All** so you see warnings too.

## 9. Common mistakes, with the actual error text

- Using `std::string` without `#include <string>`: `error: 'string' is not a member of 'std'`. Sometimes another header includes it for you; never rely on that.
- Writing `cout` with no `std::`: `error: 'cout' was not declared in this scope; did you mean 'std::cout'?`
- Running the old executable after editing: your fix is in the source, not in the program you just ran. Recompile every time.
- Single quotes around text: `'hello'` gives `warning: multi-character character constant`. Text takes double quotes; single quotes hold one character.
- A program that builds but prints nonsense: look for an uninitialised variable first.

## 10. Practice

1. Which stage reports `undefined reference to 'blink()'`, and what are the two likely causes?
2. The compiler reports an error on line 12. Which two lines do you check first?
3. What does `-Wall -Wextra` add, and why keep it on?
4. Write the command that compiles `logger.cpp` into an executable named `logger`, using C++17 with warnings on.
5. Why does `std::cin >> name;` lose everything after a space, and what reads a whole line?
6. Name two things that are different when the same C++ runs on an Arduino Uno.
7. What value does `int count;` hold before you assign it?

## 11. Answers

1. The linker. Either the function was declared but never defined, or the file that defines it was not part of the build.
2. Line 12 and line 11: the error is reported where the compiler got confused, which is often just after the real mistake.
3. Warnings for legal but suspicious code, such as `=` inside a condition or an uninitialised variable. They catch bugs before the program ever runs.
4. `g++ -Wall -Wextra -std=c++17 logger.cpp -o logger`
5. `>>` reads one whitespace-separated word. `std::getline(std::cin, name);` reads to the end of the line.
6. Any two: you write `setup()` and `loop()` instead of `main()`; output uses `Serial` instead of `std::cout`; most of the standard library is missing; the compiler is `avr-g++` and the result is uploaded into flash.
7. Whatever was already in that memory, an indeterminate value. Reading it is a bug. Always initialise.

## 12. Before moving on

[] I can explain what the preprocessor, the compiler and the linker each do
[] I can compile and run a program with warnings turned on
[] I can read a g++ error: file, line, column, message
[] I fix the first error first, then recompile
[] I can tell a compile error from a linker error
[] I initialise every variable I declare
[] I know what the Arduino IDE does when I press Upload

## 13. Programs to build

++ Print a three-line banner for a project: its name, your name and today's date, each on its own line.
++ Ask for a resistor value in ohms and a current in milliamps, and print the voltage across it from V = I × R. Watch the units.
++ Break your banner program four ways (a missing semicolon, a misspelled name, a missing include, a call to an undefined function) and write down the first line of each error. Keep the list; you will see these again.
++ Ask for a temperature in Celsius and print it in Fahrenheit, then check your program against three values you know: 0, 100 and −40.


---


## C++ 2 — Types, Variables & Operators

*Lesson version 1*

!! FULL LESSON. Covers static types and why they exist, the integer types and their real sizes (including on an Arduino), fixed-width types, floating point, char and bool, const and constexpr, auto, the operators that differ from Python, overflow, and converting on purpose. Pairs with the "C++ 2" deck. Budget about 2 hours.

In Python, a name points at a value, and the value knows its own type. In C++, a variable *is* a fixed-size box in memory, and its type, decided when you write the code, says how big the box is and how to read the bits in it. The compiler checks every use against that type before the program exists.

That buys speed and catches mistakes early. It costs you a few new traps, almost all of them about size: what happens when a number does not fit its box. On an Arduino, those traps are where real bugs come from.

## 1. Declaring variables

@@@
int count = 0;          // type, name, initial value
double voltage = 3.3;
bool led_on = false;
char grade = 'A';       // single quotes: one character
@@@

The type comes first and never changes. `count = 2.7;` does not turn count into a decimal: it stores 2 and silently drops the 0.7. Add `-Wconversion` to your warning flags to be told when that happens.

Brace initialisation refuses to lose information at all:

@@@
int a = 2.7;     // compiles, a is 2
int b{2.7};      // error: narrowing conversion of '2.7e+0' from 'double' to 'int'
@@@

## 2. Integer types and their sizes

@@@
type        typical laptop     Arduino Uno
char        1 byte             1 byte
short       2 bytes            2 bytes
int         4 bytes            2 bytes   <- the trap
long        8 bytes            4 bytes   (long is 4 bytes on Windows too)
long long   8 bytes            8 bytes
@@@

The standard only promises minimum sizes, so `int` is whatever is natural for the processor. On an Uno an `int` holds −32,768 to 32,767. Multiply two sensor readings, or count milliseconds, in an `int` and it overflows within seconds.

`unsigned` versions hold no negatives and twice the positive range: an `unsigned int` on an Uno holds 0 to 65,535.

## 3. Fixed-width types

When the size matters (registers, data sent over serial, file formats, anything on a microcontroller), say exactly what you want:

@@@
#include <cstdint>          // on Arduino this is already included

uint8_t  brightness = 255;     // 0 to 255, exactly 8 bits
int16_t  temperature = -40;    // exactly 16 bits, signed
uint32_t elapsed_ms = 0;       // 0 to about 4.29 billion
@@@

`uint8_t` reads as "unsigned integer, 8 bits". These names mean the same size on every machine, which is why Arduino libraries use them everywhere.

!! On an Arduino, store `millis()` values in `unsigned long` or `uint32_t`, never `int`. An `int` holds only 32 seconds' worth of milliseconds.

## 4. Floating point

@@@
double v = 3.3;
float  f = 3.3f;     // the f suffix makes the literal a float
@@@

`double` is what Python's float is: 64 bits, about 15 significant digits. `float` is 32 bits, about 7 digits. On an Arduino Uno, `double` is the same as `float`, 32 bits, and both are slow, because the chip has no floating-point hardware.

Floats are approximations. `0.1 + 0.2 == 0.3` is false in C++, exactly as in Python. Compare with a tolerance:

@@@
#include <cmath>
if (std::fabs(a - b) < 1e-6) { /* close enough */ }
@@@

On a microcontroller, keep readings as integers (raw ADC counts, millivolts, tenths of a degree) for as long as you can, and convert to float only for display.

## 5. char, bool and characters as numbers

`char` is a one-byte integer that usually holds a character code. `'A'` is the number 65. That is why `'A' + 1` is 66, and why `'7' - '0'` is 7: the digit characters are consecutive codes, which gives you a quick way to turn a digit character into its value.

`bool` holds `true` or `false`. Numbers convert to bool the way Python truthiness works: 0 is false, anything else is true.

@@@
'A'      a char: the number 65
"A"      text: two chars, 'A' and a hidden terminating '\0'
@@@

Single quotes hold one character, double quotes hold text. Lesson 4 covers text properly.

## 6. const, constexpr and auto

@@@
const int LED_PIN = 13;            // cannot change after this line
constexpr double VREF = 5.0;       // must be known when compiling
auto reading = 512;                // the compiler deduces int
@@@

`const` is enforced, unlike Python's UPPER_CASE convention: assigning to `LED_PIN` later is a compile error. Use it for every value that should not change: pin numbers, thresholds, conversion factors.

`constexpr` goes further. The value must be computable while compiling, so it costs nothing at run time. Prefer it for true constants.

`auto` lets the compiler pick the type from the initialiser. The variable still has one fixed type; you just did not write it. Use `auto` when the type is long or obvious, not to dodge thinking about sizes: `auto x = 5;` is an `int`, which on an Uno is 16 bits.

!! Arduino code is full of `#define LED_PIN 13`. It works, but it is a blind text substitution with no type and no scope. `const` or `constexpr` does the same job safely.

## 7. Operators, and the ones that differ from Python

Most operators match Python: `+ - * / %`, the comparisons, and `+=` and friends. The logical operators are spelled `&&`, `||` and `!` instead of `and`, `or` and `not`.

**Integer division truncates.** There is no `//`, because `/` on two integers already throws away the fraction.

@@@
7 / 2        // 3, not 3.5
7.0 / 2      // 3.5: one double makes it floating point
-7 / 2       // -3: C++ truncates toward zero (Python's -7 // 2 is -4)
7 % 2        // 1
-7 % 2       // -1 in C++, 1 in Python
@@@

**There is no power operator.** `2 ** 3` does not compile, and `2 ^ 3` compiles but means bitwise XOR, which is 1. Use `std::pow(2, 3)` from `<cmath>`, which returns a double, or just multiply.

`count++` adds one; as a statement on its own, `++count` does the same.

The bitwise operators `& | ^ ~ << >>` work on the individual bits of an integer, which is exactly how you set and test the bits of a microcontroller register (Digital Logic covers the binary). `1 << 3` is a 1 shifted into bit 3, the value 8; OR-ing it into a variable sets that bit, and AND-ing tests it.

## 8. Overflow and conversions

When an unsigned value goes past its maximum, it wraps around to 0. That is defined behaviour, and lesson 7 relies on it for millis() timing. When a **signed** value overflows, the behaviour is undefined: the compiler may assume it never happens, and the result can be anything.

@@@
uint8_t level = 255;
level++;                 // now 0: wraps, and that is defined

int big = INT_MAX;       // the largest int  (#include <climits>)
big++;                   // undefined behaviour: never rely on it
@@@

Mixing types converts silently, often too late:

@@@
int adc = 512;
double volts = adc * 5 / 1023;       // 2: all integer maths, converted at the end
double volts2 = adc * 5.0 / 1023;    // 2.502...: one double makes it all double
@@@

On an Uno, `adc * 100` overflows: 1023 × 100 is 102,300, which does not fit in 16 bits. Write `adc * 100L` so the maths happens in a 32-bit `long`.

To convert on purpose, write `static_cast<double>(adc)`. The C-style `(double)adc` does the same and you will see it all over Arduino code.

## 9. Common mistakes, with the actual error text

- `int x = 5.7;` compiles and stores 5. With `-Wconversion`: `conversion from 'double' to 'int' changes value from '5.7000000000000002e+0' to '5'`.
- `2 ^ 3` for a power: no error at all, and the answer is 1.
- Assigning to a constant: `error: assignment of read-only variable 'LED_PIN'`.
- An `int` holding millis() on an Uno: no error; the value turns negative after 32.767 seconds.
- `5 / 9 * (f - 32)` for a temperature conversion: always 0, because 5 / 9 is integer division. Write `5.0 / 9.0`.

## 10. Practice

1. What range does an `int` cover on an Arduino Uno?
2. Choose a type for: a PWM duty value 0 to 255; a temperature in tenths of a degree, −400 to 1250; a millis() timestamp.
3. What do `17 / 5`, `17 % 5`, `-17 / 5` and `17 / 5.0` evaluate to?
4. Why does `double v = reading * 5 / 1023;` give a whole number?
5. What is the difference between `const` and `constexpr`?
6. What is `'9' - '0'`, and why?
7. On an Uno, `int a = 300; int b = 200; long c = a * b;` gives the wrong answer. Why, and what is the fix?
8. Why is `2 ^ 3` the wrong way to cube a number, and what is the right way?

## 11. Answers

1. −32,768 to 32,767: it is 16 bits.
2. `uint8_t`; `int16_t`; `unsigned long` (or `uint32_t`).
3. 3, 2, −3, and 3.4.
4. Every operand is an integer, so it is integer division; the result becomes a double only at the end. Write `5.0`.
5. `const` cannot change after initialisation; `constexpr` must also be known at compile time, so it costs nothing at run time.
6. 9: characters are numbers, and the codes for '0' to '9' are consecutive.
7. `a * b` is calculated in 16-bit int and overflows (60,000 is more than 32,767) before it is stored in the long. Write `long c = static_cast<long>(a) * b;`.
8. `^` is bitwise XOR, so 2 ^ 3 is 1. Use `x * x * x`, or `std::pow(x, 3)`.

## 12. Before moving on

[] I know int is 16 bits on an Uno and 32 bits on my laptop
[] I reach for uint8_t, int16_t and uint32_t whenever the size matters
[] I know integer division truncates, and how to force floating point
[] I use const or constexpr for every value that should not change
[] I know signed overflow is undefined and unsigned overflow wraps
[] I convert on purpose with static_cast
[] I can shift a 1 into a chosen bit with <<

## 13. Programs to build

++ Print the size in bytes of char, short, int, long, long long, float and double with sizeof, then write down what an Uno would print instead.
++ Convert a raw 10-bit ADC reading (0 to 1023) to millivolts using only integer maths, and check 0, 512 and 1023 against a calculator.
++ Count up from 250 in a uint8_t for ten steps, printing each value, so you can watch it wrap.
++ Ask for the first three bands of a resistor as numbers (two digits and a power of ten) and print its value in ohms, using integer maths for the multiplier.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: C++ 1 — Compiling & errors

The build stages, a first program, and reading what the compiler tells you.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Stage that handles every line starting with # | The preprocessor | preprocessor | From source to executable |
| Stage that joins object files and libraries into one executable | The linker | linker | From source to executable |
| What does #include actually do? | Pastes the named file's contents into yours before compiling |  | From source to executable |
| Function where every C++ program starts | main | main(), int main() | First program |
| Value main returns to mean success | 0 | zero | First program |
| Write the statement that prints Hello and a newline with cout | std::cout << "Hello\n"; | std::cout << "Hello" << std::endl; | First program |
| Header that provides std::cout | iostream | <iostream>, #include <iostream> | First program |
| Read a whole line of input into the string s | std::getline(std::cin, s); |  | First program |
| Why write std:: before cout? | cout lives in the standard library's std namespace |  | First program |
| Which stage reports "undefined reference to"? | The linker | linker | Reading errors |
| Flags that turn on most warnings in g++ | -Wall -Wextra | -Wall | Reading errors |
| Flag that turns every warning into an error | -Werror |  | Reading errors |
| What does an uninitialised int contain? | Whatever was already in that memory | garbage, an indeterminate value | Reading errors |
| The bug in: if (reading = 5) | Assignment instead of comparison | = instead of == | Reading errors |
| In "main.cpp:5:33", what is the 33? | The column | column | Reading errors |
| Several errors appear. Which do you fix first? | The first one | first, the first | Reading errors |
| Compiler the Arduino IDE uses for an Uno | avr-g++ | avr-gcc | On an Arduino |
| Program that copies a compiled sketch into the Uno's flash | avrdude |  | On an Arduino |
| What replaces std::cout on an Arduino? | Serial.print | Serial.print(), Serial.println, Serial | On an Arduino |
| The two functions every sketch defines | setup and loop | setup() and loop(), loop and setup | On an Arduino |


---


## Deck: C++ 2 — Types & operators

Integer sizes on a laptop and an Uno, fixed-width types, floats, constants and the operators that differ from Python.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Size of int on an Arduino Uno, in bits | 16 | 16 bits | Variables and integer sizes |
| Size of int on a typical laptop, in bits | 32 | 32 bits | Variables and integer sizes |
| Range of an int on an Arduino Uno | -32768 to 32767 | −32768 to 32767, -32768 to +32767 | Variables and integer sizes |
| What does int b{2.7}; do? | Fails to compile: brace initialisation refuses narrowing |  | Variables and integer sizes |
| Range of uint8_t | 0 to 255 | 0-255 | Fixed-width types |
| Header that provides uint8_t and int32_t | cstdint | <cstdint>, stdint.h | Fixed-width types |
| Type to store a millis() value on an Arduino | unsigned long | uint32_t | Fixed-width types |
| How many bits is a double on an Uno? | 32 | 32 bits | Floating point |
| Literal suffix that makes 3.3 a float | f | 3.3f | Floating point |
| Why compare floats with a tolerance instead of ==? | They are approximations, so values like 0.1 + 0.2 never equal 0.3 exactly |  | Floating point |
| The number value of 'A' | 65 |  | char and bool |
| What does '7' - '0' give? | 7 |  | char and bool |
| Keyword for a constant that must be known at compile time | constexpr |  | const, constexpr and auto |
| Keyword that lets the compiler deduce a variable's type | auto |  | const, constexpr and auto |
| What does 7 / 2 evaluate to in C++? | 3 |  | Operators |
| What does -7 / 2 evaluate to in C++? | -3 | −3 | Operators |
| What does -7 % 2 evaluate to in C++? | -1 | −1 | Operators |
| What does 2 ^ 3 evaluate to in C++? | 1 |  | Operators |
| Function for raising to a power, from cmath | std::pow | pow | Operators |
| What does a uint8_t holding 255 become after ++? | 0 | zero, it wraps to 0 | Overflow and conversions |
| Is signed integer overflow defined in C++? | No, it is undefined behaviour | no, undefined, undefined behaviour | Overflow and conversions |
| Convert adc to double on purpose, the C++ way | static_cast<double>(adc) | (double)adc, double(adc) | Overflow and conversions |
