# Study Material — C++ (lessons 3 and 4)

Part of the C++ topic; see cpp_material.md for how the files fit together.


# PART 1 — LESSONS


---


## C++ 3 — Control Flow & Functions

*Lesson version 1*

!! FULL LESSON. Covers if and else, switch, the three loops, break and continue, functions with typed parameters and return values, declarations versus definitions, passing by value, by reference and by const reference, default arguments, overloading, and scope including static locals. Pairs with the "C++ 3" deck. Budget about 2 hours.

Control flow in C++ looks like Python with parentheses and braces. Functions look similar too, with one big addition: every parameter and every return value has a type, and for each parameter you choose whether the function gets a copy of the argument or the original. That choice, by value or by reference, matters a lot on a microcontroller.

## 1. if, else if, else

@@@
if (temperature > 30) {
    fan_on = true;
} else if (temperature < 25) {
    fan_on = false;
} else {
    // between 25 and 30: leave the fan as it is
}
@@@

- The condition goes in parentheses and the body in braces.
- `else if` is two words; there is no `elif`.
- Without braces, only the next single statement belongs to the `if`. Indentation means nothing to the compiler:

@@@
if (button_pressed)
    count++;
    led_on = true;     // runs every time: only count++ is inside the if
@@@

Always use braces. The conditional expression covers the one-line case: `int bigger = (a > b) ? a : b;` is Python's `a if a > b else b`.

## 2. switch

`switch` picks a branch by comparing an integer, a char or an enum against constant cases. It is the natural way to write a state machine (lesson 8, and Digital Logic's state machines module).

@@@
switch (mode) {
    case 0:
        blink_slow();
        break;
    case 1:
        blink_fast();
        break;
    default:
        all_off();
        break;
}
@@@

!! Every case needs `break`. Without it, execution falls through into the next case's statements. Occasionally that is intended; usually it is a bug, and `-Wextra` warns `this statement may fall through`.

You cannot switch on a string or a double, only on integer-like values.

## 3. The three loops

@@@
for (int i = 0; i < 10; i++) {     // start; keep going while; step
    std::cout << i << "\n";
}

while (reading < threshold) {      // check first, so it may never run
    reading = read_sensor();
}

do {                               // run once, then check
    reading = read_sensor();
} while (reading < 0);
@@@

The `for` header has three parts: initialise, condition, step. `for (int i = 0; i < 10; i++)` is Python's `for i in range(10)`, and `for (int i = 2; i < 20; i += 3)` is `range(2, 20, 3)`.

A range-based `for` walks a container, like Python's `for x in items` (more in lesson 4):

@@@
int pins[] = {2, 3, 4, 5};
for (int p : pins) {
    std::cout << p << "\n";
}
@@@

`break` leaves the loop and `continue` skips to the next pass, exactly as in Python.

!! An unsigned counter never goes below zero. `for (unsigned int i = 10; i >= 0; i--)` never ends, because after 0 the counter wraps to its maximum. Count down with a signed `int`.

## 4. Writing functions

@@@
double to_volts(int adc_counts) {
    return adc_counts * 5.0 / 1023.0;
}

void blink(int pin, int times) {      // void: returns nothing
    for (int i = 0; i < times; i++) {
        toggle(pin);
    }
}
@@@

The return type comes first, then the name, then the typed parameters. `void` means no value comes back. A function that should return a value but reaches its end without `return` compiles with `warning: control reaches end of non-void function`, and the caller gets garbage.

A function returns one value. To give back two, return a struct (lesson 6) or write into reference parameters (section 6).

## 5. Declarations, definitions and order

The compiler must have seen a function before you call it. A **declaration**, also called a prototype, is the header line with a semicolon instead of a body:

@@@
double to_volts(int adc_counts);      // declaration: "this exists"

int main() {
    std::cout << to_volts(512) << "\n";
}

double to_volts(int adc_counts) {      // definition: the body
    return adc_counts * 5.0 / 1023.0;
}
@@@

Declarations are what header files contain (lesson 6): they let any file call a function that is defined in another.

!! The Arduino IDE writes declarations for the functions in your .ino file automatically, which is why sketches work in any order. Ordinary C++ does not, so a .cpp file needs its declarations at the top.

## 6. By value, by reference, by const reference

By default a function gets a **copy** of each argument. Changing the parameter changes only the copy.

@@@
void reset_copy(int count) { count = 0; }   // changes its own copy
void reset(int& count)     { count = 0; }   // & : changes the caller's variable

int presses = 7;
reset_copy(presses);    // presses is still 7
reset(presses);         // presses is now 0
@@@

A reference, written `int&`, is another name for the caller's variable. It is how a C++ function hands back several results:

@@@
void read_both(int& x, int& y) {
    x = analog_x();
    y = analog_y();
}
@@@

A **const reference** passes something large without copying it and without letting the function change it:

@@@
void print_report(const std::string& text) {
    std::cout << text << "\n";     // can read text, cannot modify it
}
@@@

Rule of thumb: pass small types (int, double, bool, char) by value; pass strings, vectors and objects by `const&`; use a plain `&` only when the function is meant to change the caller's variable.

!! Python always passes a reference to the object, and whether the caller sees a change depends on whether the object is mutable. C++ makes you choose, per parameter, and the choice is visible in the function's header.

## 7. Default arguments and overloading

@@@
void blink(int pin, int times = 3, int ms = 200);   // defaults go in the declaration

blink(13);          // 3 times, 200 ms
blink(13, 5);       // 5 times, 200 ms
@@@

Defaults fill in from the right; you cannot skip a middle argument.

**Overloading** means several functions with the same name and different parameter types. The compiler picks one by the types of the arguments.

@@@
void log_value(int v);
void log_value(double v);
void log_value(const std::string& label, double v);
@@@

That is how Arduino's `Serial.print` accepts ints, floats and text under one name.

## 8. Scope and static locals

A variable exists from its declaration to the closing brace of the block it is in. That is tighter than Python, where a variable created inside a loop survives after it.

@@@
for (int i = 0; i < 3; i++) {
    int doubled = i * 2;
}
// neither i nor doubled exists here
@@@

A `static` local variable is created once and keeps its value between calls, which is useful on a microcontroller for remembering state without a global:

@@@
int count_presses() {
    static int presses = 0;    // initialised once, survives between calls
    presses++;
    return presses;
}
@@@

Globals, declared outside every function, are visible to the whole file. Arduino sketches use them to share state between `setup()` and `loop()`. Keep them few and give them clear names.

## 9. Common mistakes, with the actual error text

- Calling a function before declaring it, outside the Arduino IDE: `error: 'to_volts' was not declared in this scope`.
- A missing return: `warning: control reaches end of non-void function`.
- A missing break: no error; `-Wextra` warns `this statement may fall through`.
- A semicolon after the condition: `if (x > 5);` controls an empty statement, so the block below always runs. `-Wextra` warns `suggest braces around empty body in an 'if' statement`.
- Expecting a change to a by-value parameter to reach the caller: no error, and the caller's variable never changes.

## 10. Practice

1. Rewrite `for i in range(2, 20, 3):` as a C++ for loop.
2. What does this print? `int x = 1; if (x > 3) std::cout << "a"; std::cout << "b";`
3. Why does `for (unsigned int i = 5; i >= 0; i--)` never stop?
4. Write a declaration for a function `clamp` that takes an int value, an int low and an int high, and returns an int.
5. A function must give back both a minimum and a maximum. Name two ways to do it.
6. When should a parameter be `const std::string&` rather than `std::string`?
7. What does a static local variable do that an ordinary local does not?
8. What happens in a switch case that has no break?

## 11. Answers

1. `for (int i = 2; i < 20; i += 3)`
2. b. Without braces only the first statement belongs to the if, so the second print always runs.
3. An unsigned value is never below 0. After 0, `i--` wraps to the largest value, and the condition stays true forever.
4. `int clamp(int value, int low, int high);`
5. Return a struct holding both, or take two `int&` parameters and write into them.
6. When the function only reads the string: the const reference avoids copying it and stops the function changing it.
7. It is initialised once and keeps its value between calls.
8. Execution falls through into the next case's statements.

## 12. Before moving on

[] I always put braces around if and loop bodies
[] I can write all three loops and a range-based for
[] I end every switch case with break
[] I can write a function with typed parameters and a return type
[] I know why a declaration must come before a call
[] I can choose between by value, by reference and by const reference
[] I know where each variable stops existing

## 13. Programs to build

++ Print a table of LED resistor values for supplies of 3.3, 5 and 9 V and LED forward voltages of 1.8, 2.0 and 3.0 V at 20 mA, using nested loops and a function that returns the resistance.
++ Write `int clamp(int value, int low, int high)` and use it to keep a simulated PWM duty inside 0 to 255 while you add and subtract steps.
++ Write a menu program: read a number from 1 to 4 and use a switch to convert between Celsius, Fahrenheit, millivolts and ADC counts, with a default case for bad input.
++ Write a function that takes two ints by reference and swaps them, and prove it works by printing before and after.


---


## C++ 4 — Arrays, Strings & Vectors

*Lesson version 1*

!! FULL LESSON. Covers fixed-size arrays and their traps, sizeof and passing arrays to functions, std::array, std::vector, std::string, C strings (char arrays) as Arduino code uses them, and building text safely with snprintf. Pairs with the "C++ 4" deck. Budget about 2 hours.

Python has one list type that grows, shrinks, holds anything and checks every index. C++ splits that job between several types:

@@@
int readings[10];               C array: fixed size, no bounds checking
std::array<int, 10> readings;   the same, but it knows its size
std::vector<int> readings;      grows like a Python list (laptop)
std::string name;               text that grows (laptop)
char name[16];                  text in a fixed buffer (Arduino)
@@@

On your laptop you will mostly use `vector` and `string`. On an Arduino Uno you will mostly use fixed arrays and char buffers, because there is no standard library and only 2 KB of RAM.

## 1. Fixed-size arrays

@@@
int readings[5] = {512, 498, 505, 0, 0};   // five ints, side by side in memory
readings[0] = 510;                          // the first element
int last = readings[4];                     // the last element: size minus 1
@@@

The size is fixed when you compile; standard C++ does not allow `int readings[n];` with a variable n.

!! C++ does not check indexes. `readings[5]` on a five-element array reads or writes whatever memory comes next. There is no IndexError: you get wrong values, corrupted variables or a reset, sometimes much later. This is the most common source of mysterious Arduino bugs.

Loop with a named size, never a magic number:

@@@
const int N = 5;
int readings[N] = {};          // {} sets every element to 0
for (int i = 0; i < N; i++) {
    readings[i] = analog_read();
}
@@@

## 2. sizeof and passing arrays to functions

`sizeof` gives a size in bytes. For an array in the same scope, the element count is:

@@@
int pins[] = {2, 3, 4, 5, 6};
int count = sizeof(pins) / sizeof(pins[0]);    // 5
@@@

When you pass an array to a function, it **decays** into a pointer to its first element and its size is lost: `sizeof` inside the function gives the size of a pointer. So always pass the length alongside it:

@@@
double average(const int values[], int n) {
    long sum = 0;                       // long: a sum of ints can overflow an Uno's int
    for (int i = 0; i < n; i++) sum += values[i];
    return static_cast<double>(sum) / n;
}

double a = average(readings, N);
@@@

An array is never copied when passed, so the function can change the caller's array. Mark the parameter `const` when it should not.

## 3. std::array

`std::array`, from `<array>`, is a fixed-size array that knows its size and can be copied and passed like any other value:

@@@
#include <array>
std::array<int, 5> readings = {512, 498, 505, 0, 0};
readings.size();        // 5
readings.at(7);         // throws std::out_of_range instead of corrupting memory
@@@

Prefer it to a C array in laptop code. It is not available on an Uno.

## 4. std::vector

`std::vector`, from `<vector>`, is the closest thing to a Python list: it grows as you add to it.

@@@
#include <vector>
std::vector<double> volts;           // empty
volts.push_back(3.29);               // append
volts.push_back(3.31);
volts.size();                        // 2
volts[0];                            // 3.29, unchecked
volts.at(5);                         // throws std::out_of_range
for (double v : volts) { /* ... */ } // range-based for
volts.clear();                       // empty again
@@@

From Python to C++:

@@@
items.append(x)     items.push_back(x)
len(items)          items.size()
items[-1]           items.back()
items.pop()         items.pop_back()                          (returns nothing)
sorted(items)       std::sort(items.begin(), items.end())     (sorts in place, <algorithm>)
@@@

!! `size()` returns an unsigned type, so `for (int i = 0; i < v.size(); i++)` warns about comparing signed and unsigned. Use a range-based for, or declare `std::size_t i`.

Pass a vector to a function as `const std::vector<double>&`. Passing it by value copies every element.

## 5. std::string

@@@
#include <string>
std::string name = "Thermistor";
name += " 10k";                        // append
name.size();                           // 14
name.substr(0, 4);                     // "Ther": start, then LENGTH
name.find("10k");                      // 11, or std::string::npos if it is absent
std::to_string(512);                   // "512"
std::stod("3.3");                      // 3.3: text to double
std::stoi("512");                      // 512: text to int
@@@

Strings are mutable in C++: `name[0] = 't';` works. Compare them with `==`.

!! `substr` takes a start and a length, not a stop index like a Python slice. `name.substr(4, 3)` is three characters starting at index 4.

## 6. Text on an Arduino: char arrays

The Uno has no `std::string`. Arduino offers its own `String` class, but it allocates memory on the fly, and on a chip with 2 KB of RAM, repeated allocation fragments memory until the sketch fails at random, often hours later. For anything that runs for a long time, use a fixed `char` array.

A C string is an array of `char` ending in a zero byte, `'\0'`, which marks where the text stops:

@@@
char label[8] = "TEMP";      // T E M P \0, and three spare bytes
strlen(label);               // 4: counts up to the '\0'
@@@

!! The buffer needs room for the terminating '\0'. "TEMP" needs 5 bytes, not 4. Writing past the end of a char array is the same silent corruption as any other array overrun.

Copying and comparing use functions, not `=` and `==` (on a laptop, `#include <cstring>`; on Arduino they are always available):

@@@
strncpy(label, "HUMID", sizeof(label) - 1);   // copy, never past the buffer
label[sizeof(label) - 1] = '\0';              // strncpy may leave it unterminated
if (strcmp(label, "HUMID") == 0) { /* equal */ }
@@@

`label == "HUMID"` compiles, but it compares two addresses, not the text, so it is almost always false.

## 7. Building text safely with snprintf

`snprintf` formats into a char buffer and never writes past the size you give it. It is the safe way to build a message:

@@@
char line[32];
int adc = 512;
snprintf(line, sizeof(line), "A0=%d mv=%ld", adc, adc * 5000L / 1023);
Serial.println(line);         // A0=512 mv=2502
@@@

The format codes you will use: `%d` int, `%ld` long, `%u` unsigned, `%s` a C string, `%c` a char, `%x` hexadecimal, and `%%` for a percent sign.

!! On AVR boards like the Uno, `%f` does not work: it prints `?`. Print floats with `Serial.print(value, 2)`, or keep the number as an integer (millivolts, tenths of a degree) and format that.

## 8. Common mistakes, with the actual error text

- Indexing past the end: no error. Values change "by themselves" or the board resets. Check every loop bound against the array's size.
- Comparing C strings with `==`: `warning: comparison with string literal results in unspecified behavior`.
- No room for the '\0': `char code[4] = "TEMP";` gives `error: initializer-string for 'char [4]' is too long`.
- `sizeof` on an array parameter: `warning: 'sizeof' on array function parameter 'values' will return size of 'const int*'`.
- Using the result of pop_back: `double x = v.pop_back();` gives `error: void value not ignored as it ought to be`. Read `v.back()` first, then call `pop_back()`.

## 9. Practice

1. What happens when you write `readings[10]` on a ten-element array?
2. Write the expression that counts the elements of an array `pins` in the same scope.
3. Why must a function that takes an array also take its length?
4. Translate to C++: `items.append(4.2)`, `len(items)` and `items[-1]`.
5. How many bytes does `char word[] = "LED";` occupy, and why?
6. Why does `if (cmd == "ON")` fail when cmd is a char array, and what do you write instead?
7. Format the text `T=231` (tenths of a degree, in an int called t) into a 16-byte buffer.
8. Why avoid Arduino's String class in a sketch that runs for days?

## 10. Answers

1. Nothing stops you. It reads or writes the memory just past the array, which is undefined behaviour.
2. `sizeof(pins) / sizeof(pins[0])`
3. The array decays to a pointer when it is passed, and its size is lost.
4. `items.push_back(4.2)`, `items.size()` and `items.back()`.
5. 4: three letters plus the terminating '\0'.
6. It compares addresses, not the text. Write `strcmp(cmd, "ON") == 0`.
7. `char buf[16]; snprintf(buf, sizeof(buf), "T=%d", t);`
8. It allocates memory on the fly, and on 2 KB of RAM repeated allocation fragments memory until the sketch fails.

## 11. Before moving on

[] I loop over arrays with a named size, never a magic number
[] I know C++ never checks an index, and what an overrun does
[] I pass an array's length along with it
[] I can use vector's push_back, size, back, at and a range-based for
[] I can use string's substr and find, and the to_string and stod family
[] I give every char buffer room for the '\0'
[] I compare C strings with strcmp and build text with snprintf

## 12. Programs to build

++ Store ten simulated ADC readings in an array, then print the minimum, the maximum and the mean using functions that take the array and its length.
++ Read numbers into a std::vector until a negative one is typed, then print them sorted, and print the median.
++ Write a moving average: keep the last 8 readings in a fixed array used as a ring buffer (an index that wraps with % 8), and print the average after each new reading.
++ Build the line `LED=on PWM=128 T=23.1C` with snprintf, using an int in tenths for the temperature (231), and print it.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: C++ 3 — Control flow & functions

Branches, loops, typed functions, and choosing between copies and references.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Python's elif, written in C++ | else if |  | Branching |
| Keyword that ends a switch case | break |  | Branching |
| Label for the switch branch that catches everything else | default | default: | Branching |
| Can you switch on a std::string? | No | no | Branching |
| Write the C++ conditional expression for "a if a > b else b" | (a > b) ? a : b | a > b ? a : b | Branching |
| Write the C++ for loop header equivalent to for i in range(10) | for (int i = 0; i < 10; i++) | for (int i = 0; i < 10; ++i) | Loops |
| Loop that always runs its body at least once | do while | do-while, do...while | Loops |
| Range-based for header over an int array called pins | for (int p : pins) | for (auto p : pins) | Loops |
| Return type of a function that returns nothing | void |  | Writing functions |
| What is a function declaration, or prototype? | Its header line ending in a semicolon, with no body |  | Writing functions |
| Warning for a non-void function that can reach its end without returning | control reaches end of non-void function |  | Writing functions |
| Parameter type that lets a function change the caller's int | int& | int & | Passing arguments |
| Best way to pass a std::string that a function only reads | const std::string& | const std::string &, const string& | Passing arguments |
| By default, what does a C++ function receive? | A copy of each argument | a copy, copies | Passing arguments |
| Where do default argument values go? | In the declaration | the declaration, declaration | Passing arguments |
| Name for several functions sharing one name with different parameter types | Overloading | function overloading, overloads | Passing arguments |
| Keyword for a local variable that keeps its value between calls | static |  | Scope |
| Where does a variable declared inside a for loop stop existing? | At the loop's closing brace | the closing brace, end of the loop | Scope |
| What does if (x > 5); actually do? | Controls an empty statement, so the block below always runs |  | Scope |


---


## Deck: C++ 4 — Arrays, strings & vectors

Fixed arrays and their traps, vector and string on a laptop, char buffers and snprintf on an Arduino.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Index of the last element of a 10-element array | 9 |  | Fixed-size arrays |
| Does C++ check array indexes? | No | no | Fixed-size arrays |
| Initialiser that sets every element of an int array to 0 | {} | = {}, {0} | Fixed-size arrays |
| Expression for the element count of an array called pins | sizeof(pins) / sizeof(pins[0]) | sizeof(pins)/sizeof(pins[0]) | Fixed-size arrays |
| What happens to an array when it is passed to a function? | It decays to a pointer to its first element and loses its size |  | Fixed-size arrays |
| vector method that appends an element | push_back | push_back() | std::array and std::vector |
| vector method for the number of elements | size | size() | std::array and std::vector |
| vector method for the last element | back | back() | std::array and std::vector |
| Checked element access that throws on a bad index | at | at(), .at() | std::array and std::vector |
| Exception thrown by .at() on a bad index | std::out_of_range | out_of_range | std::array and std::vector |
| Sort a vector called v in place | std::sort(v.begin(), v.end()) |  | std::array and std::vector |
| What are substr's two arguments? | Start index and length | start and length | std::string |
| What does find return when the text is absent? | std::string::npos | npos, string::npos | std::string |
| Convert the text "3.3" to a double | std::stod("3.3") | stod("3.3") | std::string |
| Character that ends every C string | '\0' | \0, null terminator, the null character | Arduino text |
| Bytes needed to store "TEMP" as a C string | 5 | five | Arduino text |
| Function that compares two C strings | strcmp | strcmp() | Arduino text |
| Function that formats into a buffer without overrunning it | snprintf | snprintf() | Arduino text |
| Format code for a long in snprintf | %ld |  | Arduino text |
| What does %f print in snprintf on an Arduino Uno? | A question mark | question mark | Arduino text |
| Why avoid the Arduino String class in long-running sketches? | Its allocations fragment the Uno's 2 KB of RAM until the sketch fails |  | Arduino text |
