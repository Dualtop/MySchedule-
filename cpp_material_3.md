# Study Material — C++ (lessons 5 and 6)

Part of the C++ topic; see cpp_material.md for how the files fit together.


# PART 1 — LESSONS


---


## C++ 5 — Pointers, References & Memory

*Lesson version 1*

!! FULL LESSON. Covers what an address is, pointers with the & and * operators, nullptr and dangling pointers, pointers and arrays, references compared with pointers, the stack and the heap, new and delete and why to avoid them, smart pointers, and living inside the Uno's 2 KB of RAM. Pairs with the "C++ 5" deck. Budget about 2 hours. Just enough to read real library code and avoid the classic bugs; not a deep dive.

Every variable lives at an address in memory. Python hides addresses completely. C++ lets you keep an address in a variable, called a **pointer**, and that is how libraries hand you objects, how arrays get passed around, and how a microcontroller's registers are reached.

You need pointers to read and use real C++ and Arduino libraries. You do not need to write clever pointer code, and you should not.

## 1. Addresses and pointers

@@@
int reading = 512;
int* p = &reading;      // p holds the address of reading

std::cout << p;         // an address, something like 0x7ffd5c2a
std::cout << *p;        // 512: the value stored at that address
*p = 600;               // write through the pointer: reading is now 600
@@@

Three pieces of notation do all the work:

@@@
int* p        in a declaration: p is a pointer to an int
&reading      the address of reading
*p            the thing p points at ("dereferencing" p)
@@@

!! `*` and `&` mean different things in a declaration and in an expression. In a declaration, `int&` makes a reference and `int*` makes a pointer. In an expression, `&x` takes an address and `*p` follows one. Read them by where they appear.

## 2. nullptr and dangling pointers

A pointer that points at nothing should hold `nullptr`. Check before you dereference:

@@@
Sensor* s = find_sensor("A0");
if (s != nullptr) {
    s->read();          // -> calls a member through a pointer
}
@@@

`s->read()` is shorthand for `(*s).read()`.

Dereferencing `nullptr` crashes a laptop program with a segmentation fault. On an Uno there is no protection at all: it quietly reads or writes whatever lives at address 0.

A **dangling** pointer points at something that no longer exists, most often a local variable of a function that has already returned:

@@@
int* broken() {
    int value = 5;
    return &value;      // warning: address of local variable 'value' returned
}
@@@

`value` is destroyed when `broken` returns, so the address is useless the moment the caller receives it.

## 3. Pointers and arrays

An array's name converts to a pointer to its first element, and pointer arithmetic moves in whole elements, not bytes:

@@@
int pins[] = {2, 3, 4};
int* p = pins;          // the same as &pins[0]
*(p + 1);               // 3: p + 1 is the next int
p[2];                   // 4: indexing works on pointers too
@@@

That is why a parameter written `const int values[]` is really a `const int*` (lesson 4). You will meet pointer arithmetic in library code and old tutorials; in your own code, use indexes.

## 4. References versus pointers

A reference (lesson 3) is another name for an existing variable. A pointer is a separate variable that holds an address.

@@@
                     reference: int& r = x     pointer: int* p = &x
can be null          no                        yes, nullptr
can change target    no, always x              yes, p = &y
used as              r = 5                     *p = 5
@@@

Use references for function parameters and wherever something must exist. Use pointers where "nothing" is a valid answer, such as a lookup that can fail, or where a library hands you one.

## 5. The stack and the heap

Local variables live on the **stack**: created when the function starts and destroyed automatically when it returns. Fast, automatic, and limited in size.

The **heap** is memory you ask for while the program runs, and must give back yourself:

@@@
int* buf = new int[100];   // ask for 100 ints on the heap
buf[0] = 1;
delete[] buf;              // give them back: delete[] for arrays, delete for one object
@@@

Forget the `delete` and the memory is never returned: a leak. Use the pointer after the `delete` and it dangles. Both mistakes are silent.

!! In modern C++ you almost never write `new` and `delete`. `std::vector` and `std::string` manage heap memory for you, and smart pointers manage single objects.

## 6. Smart pointers, on a laptop

`std::unique_ptr`, from `<memory>`, owns one object on the heap and deletes it automatically when the pointer goes out of scope:

@@@
#include <memory>
auto sensor = std::make_unique<Sensor>(4);   // a Sensor on pin 4, on the heap
sensor->read();
// no delete: the Sensor is freed when sensor goes out of scope
@@@

Tying a resource to an object, so the cleanup happens in its destructor, is called RAII. It is how C++ avoids leaks without a garbage collector, and files, locks and memory all work this way (lesson 6 covers destructors). Smart pointers are a laptop tool; on an Uno you avoid the heap altogether.

## 7. Memory on an Arduino Uno

@@@
Flash     32 KB   your program, and constants you choose to keep there
SRAM       2 KB   every variable, the stack and the heap, together
EEPROM     1 KB   values that survive power-off
@@@

2 KB holds all your variables, buffers and library objects plus the stack. When it runs out there is no error message: the stack grows into your variables, and the sketch behaves strangely or resets.

Habits that keep you inside it:

- Avoid `new`, `malloc` and the `String` class in long-running sketches. Size fixed arrays up front.
- Keep constant text in flash with the `F()` macro: `Serial.println(F("Logger ready"));` leaves the text in flash instead of copying it into SRAM.
- Use the smallest type that fits: `uint8_t` for a pin number or a flag.
- Read the line the IDE prints after compiling: "Global variables use 1402 bytes (68%) of dynamic memory". Past about 75%, the IDE warns about stability, and you should leave the rest for the stack.

## 8. Common mistakes, with the actual error text

- Returning the address of a local: `warning: address of local variable 'value' returned`.
- Writing through a pointer you never set: `int* p; *p = 5;` gives `warning: 'p' is used uninitialized`. Initialise every pointer, to `nullptr` if nothing else.
- `delete` instead of `delete[]` for an array: undefined behaviour, and no error.
- `.` on a pointer: `error: request for member 'read' in 's', which is of pointer type 'Sensor*' (maybe you meant to use '->' ?)`.
- A sketch that resets or prints garbage after adding a buffer or a library: SRAM is full. Check the compile message and shrink buffers, or move text into F().

## 9. Practice

1. Given `int x = 7; int* p = &x;`, what are `*p` and `p`?
2. Write the line that sets x to 9 through p.
3. What is `s->read()` shorthand for?
4. Name two differences between a reference and a pointer.
5. Why is returning the address of a local variable a bug?
6. What does `std::unique_ptr` do that a raw pointer from `new` does not?
7. How much SRAM does an Uno have, and what shares it?
8. What does `F("text")` do?

## 10. Answers

1. 7, and the address of x.
2. `*p = 9;`
3. `(*s).read()`
4. Any two: a reference cannot be null; a reference cannot be changed to refer to another variable; a reference needs no `*` to use.
5. The local is destroyed when the function returns, so the pointer dangles.
6. It deletes the object automatically when the pointer goes out of scope.
7. 2 KB, shared by global variables, the stack and the heap.
8. Keeps the string literal in flash, so it is not copied into SRAM.

## 11. Before moving on

[] I can read int* p, &x and *p and say what each means
[] I check a pointer against nullptr before using it
[] I use -> to call a member through a pointer
[] I know when a reference fits and when a pointer does
[] I know why I almost never write new and delete
[] I know what shares the Uno's 2 KB of SRAM
[] I wrap constant text in F() in my sketches

## 12. Programs to build

++ Write `swap_ptr(int* a, int* b)` and `swap_ref(int& a, int& b)`, call both on the same two variables, and print the values after each.
++ Print the addresses of three local variables and of every element of an int array, and explain the spacing between the addresses you see.
++ Write a function that searches an array of sensor names (`const char* names[]`) and returns a pointer to the matching name, or nullptr, and handle both outcomes in main.
++ Compile one of your sketches in the Arduino IDE and note the "Global variables use" line, then wrap every constant Serial.print string in F() and compare.


---


## C++ 6 — Classes, Headers & Multi-File Projects

*Lesson version 1*

!! FULL LESSON. Covers structs, classes with private data and public methods, constructors and initializer lists, const member functions, destructors, enum class, writing a small driver class for a sensor, and splitting a project into header and source files. Pairs with the "C++ 6" deck. Budget about 2.5 hours. Read Python Unit 7 first if classes are new to you.

Classes in C++ do what they do in Python: bundle data with the functions that work on it. Two things are new. You declare every member and its type up front, and you mark what is private, which the compiler then enforces. This is how every Arduino library is built (`Servo`, `Wire`, a sensor driver), and by the end of this lesson you can write one of your own.

## 1. struct: grouping data

@@@
struct Reading {
    uint32_t time_ms;
    int16_t  tenths_c;
    bool     valid;
};                          // the semicolon is required

Reading r = {1500, 231, true};
r.tenths_c = 235;
@@@

A struct is C++'s answer to "return two things": a function can return a `Reading`. Members are reached with `.`, or with `->` through a pointer.

## 2. class: data plus behaviour

@@@
class Led {
public:
    Led(int pin);              // constructor
    void begin();
    void on();
    void off();
    bool is_on() const;        // const: promises not to change the object

private:
    int  pin_;
    bool state_;
};
@@@

`public` members can be used by anyone; `private` members only by the class's own methods. The only difference between `struct` and `class` is that default: struct members are public unless you say otherwise, class members are private. Use a struct for plain data and a class for anything with rules.

The trailing underscore in `pin_` is a common convention for members, so they never clash with parameter names. There is no `self`: inside a method, the members are simply in scope. (`this` is a pointer to the current object, for the rare times you need it.)

## 3. Constructors and initializer lists

@@@
Led::Led(int pin) : pin_(pin), state_(false) {}

void Led::begin() {
    pinMode(pin_, OUTPUT);
}
@@@

`Led::Led` means "the constructor belonging to class Led". The part after the colon is the **member initializer list**: it initialises members before the body runs. Use it for every member; it is the only way to initialise a const member or a reference.

!! On an Arduino, global objects are constructed before the board's hardware has been set up. That is why libraries give you a `begin()` method to call from `setup()`. Follow the same pattern: the constructor only stores settings, and `begin()` touches the hardware.

A default member initialiser is shorter for a fixed starting value: write `bool state_ = false;` in the class body and leave it out of the list.

## 4. Methods and const correctness

@@@
void Led::on()  { digitalWrite(pin_, HIGH); state_ = true; }
void Led::off() { digitalWrite(pin_, LOW);  state_ = false; }
bool Led::is_on() const { return state_; }
@@@

A method marked `const` cannot change any member, and it is the only kind you can call on a const object or through a const reference. Mark every method that only reads as `const`. It documents your intent, and the compiler holds you to it.

## 5. Using the class

@@@
Led status(13);          // constructed: pin_ is 13

void setup() {
    status.begin();
}

void loop() {
    status.on();
    delay(200);
    status.off();
    delay(800);
}
@@@

On a laptop you create objects the same way: `Led status(13);` makes one on the stack, and it is destroyed automatically at the end of its scope.

## 6. Destructors

A destructor runs automatically when an object is destroyed, either at the end of its scope or when it is deleted. It is named `~ClassName()` and takes no arguments:

@@@
class LogFile {
public:
    LogFile(const char* path);
    ~LogFile();          // closes the file, however the function exits
};
@@@

That is RAII from lesson 5: `std::ofstream` closes its file in its own destructor, so on a laptop you rarely call close yourself. On an Arduino, most objects live for the whole program and destructors rarely matter.

## 7. enum class: named states

@@@
enum class Mode { Idle, Logging, Error };

Mode mode = Mode::Idle;

switch (mode) {
    case Mode::Idle:    /* ... */ break;
    case Mode::Logging: /* ... */ break;
    case Mode::Error:   /* ... */ break;
}
@@@

Named states instead of the magic numbers 0, 1 and 2: the backbone of a state machine (lesson 8). `enum class` keeps the names scoped, as `Mode::Idle`, and stops them turning into ints silently.

## 8. A driver class for a sensor

Most of the classes you write will wrap one piece of hardware. Here is one for any analog sensor:

@@@
class AnalogSensor {
public:
    AnalogSensor(uint8_t pin, uint8_t samples = 8)
        : pin_(pin), samples_(samples) {}

    // average several readings: one reading is a guess (Bridge 4)
    int read_raw() const {
        long sum = 0;
        for (uint8_t i = 0; i < samples_; i++) sum += analogRead(pin_);
        return sum / samples_;
    }

    // millivolts, in integer maths
    long read_mv() const { return read_raw() * 5000L / 1023; }

private:
    uint8_t pin_;
    uint8_t samples_;
};
@@@

Methods written inside the class body, like these, need no `ClassName::` prefix. That suits short methods; longer ones go in a .cpp file.

## 9. Splitting a project into files

Any project bigger than one screen splits each class into two files. The **header** (`.h`) holds the class declaration, which is what other files need to know. The **source** file (`.cpp`) holds the method definitions.

@@@
// led.h
#pragma once                 // include this file only once per build

class Led {
public:
    explicit Led(int pin);
    void begin();
    void on();
    void off();
    bool is_on() const;
private:
    int  pin_;
    bool state_ = false;
};
@@@

@@@
// led.cpp
#include "led.h"
#include <Arduino.h>         // pinMode and digitalWrite

Led::Led(int pin) : pin_(pin) {}
void Led::begin()       { pinMode(pin_, OUTPUT); }
void Led::on()          { digitalWrite(pin_, HIGH); state_ = true; }
void Led::off()         { digitalWrite(pin_, LOW);  state_ = false; }
bool Led::is_on() const { return state_; }
@@@

Every file that uses the class writes `#include "led.h"`: quotes for your own files, angle brackets for libraries. In the Arduino IDE, add files from the tab bar's menu with **New Tab**; they are compiled together with the sketch. On a laptop, list every .cpp file in the build: `g++ main.cpp led.cpp -o app`.

`#pragma once` stops a header being pasted in twice when two files include it. The older, fully standard form is an include guard:

@@@
#ifndef LED_H
#define LED_H
// ... the declarations ...
#endif
@@@

`explicit` on a one-argument constructor stops the compiler silently turning an int into a Led. It is a good habit.

!! Declarations go in headers and definitions in .cpp files. A function body in a header that two .cpp files include gives a linker error, `multiple definition of`. Methods defined inside the class body are the exception and are allowed.

## 10. Common mistakes, with the actual error text

- No semicolon after a class: `error: expected ';' after class definition`.
- Using a private member from outside: `error: 'int Led::pin_' is private within this context`.
- Changing a member in a const method: `error: assignment of member 'Led::state_' in read-only object`.
- A function body in a header included by two files: `multiple definition of 'helper()'` from the linker.
- Forgetting the `Led::` prefix in led.cpp: the body no longer belongs to the class, so `error: 'pin_' was not declared in this scope`.

## 11. Practice

1. What is the only difference between struct and class?
2. Write the constructor of a class `Buzzer` with members `pin_` and `freq_`, initialising both from parameters in an initializer list.
3. Why do Arduino libraries have a begin() method instead of setting up the hardware in the constructor?
4. What does `const` after a method's parameter list promise?
5. Rewrite `int mode = 2;` (0 idle, 1 logging, 2 error) with an enum class.
6. What goes in a .h file, and what goes in the matching .cpp?
7. What do `#pragma once` and an include guard prevent?
8. When does a destructor run?

## 12. Answers

1. The default access: struct members are public by default, class members private.
2. `Buzzer::Buzzer(int pin, int freq) : pin_(pin), freq_(freq) {}`
3. Global objects are constructed before the board's hardware is set up, so hardware setup waits for begin(), called from setup().
4. That the method will not change any member of the object.
5. `enum class Mode { Idle, Logging, Error };` then `Mode mode = Mode::Error;`
6. The class declaration and any function declarations go in the header; method and function definitions go in the .cpp.
7. The same header being included twice in one compile, which would define everything in it twice.
8. When the object is destroyed: at the end of its scope, or when it is deleted.

## 13. Before moving on

[] I can write a struct and return it from a function
[] I can write a class with private data and public methods
[] I initialise members in the initializer list
[] I mark read-only methods const
[] I give hardware classes a begin() method called from setup()
[] I use enum class for named states
[] I can split a class into a header with #pragma once and a .cpp file

## 14. Programs to build

++ Write a struct `Reading` and a function that returns the reading with the highest temperature from an array of them.
++ Write a class `Thermostat` with a setpoint and a hysteresis band, and a method `bool update(int tenths_c)` that says whether the heater should be on, switching only when the temperature leaves the band. Test it on your laptop with a list of readings.
++ Split your Thermostat into thermostat.h and thermostat.cpp plus a main.cpp, and build them together with `g++ main.cpp thermostat.cpp -o thermo`.
++ Write a `RunningStats` class that takes readings one at a time and reports the count, minimum, maximum and mean without storing every reading.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: C++ 5 — Pointers & memory

Addresses, pointers and references, the heap and why to avoid it, and the Uno's memory.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Operator that gives a variable's address | & | ampersand | Pointers |
| Operator that reads the value a pointer points at | * | asterisk, dereference | Pointers |
| Declare p as a pointer to int | int* p; | int *p, int* p | Pointers |
| Keyword for a pointer that points at nothing | nullptr |  | Pointers |
| What is s->read() shorthand for? | (*s).read() |  | Pointers |
| What is a dangling pointer? | One that points at an object that no longer exists, such as a returned function's local |  | Pointers |
| p points at pins[0]. What is *(p + 1)? | pins[1] | the next element | Pointers and arrays |
| Can a reference be null? | No | no | Pointers and arrays |
| Can a reference be changed to refer to another variable? | No | no | Pointers and arrays |
| Where do a function's local variables live? | On the stack | the stack, stack | Heap memory |
| Operator that frees an array allocated with new[] | delete[] | delete [] | Heap memory |
| Smart pointer that owns one object and deletes it automatically | std::unique_ptr | unique_ptr | Heap memory |
| Function that creates an object owned by a unique_ptr | std::make_unique | make_unique | Heap memory |
| Name for tying a resource's cleanup to an object's lifetime | RAII | resource acquisition is initialization | Heap memory |
| SRAM on an Arduino Uno | 2 KB | 2KB, 2048 bytes | Memory on an Uno |
| Flash on an Arduino Uno | 32 KB | 32KB | Memory on an Uno |
| EEPROM on an Arduino Uno | 1 KB | 1KB, 1024 bytes | Memory on an Uno |
| Macro that keeps a string literal in flash | F() | F | Memory on an Uno |
| What happens when an Uno runs out of SRAM? | No error: the stack overwrites variables and the sketch misbehaves or resets |  | Memory on an Uno |


---


## Deck: C++ 6 — Classes & files

Structs and classes, constructors, const methods, enum class, and splitting a project into files.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Default access of struct members | public |  | Structs and classes |
| Default access of class members | private |  | Structs and classes |
| Members that only the class's own methods can use are marked | private | private: | Structs and classes |
| What do you call the part after the colon in Led::Led(int p) : pin_(p) {} ? | The member initializer list | initializer list, member initializer list | Constructors and methods |
| What does const after a method's parameter list promise? | It will not change any of the object's members |  | Constructors and methods |
| Operator that joins a class name to a member defined outside the class | :: | scope resolution operator | Constructors and methods |
| Why do Arduino libraries have a begin() method? | Global objects are built before the hardware is set up, so setup waits for begin() in setup() |  | Constructors and methods |
| Name of the destructor of class LogFile | ~LogFile | ~LogFile() | Lifetime and states |
| When does a destructor run? | When the object is destroyed: at the end of its scope, or on delete |  | Lifetime and states |
| Write the declaration of an enum class Mode with the values Idle and Logging | enum class Mode { Idle, Logging }; |  | Lifetime and states |
| How do you name the Idle value of enum class Mode? | Mode::Idle |  | Lifetime and states |
| What does read_mv() return in the AnalogSensor class? | The averaged reading in millivolts | millivolts | A driver class |
| Why does the AnalogSensor class average several readings? | One reading is a guess: averaging reduces the noise |  | A driver class |
| Directive that stops a header being included twice | #pragma once | pragma once | Multi-file projects |
| How do you include your own header led.h? | #include "led.h" |  | Multi-file projects |
| Which file holds a class's method definitions? | The .cpp file | .cpp, the source file | Multi-file projects |
| Linker error from a function body in a header included by two .cpp files | multiple definition | multiple definition of | Multi-file projects |
| Keyword that stops a one-argument constructor converting silently | explicit |  | Multi-file projects |
| Compile main.cpp and thermostat.cpp into one program called thermo | g++ main.cpp thermostat.cpp -o thermo |  | Multi-file projects |
