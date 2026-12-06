# Study Material — Python ↔ Hardware Bridge

Four short lessons that connect the Python units to the breadboard work. Each one ends with a script that runs.


# PART 1 — LESSONS



---


## Bridge 1 — Reading the Board with pySerial

*Lesson version 1*


!! Gets your Arduino's output into Python instead of the Serial Monitor. Covers installing pyserial, finding the port, the auto-reset trap, decoding bytes, and turning a line of text into a number you can compute with. About an hour. You end with a script that prints live sensor values.

## 1. Why bother

The Serial Monitor can do exactly one thing: show you text. It cannot save, average, plot, or compare against yesterday's run. The moment you want to answer "is the reading drifting?" you need the data somewhere else.

pySerial is the bridge. Your sketch already prints numbers. This lesson makes Python read them.

Nothing about the sketch changes. If your LDR divider prints a value every 500 ms, it keeps doing that — you are simply attaching a different listener.

## 2. Install it, and the name trap

@@@
pip install pyserial
@@@

The package is **pyserial**. The module you import is **serial**. They are different words and that catches everyone once.

@@@
import serial          # correct
@@@

There is an unrelated, abandoned package on PyPI actually called `serial`. If you `pip install serial` you get that one, and the first thing you see is:

@@@
AttributeError: module 'serial' has no attribute 'Serial'
@@@

Fix: `pip uninstall serial`, then `pip install pyserial`.

## 3. Finding the port

pySerial ships a tool that lists every port it can see:

@@@
python -m serial.tools.list_ports
@@@

What you are looking for:

@@@
Windows   COM3, COM4, ...
macOS     /dev/cu.usbmodem14201
Linux     /dev/ttyACM0  or  /dev/ttyUSB0
@@@

Run it twice — once with the board unplugged, once plugged in. The port that appears is yours. That trick beats guessing every time.

On Linux you may get a permissions error until your user is in the `dialout` group. Log out and back in after adding yourself.

## 4. Opening the port

@@@
import serial

ser = serial.Serial('COM3', 9600, timeout=1)
@@@

Three arguments and all three matter.

**Port** — whatever you found above, as a string.

**Baud rate** — must match `Serial.begin(9600)` in your sketch exactly. A mismatch does not error. It gives you fluent gibberish, which is far more confusing than a crash. If your output looks like `‡ø?‡`, the baud rate is wrong.

**timeout** — seconds `readline()` will wait before giving up. Without it, a board that stops talking hangs your program forever with no error and no output.

!! Only one program can hold a serial port. If the Arduino IDE's Serial Monitor is open, Python cannot have it. You will see: `serial.serialutil.SerialException: could not open port 'COM3': PermissionError(13, 'Access is denied.', None, 5)`. Close the Serial Monitor. This is the single most common first failure.

## 5. The auto-reset trap

On an Uno, Nano, and most clones, opening the serial port toggles the DTR line, and DTR is wired to the reset pin. Opening the port **restarts your sketch**.

So the first thing Python sees is a board booting: nothing at all for a moment, then possibly a partial line.

@@@
import serial
import time

ser = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)              # let the board finish rebooting
ser.reset_input_buffer()   # throw away whatever arrived during the reboot
@@@

Two seconds is the number people use because the bootloader waits about that long. Skip this and your first few readings will be junk or missing, and you will blame your sensor.

## 6. Reading a line

@@@
line = ser.readline()
print(line)
@@@

@@@
b'512\r\n'
@@@

That is not a string. The `b` prefix means **bytes** — raw data off the wire. Three things have to happen before it is a number.

@@@
line = ser.readline()          # b'512\r\n'
text = line.decode('utf-8')    # '512\r\n'
text = text.strip()            # '512'
value = int(text)              # 512
@@@

`decode` turns bytes into text. `strip` removes the carriage return and newline that `Serial.println` adds. `int` turns the text into a number.

Chained, which is how you will actually write it:

@@@
value = int(ser.readline().decode('utf-8').strip())
@@@

Electrical noise on a USB cable can produce a byte that is not valid UTF-8, which raises `UnicodeDecodeError`. Cheap insurance:

@@@
text = ser.readline().decode('utf-8', errors='ignore').strip()
@@@

## 7. Empty lines and partial lines

Two things arrive that are not numbers.

When the timeout expires with nothing received, `readline()` returns empty bytes `b''`. After stripping you have `''`, and `int('')` raises:

@@@
ValueError: invalid literal for int() with base 10: ''
@@@

When you open the port mid-transmission you catch half a number. `'51'` converts fine and silently lies to you; `'5.1.2'` raises the same ValueError.

Guard both:

@@@
text = ser.readline().decode('utf-8', errors='ignore').strip()
if not text:
    continue                 # timeout, nothing to do
try:
    value = int(text)
except ValueError:
    print('skipped junk:', repr(text))
    continue
@@@

`repr()` rather than plain printing, so you can see exactly what arrived, invisible characters included.

## 8. A complete reader

@@@
import serial
import time

PORT = 'COM3'
BAUD = 9600

with serial.Serial(PORT, BAUD, timeout=1) as ser:
    time.sleep(2)
    ser.reset_input_buffer()
    print(f"Listening on {PORT} at {BAUD} baud. Ctrl-C to stop.")

    try:
        while True:
            text = ser.readline().decode('utf-8', errors='ignore').strip()
            if not text:
                continue
            try:
                counts = int(text)
            except ValueError:
                continue
            volts = counts * 5.0 / 1023
            print(f"{counts:4d} counts   {volts:5.2f} V")
    except KeyboardInterrupt:
        print("\nStopped.")
@@@

Worth noticing:

The `with` block closes the port for you, even if the program crashes. A port left open stays locked until the process dies, and then you cannot reopen it or use the Serial Monitor.

`KeyboardInterrupt` is the exception Ctrl-C raises. Catching it turns an ugly red traceback into a clean exit.

`counts * 5.0 / 1023` converts the raw 10-bit reading into volts. That one line is the difference between a demo and an instrument — 512 means nothing to anyone, 2.50 V means something to everyone.

## 9. Talking back to the board

Serial is two-way. To send, write bytes:

@@@
ser.write(b'1')          # send the character 1
ser.write(b'LED ON\n')   # send a line
@@@

The `b` prefix again — you send bytes, not text. To send a variable:

@@@
brightness = 200
ser.write(f"{brightness}\n".encode('utf-8'))
@@@

On the Arduino side, `Serial.read()` or `Serial.parseInt()` picks it up. This is how a Python script dims an LED, but get reading solid first.

## 10. Common mistakes, with the actual error text

@@@
ModuleNotFoundError: No module named 'serial'
@@@
pyserial is not installed in the interpreter you are running. If you use a virtual environment, install it inside that environment.

@@@
AttributeError: module 'serial' has no attribute 'Serial'
@@@
You installed the wrong `serial` package. Uninstall it, install pyserial.

@@@
serial.serialutil.SerialException: could not open port 'COM3': PermissionError(13, 'Access is denied.', None, 5)
@@@
Something else owns the port — nearly always the Serial Monitor, sometimes a previous Python run that never closed.

@@@
serial.serialutil.SerialException: could not open port 'COM5': FileNotFoundError(2, 'The system cannot find the file specified.', None, 2)
@@@
Wrong port name, or the board is unplugged. Re-run list_ports.

@@@
ValueError: invalid literal for int() with base 10: ''
@@@
A timeout returned an empty line and you converted it anyway.

## 11. Practice

1. List your ports with the board unplugged, plug it in, list again, and write down the port name.
2. Read and print 20 raw lines exactly as they arrive, using `repr()` so you can see the `\r\n`.
3. Add the decode/strip/int pipeline and print the numbers.
4. Delete the `time.sleep(2)` and count how many bad lines you get at startup. Put it back.
5. Print counts and volts side by side, two decimals on the volts.
6. Open the Serial Monitor while your script is running and read the exact error.
7. Make the script stop cleanly on Ctrl-C with a message rather than a traceback.
8. Set the baud rate to 4800 while the sketch stays at 9600 and look at the output so you recognise it later.

## 12. Answers to the tricky ones

Problem 2: `print(repr(ser.readline()))` — you should see `b'512\r\n'`. The `\r` comes from `println`; `strip()` is what removes it.

Problem 4: expect one or two junk lines, sometimes a `UnicodeDecodeError`. The reset happens the instant the port opens, so anything read in the first two seconds is a booting board.

Problem 8: you get consistent, stable-looking garbage characters. Remember the shape of it — a baud mismatch looks like a broken sensor to anyone who has not seen it before.

## 13. Before moving on

[] I know the package is pyserial and the import is serial
[] I can find my port without guessing
[] I know why the board resets when Python opens the port, and I sleep 2 seconds
[] I can turn b'512\r\n' into the integer 512 and explain each step
[] I handle empty lines and junk lines without crashing
[] My script exits cleanly on Ctrl-C
[] I can convert counts to volts and print both
[] I recognise the Access is denied error as the Serial Monitor holding the port



---


## Bridge 2 — Logging to CSV

*Lesson version 1*


!! Turns a live stream into a file you can analyse later. Covers the csv module, the Windows blank-row trap, timestamps, flushing, and who controls the sample rate. About an hour. You end with a logger you can leave running.

## 1. What a log file buys you

A reading on screen is gone the moment it scrolls. A reading in a file can be plotted, compared against last week, and shown to somebody else.

CSV is the right format here. It is plain text, every tool opens it, and the standard library writes it. Nothing to install.

## 2. The smallest possible writer

@@@
import csv

with open('log.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['seconds', 'counts', 'volts'])
    writer.writerow([0.0, 512, 2.50])
@@@

@@@
seconds,counts,volts
0.0,512,2.5
@@@

`csv.writer` handles the commas, quoting, and line endings. You hand it a list; it writes a row. Its sibling `writer.writerows(rows)` takes a list of rows and writes them all in one call, which suits a batch you collected in a list first.

!! `newline=''` is not optional on Windows. Leave it out and every other line in your file is blank, because the csv module writes `\r\n` and Windows text mode turns that into `\r\r\n`. It is the single most common CSV bug and it looks like corruption.

## 3. File modes

@@@
'w'   truncate and write   — wipes the file the moment you open it
'a'   append               — adds to the end, creates the file if missing
'r'   read
@@@

`'w'` is right for one experiment per file. `'a'` is right for a long-running log you restart occasionally.

With `'a'` you must not write the header every run, or your data file grows header rows in the middle of it. Check first:

@@@
import os

new_file = not os.path.exists('log.csv')

with open('log.csv', 'a', newline='') as f:
    writer = csv.writer(f)
    if new_file:
        writer.writerow(['seconds', 'counts', 'volts'])
@@@

A better habit for real experiments: put the date and time in the filename and never append at all.

@@@
import time

stamp = time.strftime('%Y-%m-%d_%H-%M-%S')
filename = f"ldr_{stamp}.csv"
@@@

Now every run is its own file and nothing can overwrite yesterday's data.

One Windows trap belongs here too: while a CSV is open in Excel, Excel locks the file, and opening it for writing from Python fails with `PermissionError`. Close it in Excel first, or open a copy.

## 4. Time columns

A data file without time is nearly useless. Two useful forms, and they answer different questions.

@@@
import time

start = time.time()              # seconds since 1 Jan 1970
elapsed = time.time() - start    # seconds since the run started
@@@

`elapsed` is what you plot — it starts at zero and counts up in seconds.

`time.strftime('%H:%M:%S')` is what you read — it tells you the lights were switched on at 14:32.

Log both when you can. They cost one column each.

@@@
writer.writerow([round(elapsed, 3), time.strftime('%H:%M:%S'), counts, volts])
@@@

Round the elapsed time. Raw floats give you `1.0009999275207520` and nobody wants that in a spreadsheet.

## 5. Flushing, or why your file is empty

Writes are buffered. Python hands data to the OS in chunks, and the file on disk stays empty — sometimes for thousands of rows — until the buffer fills or the file is closed.

Kill a logger with Ctrl-C and you can lose everything you were watching scroll past.

@@@
writer.writerow(row)
f.flush()            # push it to disk now
@@@

For a reading every half second, flushing every row costs nothing and means the file is always current. You can open it in another program while the logger runs and see live data.

## 6. Who sets the sample rate

This confuses people. Adding `time.sleep(0.5)` to the Python loop does **not** slow the readings down — it just lets them pile up in the OS buffer while you nap, and then you read stale data at full speed.

The Arduino decides the rate. `delay(500)` in the sketch means two samples a second, and Python simply consumes them as they arrive.

If you cannot change the sketch, read everything and log every Nth line, or use `ser.reset_input_buffer()` before each read to skip the backlog and take the freshest value.

## 7. The complete logger

@@@
import csv
import time
import serial

PORT = 'COM3'
BAUD = 9600

stamp = time.strftime('%Y-%m-%d_%H-%M-%S')
filename = f"ldr_{stamp}.csv"

with serial.Serial(PORT, BAUD, timeout=1) as ser, \
     open(filename, 'w', newline='') as f:

    time.sleep(2)
    ser.reset_input_buffer()

    writer = csv.writer(f)
    writer.writerow(['elapsed_s', 'clock', 'counts', 'volts'])

    start = time.time()
    n = 0
    print(f"Logging to {filename}. Ctrl-C to stop.")

    try:
        while True:
            text = ser.readline().decode('utf-8', errors='ignore').strip()
            if not text:
                continue
            try:
                counts = int(text)
            except ValueError:
                continue

            elapsed = time.time() - start
            volts = counts * 5.0 / 1023
            writer.writerow([round(elapsed, 3), time.strftime('%H:%M:%S'),
                             counts, round(volts, 4)])
            f.flush()

            n += 1
            print(f"\r{n} rows   {counts:4d} counts   {volts:5.2f} V", end='')
    except KeyboardInterrupt:
        print(f"\nStopped. {n} rows written to {filename}")
@@@

The backslash at the end of the `with` line continues the statement — two files opened by one `with`, both closed automatically.

`print(..., end='')` with a leading `\r` rewrites the same line instead of scrolling forever.

## 8. Reading it back

@@@
import csv

seconds = []
volts = []

with open('ldr_2026-03-14_14-32-06.csv', newline='') as f:
    reader = csv.reader(f)
    next(reader)                      # skip the header row
    for row in reader:
        seconds.append(float(row[0]))
        volts.append(float(row[3]))

print(f"{len(volts)} readings, first {volts[0]:.2f} V, last {volts[-1]:.2f} V")
@@@

!! Everything you read from a CSV is a string. `'2.5'` is text, not a number — `'2.5' + 1` raises TypeError and `'10' < '9'` is True because that is alphabetical order. Convert with `float()` or `int()` on the way in, every time.

`next(reader)` consumes one row, which is how you skip the header. Forget it and `float('elapsed_s')` raises ValueError.

## 9. Common mistakes

@@@
A blank line between every row
@@@
You forgot `newline=''` in `open()`.

@@@
PermissionError: [Errno 13] Permission denied: 'log.csv'
@@@
The file is open in Excel. Excel takes an exclusive lock. Close it.

@@@
ValueError: could not convert string to float: 'elapsed_s'
@@@
You did not skip the header row.

@@@
IndexError: list index out of range
@@@
A trailing blank line in the file, or a row that got cut off when the logger died mid-write. Skip empty rows: `if not row: continue`.

The file is empty after an hour of logging — you never flushed and never closed.

## 10. Practice

1. Write a five-row CSV by hand with a header, open it in a text editor, and confirm there are no blank lines.
2. Modify the logger to also record a run label you type at the start.
3. Log for two minutes with the sensor covered for the middle 30 seconds. Look at the file.
4. Read the file back and print the number of rows, the first reading, and the last.
5. Print the minimum and maximum volts from the file without using min/max — write the loop.
6. Add a filename timestamp so two runs cannot collide.
7. Remove `f.flush()`, log for 30 seconds, kill it with Ctrl-C, and see how much you lost. Put it back.
8. Open the CSV in Excel while the logger is running and read the error Python gives you.

## 11. Answers to the tricky ones

Problem 3: covered-sensor rows are obvious in the file — a block of much lower or higher counts depending on how your divider is wired. If they are not obvious, your divider may be saturated; that is a real finding, not a bug.

Problem 5: track `lo = None` and compare, updating when a value is smaller. Starting from `lo = 0` is the classic error, because no voltage is below zero and your minimum stays 0 forever.

Problem 7: depending on buffer size you can lose everything. That is why instruments flush.

## 12. Before moving on

[] I always pass newline='' when opening a CSV for writing
[] I know the difference between 'w' and 'a' and when the header gets duplicated
[] I log elapsed seconds and wall-clock time
[] I flush after each row so the file survives Ctrl-C
[] I know the sketch sets the sample rate, not my Python loop
[] I can read a CSV back and convert every field to a number
[] I know why reading a CSV gives me strings
[] My filenames carry a timestamp so runs cannot overwrite each other



---


## Bridge 3 — Plotting with Matplotlib

*Lesson version 1*


!! Turns the log file into a graph. Covers the pyplot basics, axis labels with units, saving before showing, converting counts to volts, and the handful of errors that produce a blank window. About an hour. You end with a PNG of your sensor's behaviour over time.

## 1. Install and import

@@@
pip install matplotlib
@@@

@@@
import matplotlib.pyplot as plt
@@@

That import line is a convention so strong that every example on the internet assumes it. Type it the same way and every answer you find will fit your code.

## 2. The smallest plot

@@@
import matplotlib.pyplot as plt

seconds = [0, 1, 2, 3, 4]
volts = [2.50, 2.48, 1.90, 1.20, 1.18]

plt.plot(seconds, volts)
plt.show()
@@@

`plot(x, y)` draws a line through the points. `show()` opens the window.

`show()` **blocks**. Your script stops on that line until you close the window. That is correct behaviour, not a hang — it catches everyone once, usually while wondering why the logging loop stopped.

## 3. A plot you would show somebody

Bare axes are a draft. Four more lines make it a result.

@@@
plt.plot(seconds, volts)
plt.xlabel('Time (s)')
plt.ylabel('LDR voltage (V)')
plt.title('Light level, bench lamp switched off at t=2s')
plt.grid(True)
plt.show()
@@@

!! Every axis label carries a unit. "Time" is useless; "Time (s)" is a measurement. This is the habit that separates a lab plot from a screenshot, and it is what lets you read your own plot a month later.

## 4. Saving the figure

@@@
plt.savefig('light_test.png', dpi=150)
plt.show()
@@@

Order matters. `show()` hands the figure to the GUI and clears it, so a `savefig` **after** `show` writes a blank image. Save first, display second. Always.

`dpi=150` is a good default — sharp on screen, fine in a document. `bbox_inches='tight'` trims the white border if the labels are getting clipped.

## 5. Plotting your actual log

@@@
import csv
import matplotlib.pyplot as plt

seconds = []
volts = []

with open('ldr_2026-03-14_14-32-06.csv', newline='') as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        if not row:
            continue
        seconds.append(float(row[0]))
        volts.append(float(row[3]))

plt.plot(seconds, volts, linewidth=1)
plt.xlabel('Time (s)')
plt.ylabel('LDR voltage (V)')
plt.title(f'LDR response, {len(volts)} samples')
plt.grid(True, alpha=0.3)
plt.savefig('ldr_response.png', dpi=150, bbox_inches='tight')
plt.show()
@@@

That is the whole pipeline: sketch prints, Python logs, Python plots. Everything after this is refinement.

## 6. Counts or volts

Plot volts, not counts, unless you have a reason.

@@@
volts = counts * 5.0 / 1023
@@@

A 10-bit ADC gives 0 to 1023 across 0 to 5 V, so each count is about 4.9 mV. Counts are an internal detail of the chip. Volts are a physical quantity somebody else can check with a multimeter.

If your board runs at 3.3 V, the 5.0 becomes 3.3. If you have changed the analog reference, use that number instead. Getting this wrong scales your entire plot and nothing looks obviously broken, which is why it is worth a comment in the code.

## 7. Two series on one plot

@@@
plt.plot(seconds, volts_a, label='Sensor A')
plt.plot(seconds, volts_b, label='Sensor B')
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)')
plt.legend()
plt.show()
@@@

`label=` names the line, `legend()` draws the key. Without `legend()` the labels do nothing and the plot is ambiguous.

## 8. Lines, points, and histograms

@@@
plt.plot(x, y)                 # line — data in time order
plt.scatter(x, y)              # points — no implied order
plt.plot(x, y, 'o-')           # both, points marked on the line
plt.hist(values, bins=20)      # distribution of one list of numbers
@@@

Use a line when the x axis is time and the samples are sequential. Use scatter when x and y are two independent measurements. Use a histogram when you took many readings of one thing and want to see the spread — which is exactly the next lesson.

## 9. Axis control

@@@
plt.ylim(0, 5)                 # force the full ADC range
plt.xlim(0, 60)
@@@

Autoscaling zooms to your data, which can make 30 mV of noise look like a catastrophe. Forcing `ylim(0, 5)` on a 5 V system shows the reading in context. Do both — one to see the shape of the noise, one to see how much it actually matters.

## 10. Live plotting, and why to skip it

You can animate a plot as data arrives:

@@@
plt.ion()
line, = plt.plot([], [])
# ... in the loop: update the data, plt.pause(0.01)
@@@

It is a rabbit hole. Redraw timing, buffer backlog, and blitting will eat an afternoon and teach you nothing about electronics.

Log to CSV, then plot. If you want live feedback while an experiment runs, print to the terminal. Come back to animation when you have a reason.

## 11. Common mistakes

@@@
ValueError: x and y must have same first dimension, but have shapes (240,) and (239,)
@@@
Your lists are different lengths — usually a partial final row in the CSV, or an append inside an `if` that did not always run.

@@@
A window opens and is completely empty
@@@
You called `show()` before `plot()`, or you plotted empty lists. Print `len(seconds)` first.

@@@
The saved PNG is blank
@@@
`savefig` came after `show`.

@@@
TypeError: unsupported operand type(s) for *: 'str' and 'float'
@@@
You forgot `float()` on the CSV values and are multiplying text.

@@@
The script freezes and nothing else runs
@@@
`show()` blocks until the window is closed. That is expected.

## 12. Practice

1. Plot five hand-typed points with labelled axes and a title.
2. Plot your real log file in volts.
3. Save it as a PNG and open the file to confirm it is not blank.
4. Force the y axis to 0–5 V, save, then remove the limit and save again. Compare.
5. Plot counts and volts as two figures and decide which you would put in a report.
6. Log a run where you cover the sensor twice and annotate the plot title with what you did.
7. Deliberately break the x and y lengths and read the error.
8. Draw a histogram of 200 readings taken with the light held constant.

## 13. Answers to the tricky ones

Problem 4: with `ylim(0, 5)` most sensor noise flattens into a clean line. That is the honest picture of how much it matters. The zoomed version is the honest picture of what the noise is. Both are true; a report usually needs the first and a debugging session needs the second.

Problem 8: you should get a narrow cluster a few counts wide. If it is wide or double-humped, something is interfering — a nearby motor, a bad ground, a loose jumper. That histogram is a diagnostic, and it leads directly into the next lesson.

## 14. Before moving on

[] I import pyplot as plt without thinking about it
[] Every axis label I write includes a unit
[] I call savefig before show, and I know why
[] I can plot straight from a CSV file
[] I convert counts to volts and can explain the 5.0/1023
[] I know when to use plot, scatter, and hist
[] I can put two labelled series on one figure with a legend
[] I am not building a live plotter yet



---


## Bridge 4 — Noise, Averaging & Basic Stats

*Lesson version 1*


!! Why one reading is never enough, and what averaging actually buys you. Covers mean, standard deviation, the standard error of the mean, the resolution floor, and the difference between random noise and a systematic error. About an hour. This is the real version of "average 10 samples".

## 1. One reading is a guess

Hold the light perfectly steady, take ten readings, and you get ten different numbers. Nothing is broken. Every measurement carries noise: thermal noise in the sensor, ripple on the supply, mains hum picked up by your jumper wires, and the ADC's own quantisation.

The honest way to report a measurement is a centre and a spread. Not "512" but "512.3 give or take 1.8".

## 2. The two numbers

@@@
import statistics

data = [511, 513, 512, 514, 510, 512, 513, 511, 512, 513]

print(statistics.mean(data))     # 512.1  — best estimate of the true value
print(statistics.stdev(data))    # 1.287  — how much the readings scatter
@@@

**Mean** is your best estimate of the value.

**Standard deviation** is the typical distance of a reading from that mean. It is the noise, in the same units as the measurement.

For roughly normal noise, about 68% of readings land within one standard deviation of the mean and about 95% within two. So a stdev of 1.3 counts means nearly every reading is within ±3 counts, which on a 5 V board is about ±13 mV.

## 3. stdev or pstdev

@@@
statistics.stdev(data)     # sample standard deviation, divides by n-1
statistics.pstdev(data)    # population standard deviation, divides by n
@@@

Use `stdev`. You have a sample of the readings your sensor could have produced, not the complete population of them. `pstdev` is for when your list is the entire population, which for measurements it never is.

With more than about 30 samples the difference is under 2% and stops mattering. With 5 samples it matters.

@@@
statistics.StatisticsError: variance requires at least two data points
@@@

That is `stdev` on a one-item list.

## 4. What averaging actually buys you

This is the part the "average 10 samples" advice leaves out.

The mean of N noisy readings is itself uncertain, and its uncertainty is the **standard error of the mean**:

@@@ math
SEM = s / sqrt(N)

s = standard deviation of the readings
N = how many readings you averaged
@@@

One reading of a signal with s = 1.3 counts is uncertain by 1.3 counts. Average 10 and the uncertainty is 1.3/√10 = 0.41 counts. Average 100 and it is 0.13 counts.

!! Notice the shape of that. Going from 1 sample to 10 gains you a factor of 3.2. Going from 10 to 100 gains you another factor of 3.2 — ten times the work for the same improvement. Averaging has strongly diminishing returns, which is why nobody averages a million samples.

@@@
import statistics
import math

s = statistics.stdev(data)
sem = s / math.sqrt(len(data))
print(f"{statistics.mean(data):.2f} +/- {sem:.2f} counts")
@@@

## 5. The resolution floor

A 10-bit ADC on a 5 V reference has a step size of:

@@@ math
1 LSB = 5.0 / 1023 = 4.9 mV
@@@

LSB means least significant bit — one count. The ADC cannot resolve anything finer, so a perfectly steady voltage still reads as one fixed number, or flickers between two adjacent ones.

If your standard deviation comes out **below about 1 count**, you have hit the resolution floor. Averaging past that point buys you very little, because there is almost no noise left to average away — the limit is now the ADC's step size, not randomness.

If your standard deviation is 20 counts, you do not have a resolution problem, you have an interference problem. Averaging will hide it; finding it is better. Check your ground connections first.

## 6. Random noise versus systematic error

Averaging removes **random** error — the scatter that is equally likely to be high or low.

Averaging does absolutely nothing about **systematic** error — an offset or a gain error that pushes every reading the same way.

@@@
Random       readings scatter around the true value    fixed by averaging
Systematic   every reading is off by +40 counts        fixed by calibration
@@@

A 5 V rail that is actually 4.83 V makes every voltage you calculate about 3.5% high, and no amount of averaging notices. Measure your actual supply with a multimeter and put that number in the code:

@@@
VREF = 4.83          # measured, not assumed
volts = counts * VREF / 1023
@@@

That single change is usually the largest accuracy improvement available to you, and it takes thirty seconds.

## 7. Outliers and the median

One wild reading — a loose wire, a switching motor — drags the mean badly and inflates the stdev.

@@@
data = [512, 513, 511, 512, 998, 513]

statistics.mean(data)      # 593.2   ruined by one value
statistics.median(data)    # 512.5   barely moved
@@@

The median is the middle value of the sorted data and it does not care how extreme an outlier is.

Use the mean when the noise is well behaved. Use the median when your data may contain junk. A common compromise in firmware is to take several readings, throw away the highest and lowest, and average the rest.

## 8. The complete analyser

@@@
import csv
import math
import statistics
import matplotlib.pyplot as plt

counts = []
with open('steady_light.csv', newline='') as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        if row:
            counts.append(int(row[2]))

VREF = 5.0
n = len(counts)
mean = statistics.mean(counts)
sd = statistics.stdev(counts)
sem = sd / math.sqrt(n)

print(f"samples   {n}")
print(f"mean      {mean:.2f} counts   {mean * VREF / 1023:.4f} V")
print(f"stdev     {sd:.2f} counts   {sd * VREF / 1023 * 1000:.1f} mV")
print(f"SEM       {sem:.3f} counts")
print(f"range     {min(counts)} to {max(counts)}  ({max(counts) - min(counts)} counts)")
print(f"median    {statistics.median(counts)}")

plt.hist(counts, bins=range(min(counts), max(counts) + 2))
plt.xlabel('ADC counts')
plt.ylabel('How many readings')
plt.title(f'{n} readings, mean {mean:.1f}, stdev {sd:.2f}')
plt.savefig('noise_histogram.png', dpi=150, bbox_inches='tight')
plt.show()
@@@

Run that on a few hundred readings taken with the light held constant and you learn more about your setup than any single measurement can tell you.

## 9. Reading the histogram

**One narrow peak** — normal noise. Average and move on.

**One wide peak** — real interference. Look at grounding, wire length, and anything switching nearby.

**Two peaks** — the reading is flipping between two states. A loose connection, or a signal genuinely changing during your sampling window.

**A peak with a tail** — something occasional is disturbing it. The median will survive this; the mean will not.

## 10. Sampling a signal that is changing

If the light level drifts while you take 200 samples, your standard deviation measures the drift, not the noise. You have measured the room, not the sensor.

Keep the noise run short and the conditions fixed. Ten seconds of samples with nothing moving tells you about your instrument. Ten minutes of samples tells you about the afternoon.

Both are worth doing. Just do not confuse them.

## 11. Common mistakes

@@@
statistics.StatisticsError: variance requires at least two data points
@@@
stdev of a single reading.

@@@
TypeError: can't convert type 'str' to numerator/denominator
@@@
You passed strings straight from the CSV into `mean`. Convert first.

Reporting a mean to six decimal places when the stdev is 1.3 counts. Your precision is a tenth of a count at best — say `512.1`, not `512.099998`.

Averaging away a problem instead of finding it. A stdev of 30 counts is a message, not a nuisance.

Assuming the supply is exactly 5.00 V. It is not.

## 12. Practice

1. Take 200 readings with the light held constant and print mean, stdev, min, max.
2. Convert the stdev to millivolts and compare it to 4.9 mV. Are you at the resolution floor?
3. Compute the SEM for the first 10 readings and for all 200. Compare the improvement to √20.
4. Plot the histogram and classify its shape using section 9.
5. Measure your 5 V rail with a multimeter and redo the conversion with the real number. How much did the answer move?
6. Insert one fake outlier into the list and compare what it does to the mean and the median.
7. Take 200 readings while slowly moving your hand over the sensor and compare that stdev to the steady one.
8. Write a function `summarise(values)` that returns mean, stdev, and SEM as a tuple.

## 13. Answers to the tricky ones

Problem 2: a stdev under 1 count means the ADC's step size is your limit, not noise. More averaging is wasted effort — to do better you need a higher-resolution converter or an amplified signal.

Problem 3: $√(200/10) ≈ 4.5$, so the SEM should improve by roughly that factor. If it improved far less, your signal was drifting and the extra samples were not independent.

Problem 7: the moving-hand stdev will be enormous. That is the difference between measuring your instrument and measuring the world, and it is the reason "take more samples" is not automatically better.

## 14. Before moving on

[] I report a measurement as a centre and a spread, never a bare number
[] I use stdev, not pstdev, for measurements
[] I can write the SEM formula and explain why 100 samples is only 3x better than 10
[] I know 1 LSB is about 4.9 mV on a 10-bit 5 V ADC
[] I can tell a resolution floor from an interference problem
[] I know averaging cannot fix a systematic offset, and calibration can
[] I have measured my actual supply voltage and put it in my code
[] I can read a histogram and say what shape it is



---


# PART 2 — FLASHCARDS


Format: each deck lists `Front` then `Back`. Decks map one-to-one onto the lessons above.



---


## Deck: Bridge 1 — pySerial


Installing, opening a port, decoding bytes, and the errors you will actually hit.


*19 cards*


| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Package name you pip install to talk to serial ports | pyserial |  | Getting connected |
| 2 | Module name you import to talk to serial ports | serial |  | Getting connected |
| 3 | Command that lists every serial port Python can see | python -m serial.tools.list_ports |  | Getting connected |
| 4 | Write the expression that opens COM3 at 9600 baud with a 1 second timeout | serial.Serial("COM3", 9600, timeout=1) |  | Opening the port |
| 5 | Method that reads one line from the serial port | readline() | ser.readline(), readline | Turning bytes into numbers |
| 6 | What type does ser.readline() return? | bytes |  | Turning bytes into numbers |
| 7 | Method that converts bytes into a str | decode() | decode, .decode("utf-8") | Turning bytes into numbers |
| 8 | Method that removes the trailing newline from a line of text | strip() | strip | Turning bytes into numbers |
| 9 | What does ser.readline() return when the timeout expires? | b"" | empty bytes, b'' | Turning bytes into numbers |
| 10 | Exception type when the Serial Monitor still owns the port | PermissionError | SerialException | Two-way and wrap-up |
| 11 | Why does the Arduino restart when Python opens the port? | opening the port toggles DTR, which is wired to reset | DTR, DTR toggles reset | Opening the port |
| 12 | How long should you sleep after opening the port before trusting data? | 2 seconds | 2, two seconds | Opening the port |
| 13 | Method that throws away data received during the board's reset | reset_input_buffer() | ser.reset_input_buffer() | Opening the port |
| 14 | Exception raised by int("") on an empty line | ValueError |  | Turning bytes into numbers |
| 15 | What must the baud rate in Python match? | the Serial.begin value in the sketch | Serial.begin(), the sketch baud rate | Opening the port |
| 16 | What does the output look like when the baud rate is wrong? | consistent garbage characters | gibberish, garbage | Opening the port |
| 17 | Keyword that closes the serial port automatically | with |  | Two-way and wrap-up |
| 18 | Write the call that sends the byte 1 to the Arduino | ser.write(b"1") |  | Two-way and wrap-up |
| 19 | Exception you catch so Ctrl-C exits cleanly | KeyboardInterrupt |  | Two-way and wrap-up |


---


## Deck: Bridge 2 — CSV Logging


Writing rows, the newline trap, timestamps, flushing, and reading data back.


*18 cards*


| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Standard library module that writes CSV files | csv |  | Writing rows |
| 2 | Keyword argument to open() that stops blank rows between CSV lines | newline="" | newline='' | Writing rows |
| 3 | What goes wrong if you omit newline="" on Windows? | a blank line appears between every row | blank rows, double spacing | Writing rows |
| 4 | Write the expression that creates a CSV writer for file f | csv.writer(f) |  | Writing rows |
| 5 | Method that writes a single row | writerow() | writerow | Writing rows |
| 6 | Method that writes many rows at once | writerows() | writerows | Writing rows |
| 7 | File mode that erases the file and starts fresh | "w" | w | Writing rows |
| 8 | File mode that adds to the end of an existing file | "a" | a | Writing rows |
| 9 | Write the expression that gives seconds since the epoch | time.time() |  | Time and durability |
| 10 | Write the expression for seconds elapsed since a saved start time | time.time() - start |  | Time and durability |
| 11 | Method that forces buffered rows out to disk immediately | flush() | f.flush() | Time and durability |
| 12 | Why flush after every row? | so a Ctrl-C does not lose the buffered data | so data is not lost on exit | Time and durability |
| 13 | Write the expression that creates a CSV reader for file f | csv.reader(f) |  | Rate and reading back |
| 14 | Call that skips the header row of a reader | next(reader) |  | Rate and reading back |
| 15 | What type is every value read out of a CSV? | str | string, text | Rate and reading back |
| 16 | Which device decides the sample rate in a serial logger? | the Arduino sketch | the sketch, the Arduino | Rate and reading back |
| 17 | Error when the CSV is open in Excel and Python tries to write | PermissionError |  | Writing rows |
| 18 | Simplest way to stop two runs overwriting each other | put a timestamp in the filename | timestamped filename | Writing rows |


---


## Deck: Bridge 3 — Matplotlib


Pyplot basics, labelling, saving, and the mistakes that produce a blank figure.


*18 cards*


| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Write the conventional matplotlib import line | import matplotlib.pyplot as plt |  | A first plot |
| 2 | Write the call that draws a line of y against x | plt.plot(x, y) |  | Choosing the right picture |
| 3 | Write the call that draws unconnected points | plt.scatter(x, y) |  | Choosing the right picture |
| 4 | Write the call that draws a histogram of data | plt.hist(data) |  | Choosing the right picture |
| 5 | Function that opens the plot window | plt.show() | show() | A first plot |
| 6 | Function that writes the figure to an image file | plt.savefig("name.png") | plt.savefig(), savefig | Saving |
| 7 | Do you call savefig before or after show? | before |  | Saving |
| 8 | What does a savefig called after show produce? | a blank image | an empty file, nothing | Saving |
| 9 | Write the call that labels the x axis Time in seconds | plt.xlabel("Time (s)") |  | A first plot |
| 10 | What must every axis label include? | the unit | units | A first plot |
| 11 | Function that draws the key for named lines | plt.legend() | legend() | Choosing the right picture |
| 12 | Argument that names a line so the legend can show it | label |  | Choosing the right picture |
| 13 | Write the expression converting ADC counts to volts on a 5 V 10-bit board | counts * 5.0 / 1023 |  | Real data |
| 14 | Function that forces the y axis range | plt.ylim(0, 5) | ylim() | Choosing the right picture |
| 15 | Error text when x and y are different lengths | x and y must have same first dimension |  | Scope and wrap-up |
| 16 | What does plt.show() do to the rest of your script? | blocks until the window is closed | it blocks | A first plot |
| 17 | savefig argument that controls image resolution | dpi |  | Saving |
| 18 | savefig argument that stops labels being clipped | bbox_inches="tight" | bbox_inches | Saving |


---


## Deck: Bridge 4 — Measurement Stats


Mean, spread, standard error, the resolution floor, and what averaging cannot fix.


*20 cards*


| # | Front | Back | Also accepted | Module |
| --- | ------- | ------ | --------------- | --- |
| 1 | Standard library module holding mean and stdev | statistics |  | Mean and spread |
| 2 | Write the call that gives the mean of data | statistics.mean(data) | mean(data) | Mean and spread |
| 3 | Write the call that gives the sample standard deviation of data | statistics.stdev(data) | stdev(data) | Mean and spread |
| 4 | Which function gives the population standard deviation? | statistics.pstdev() | pstdev | Mean and spread |
| 5 | Which standard deviation function fits a set of measurements? | stdev | statistics.stdev, sample | Mean and spread |
| 6 | What does the standard deviation of your readings represent? | the noise in the measurement | the spread, the scatter | Mean and spread |
| 7 | Formula for the standard error of the mean | $s / sqrt(N)$ | SEM = s/sqrt(N) | What averaging buys |
| 8 | Averaging 100 readings instead of 10 improves the mean by roughly what factor? | about 3 | 3.16, sqrt(10) | What averaging buys |
| 9 | Which kind of error does averaging remove? | random error | random noise | The limits |
| 10 | Which kind of error does averaging NOT remove? | systematic error | offset, bias, gain error | The limits |
| 11 | What fixes a systematic offset? | calibration | measuring the real reference | The limits |
| 12 | Size of 1 LSB on a 10-bit ADC with a 5 V reference | about 4.9 mV | 4.9mV, 5/1023 | The limits |
| 13 | What does a standard deviation below 1 count tell you? | you have hit the ADC resolution floor | resolution floor, quantisation limit | The limits |
| 14 | Roughly what share of readings fall within one standard deviation? | 68% | 68 | Mean and spread |
| 15 | Roughly what share of readings fall within two standard deviations? | 95% | 95 | Mean and spread |
| 16 | Statistic that survives a single wild outlier | the median | median | Outliers and shape |
| 17 | Exception from statistics.stdev on a one-item list | StatisticsError |  | Mean and spread |
| 18 | What are you measuring if the light drifts while you sample? | the drift, not the sensor noise | the drift | Sampling honestly |
| 19 | Histogram with two separate peaks suggests what? | the reading is flipping between two states | a loose connection, two states | Outliers and shape |
| 20 | Honest way to report a measurement | a centre value and a spread | mean plus or minus, value and uncertainty | Mean and spread |
