# Study Material — Circuit Design (lessons 3 to 5: Fusion Electronics)

Fusion 1 to 3 carry one small board from schematic to a soldered, working
board. Module maps and questions are in structure_design.md. See AUTHORING.md.

Fusion's menus move between releases. Every tool used here is also a command
you can type, inherited from EAGLE, and those names have stayed put, so the
lessons give the command name and describe the menu only loosely.


# PART 1 — LESSONS


---


## Design 3 — Fusion: Schematic & Parts

*Lesson version 1*

!! FULL LESSON. Covers what Fusion Electronics is and the limits of Fusion for Personal Use, the command line, how one design's schematic, board and 3D model stay linked, parts as a symbol plus a footprint, finding parts and choosing footprints, drawing nets with supply symbols and names, part names and values, the electrical rule check, and a worked schematic for a button-and-LED board that the next two lessons lay out and order. Pairs with the "Fusion 1" deck. Budget about 2 hours. Assumes Electricity 1; LTspice 1 and 2 help but are not required.

A breadboard is the right place to try an idea, and the wrong place to leave one: wires work loose, and nobody else can follow what you built. A printed circuit board (PCB) is how a project becomes something solid. Autodesk Fusion has an electronics workspace, grown out of the older EAGLE program, where you draw the schematic, lay out the board, check it in 3D against your enclosure, and export the files a factory needs.

These three lessons carry one small board all the way: a button and an LED on a board that connects to an Arduino with jumper wires. It is deliberately simple, so every step stays visible. A board for your own project is the same steps with more parts.

## 1. Fusion Electronics and its limits

Fusion is free for personal, non-commercial projects (Autodesk calls it **Fusion for Personal Use**). At the time of writing, its electronics limits are:

- 2 schematic sheets
- 2 signal layers (top and bottom copper)
- 80 cm² of board area: 100 × 80 mm, for example

That covers nearly every first project, and these lessons stay inside it. Autodesk changes the terms from time to time, so check its comparison page before you start something big.

### The command line

Every tool on the toolbar is also a command you can type into the electronics command line, inherited from EAGLE: `ADD` places a part, `NET` draws a connection, `ERC` checks the schematic. Commands are not case sensitive. Tutorials written for EAGLE still mostly apply, because the command names are the same. When a menu has moved, the command still works, and Fusion's help lists them all.

## 2. One design, three views

An electronics design in Fusion holds three linked documents:

- **The schematic**: what connects to what.
- **The 2D PCB**: where the parts and copper go.
- **The 3D PCB**: the board as a solid model, to fit inside an enclosure.

They stay in step. Add a part or a connection in the schematic and it appears on the board, waiting to be placed and routed. So make connection changes in the schematic and let the board follow; that way the two can never disagree.

Start with a new electronics design from the File menu, then create a schematic inside it.

## 3. Parts: symbol and footprint

A library part is two drawings joined together:

- **The symbol** is what appears in the schematic: the zigzag of a resistor, the triangle of a diode.
- **The footprint** is the copper pads and holes on the board. EAGLE called it a **package**, a word you will still meet in older libraries and tutorials.

The **component** (EAGLE's **device**) joins them, mapping each pin of the symbol to a pad of the footprint, and usually adds a 3D model of the part. One resistor symbol can come with a dozen footprints: through-hole pads 10.16 mm (0.4 in) apart for a quarter-watt resistor, or a pair of tiny surface-mount pads.

!! The footprint is the decision that matters. The schematic only has to make sense to you; the footprint is what the factory makes, and if it is wrong, the real part does not fit.

For a first board, choose **through-hole** parts: their leads go through holes in the board, so they are easy to solder by hand and easy to replace.

## 4. Finding and placing parts

Use `ADD` (the toolbar's place-component button) and search: "resistor", "LED", "pin header", "tactile switch". When a part offers several footprints, choose by the real part in your hand, using the dimensions in its datasheet (Bench 1): the spacing of the pins, called the **pitch**, the hole size and the body size.

@@@
part                     footprint to look for
quarter-watt resistor    through-hole, 10.16 mm (0.4 in) pitch
5 mm LED                 through-hole, 2.54 mm pitch; the flat on the rim marks the cathode
pin header               one row, 2.54 mm (0.1 in) pitch, as many pins as you need
6 mm tactile button      four pins, about 6.5 × 4.5 mm apart
ceramic capacitor        through-hole, 2.54 or 5.08 mm pitch
@@@

If a part is not in Fusion's libraries, its maker or a parts site such as SnapMagic or Ultra Librarian usually offers a free download for Fusion or EAGLE. Check a downloaded footprint against the datasheet before you trust it.

Keep the schematic readable, because you will debug from it: signals flowing left to right, the supply at the top, ground at the bottom. `MOVE` and `ROTATE` (or the right-click menu) arrange parts.

## 5. Nets, supply symbols and names

A connection in a schematic is a **net**, drawn with `NET`. Fusion also has plain line tools for drawing frames and notes; those lines look similar but connect nothing, and the ERC will report the pins as unconnected.

- A net that ends on another net gets a **junction dot**. Nets that cross without a dot are not connected, just as in LTspice.
- **Supply symbols** (GND, +5V, VCC; search the libraries for those names) connect by name: every GND symbol on the schematic is the same net, so you never draw a wire from one ground to another.
- **Name the nets you care about** with `NAME`, such as LED and BTN, and show the name with `LABEL`. Two nets with the same name are the same net, so you can join distant parts without a wire across the page.

## 6. Names and values

Every part has a **name** (R1, D1, S1, J1) and a **value** (220, red, 10k). Set them with `NAME` and `VALUE`, or in the part's properties. The name prints on the board next to the part, which is how you find it with a soldering iron in your hand; the value goes into the bill of materials, the shopping list.

## 7. The electrical rule check

`ERC` checks the schematic for mistakes a drawing can hide:

- pins left unconnected
- nets with only one pin, which usually means a net that stops just short of a pin
- outputs wired together
- power pins with no supply
- parts placed on top of each other

**Errors** must be fixed. **Warnings** must be read, then either fixed or, if you understand them and they do not matter, approved, so that they stop coming back. A schematic with a clean ERC can still be the wrong circuit; the ERC only proves it is consistently drawn.

!! When the ERC reports a net with only one pin, move the part a little. If the net does not follow it, the net was never attached.

## 8. Worked example: the button-and-LED board

The board connects to an Arduino through a four-pin header: power, ground, one output pin for the LED and one input pin for the button.

@@@
J1   1×4 pin header     pin 1: 5V    pin 2: GND    pin 3: LED    pin 4: BTN
R1   220                from LED (J1 pin 3) to D1's anode
D1   5 mm red LED       cathode to GND
R2   10k                from BTN to 5V: the pull-up
S1   tactile button     from BTN to GND
@@@

Check the numbers before drawing anything (Electricity 1):

@@@
LED current   = (5 - 2.0) / 220 ≈ 14 mA     comfortable for an Arduino pin
pull-up       = 5 / 10k = 0.5 mA when the button is pressed
@@@

With R2 fitted, BTN reads HIGH when the button is released and LOW when pressed, with plain `pinMode(pin, INPUT)`. With `INPUT_PULLUP` (C++ 7) you could leave R2 out, but keeping it makes the board work with any microcontroller.

Steps:

1. `ADD` the five parts, each with a through-hole footprint from the table in section 4.
2. Add a GND symbol and a +5V symbol, and connect J1 pins 1 and 2 to them.
3. Draw the nets with `NET`, and connect D1's cathode and S1 to GND symbols of their own.
4. `NAME` the nets LED and BTN, and label them.
5. Set every part's value.
6. Run `ERC` and fix or approve everything it reports.

## 9. Common mistakes

- **A net that stops short of a pin.** It looks connected on screen. The ERC reports a net with only one pin, or an unconnected pin.
- **A drawn line instead of a net.** Same look, no connection. Redraw it with `NET`.
- **A wrong footprint behind a right symbol.** The schematic looks perfect and the button does not fit the board. Check every footprint before layout; Fusion 3 adds a paper test.
- **Two grounds that are not one.** GND and AGND, or GND and 0V, are different nets. Use one ground symbol everywhere unless you mean to keep them apart.
- **A header nobody can read.** Decide now what each pin carries, and Fusion 2 prints it next to the pins.

## 10. Practice

1. What two drawings make up a library part, and what joins them?
2. Why does the footprint matter more than the symbol?
3. Two GND symbols sit on opposite sides of the schematic with no wire between them. Are they connected?
4. What is the difference between fixing an ERC warning and approving it?
5. The ERC reports a net with only one pin. What usually happened, and how do you check?
6. What are the electronics limits of Fusion for Personal Use?
7. What is the pitch of a standard pin header, in millimetres and inches?
8. What would the LED current on the worked board be with R1 = 330 Ω?

## 11. Answers

1. A symbol and a footprint (EAGLE's package), joined by the component (EAGLE's device), which maps each symbol pin to a pad.
2. The footprint is what the factory makes. If it is wrong, the real part does not fit the board.
3. Yes. Supply symbols connect by name, so every GND symbol is one net.
4. Fixing removes the problem. Approving records that you have read the warning and accept it, so it stops reappearing.
5. A net stopped just short of a pin. Move the part: if the net does not follow, it was never attached.
6. 2 schematic sheets, 2 signal layers and 80 cm² of board area, at the time of writing.
7. 2.54 mm, which is 0.1 in.
8. (5 − 2.0) / 330 ≈ 9 mA.

## 12. Before moving on

[] I can start an electronics design and add a schematic to it
[] I know a part is a symbol plus a footprint, and I choose the footprint from the real part
[] I can find parts with ADD and pick through-hole footprints for a first board
[] I draw connections with NET and use supply symbols for power and ground
[] I name nets and set every part's name and value
[] I run ERC and fix or approve everything it reports
[] I have drawn the button-and-LED schematic with a clean ERC

## 13. Programs to build

++ Draw the button-and-LED schematic from section 8 and get a clean ERC.
++ Add a second LED with its own resistor on a fifth header pin, and check the ERC again.
++ Move each part a little after drawing its nets, to prove every net is attached.
++ Find a part for your own project that is not in Fusion's libraries, download its symbol and footprint, and compare the footprint's pad spacing with the datasheet.
++ Draw the schematic of a breadboard circuit you have already built, with every part's footprint chosen from the part itself.


---


## Design 4 — Fusion: Board Layout & Routing

*Lesson version 1*

!! FULL LESSON. Covers the board view and its layers, the board outline and mounting holes, placing parts before routing, the grid, trace widths for signals and power, clearances, routing on two layers with vias, a ground pour, silkscreen labels, the design rule check with your fab's rules, checking the fit in 3D, and laying out the button-and-LED board. Pairs with the "Fusion 2" deck. Budget about 2.5 hours. Do Fusion 1 first.

The schematic says what connects. The layout decides where everything goes and how the copper gets there. Most of a good layout is placement: put the parts in the right places and the routing almost draws itself.

## 1. From schematic to board

Switch from the schematic to the 2D PCB (the toolbar has a button for it). The parts appear in a heap beside the board, joined by thin straight lines called **airwires**: connections from the schematic that are not copper yet. Together they are the **ratsnest**. Your job is to turn every airwire into copper.

The board is drawn on numbered layers, inherited from EAGLE. You only draw on a few:

@@@
1    Top          copper on the top side
16   Bottom       copper on the bottom side
20   Dimension    the board outline
21   tPlace       top silkscreen: part outlines and your labels
25   tNames       part names, such as R1
29   tStop        top solder mask openings (the footprints draw these)
@@@

## 2. The outline and the holes

The board's shape is a closed outline on layer 20, **Dimension**. It must be one closed shape: a gap too small to see makes the 3D model and the manufacturing outputs get the board's edge wrong.

- **Size it to fit your enclosure**, and keep it under the 80 cm² personal limit.
- **Mounting holes** take screws: an M3 screw needs a 3.2 mm hole. `HOLE` places one. Keep copper and parts well clear of them, so a screw head cannot short anything.
- **Keep copper about 0.5 mm from the edge**, because the factory cuts the outline with a milling bit, which can wander slightly.

## 3. Placing parts

Place everything before you route anything. In order:

1. **What the outside world fixes.** Connectors at the edge where the cable arrives, buttons and LEDs where the enclosure has holes for them, mounting holes in the corners.
2. **Everything else near what it connects to.** Follow the airwires: short, uncrossed airwires mean easy routing. Run `RATSNEST` after moving parts, and Fusion redraws each airwire along the shortest path.
3. **Decoupling capacitors right against the power pins** of the chip they serve, a few millimetres away at most (Electricity 2).
4. **Everything on the top side** for a hand-soldered board.
5. **Room for your soldering iron**: a millimetre or two between parts.

Place through-hole parts on a 1.27 mm (0.05 in) grid, set with `GRID`, so their pins line up with headers and with each other.

## 4. Traces: width and clearance

A **trace** is a strip of copper. Two numbers decide whether it works and whether the factory can make it:

- **Width**: how much current it can carry without getting hot.
- **Clearance**: the gap to the nearest other copper.

For signals, **0.25 mm (10 mil) for both** is a safe default: every common fab can make it, and it is easy to solder near. Wider is better when there is room.

For power, the width depends on the current. The IPC-2221 standard gives, for standard 1 oz copper on an outside layer and a 10 °C temperature rise:

@@@
current    minimum width
1 A        0.30 mm
2 A        0.78 mm
3 A        1.37 mm
@@@

Below about half an amp, the 0.25 mm signal width is already enough. Make power and ground traces 0.5 mm or wider anyway: it costs nothing and drops less voltage. For other currents, search for an IPC-2221 trace width calculator.

!! Check your fab's capabilities page for its minimum trace, clearance and drill sizes. A trace narrower than the minimum is grounds for the factory to reject the order.

## 5. Routing

`ROUTE` turns an airwire into copper: click one end of an airwire and draw the trace; Fusion keeps track of where it has to go. Route power first, then signals.

On a two-layer board you have the top (layer 1) and the bottom (layer 16). Change layer partway through a trace and Fusion drops a **via**, a plated hole that carries the connection to the other side. A via with a 0.4 mm drill and a 0.8 mm pad suits any fab.

Habits that keep a board tidy and easy to fix:

- Use 45° bends rather than right angles.
- Keep traces short and direct, and do not squeeze them between the pins of a part unless there is plenty of room.
- On a crowded two-layer board, run the top traces mostly in one direction and the bottom traces mostly at right angles to them.
- `RIPUP` turns a trace back into an airwire when you want another try.

Fusion has an autorouter. It is fine for seeing whether a placement can be routed at all, but route small boards by hand, and always inspect what it did.

## 6. The ground pour

A **ground pour** is a large area of copper, usually on the bottom layer, connected to GND. It fills the empty space and connects every ground pad without a single routed trace, and it gives every signal a short path back to ground.

1. Draw a `POLYGON` on the Bottom layer around the board, just inside the outline.
2. `NAME` it GND, so it belongs to the ground net.
3. Run `RATSNEST`, which calculates the pour: it fills around every trace and pad with a clearance gap, and connects to the GND pads.

Fusion joins pads to the pour through thin spokes called **thermals**, so the pour does not soak up all the heat when you solder them. Leave them on. Re-run `RATSNEST` after any change, so the pour is recalculated before the next check.

## 7. Silkscreen

The **silkscreen** is the printed white layer. On your own board, it is your documentation:

- **Label every connector pin**: 5V, GND, LED, BTN. This is the most useful text on the board.
- **Mark polarity**: the LED's flat side, a diode's band, a capacitor's + or −. Good footprints already draw these.
- **Name, version and date**, such as `BUTTON BOARD v1 2026-11`, so you can tell boards apart after you change the design.

Use `TEXT` on layer 21, **tPlace**, at least 1 mm high so it can be read. Never put text over a pad: the factory clips it, and ink on a pad stops solder from sticking. Leave values off a hand-soldered board; the bill of materials has them.

## 8. The design rule check

`DRC` checks the layout against a set of manufacturing rules: trace widths, clearances, drill sizes, the copper ring around each hole, and copper too close to the edge.

The rules must be your fab's rules. Many fabs publish a design rules file for EAGLE and Fusion, ending in .dru, which loads from the DRC's rules dialog. Otherwise, copy the fab's minimums from its capabilities page into the rules by hand. Then run `DRC` and fix every error it marks on the board.

!! The DRC does not check that everything is routed. Run `RATSNEST` and read the status: no airwires may be left.

A clean DRC with the fab's rules means the factory can make the board. It says nothing about whether the circuit works; the schematic and the ERC take care of that.

## 9. Checking the fit in 3D

**Push to 3D PCB** turns the board into a solid model with its parts on it. Put it inside your enclosure's model and check: does the header reach the opening, does the button poke through the lid, do the mounting holes line up with the posts? Most library parts come with 3D models; one that shows as a plain box, or not at all, needs its height checked against the datasheet.

## 10. Worked example: laying out the button-and-LED board

1. Draw a 40 × 30 mm outline on Dimension, and put 3.2 mm holes in two opposite corners, 4 mm in from the edges.
2. Put J1 on the left edge, pin 1 at the top. Put S1 and D1 on the right, where a finger and an eye will find them, R1 beside D1 and R2 beside S1.
3. Run `RATSNEST` and adjust until no airwires cross.
4. Route 5V, LED and BTN on the top layer with 0.4 mm traces. There is room, so there is no need for anything thinner.
5. Pour GND on the bottom, name it GND, and run `RATSNEST`: every ground pad joins the pour.
6. Label J1's pins, and add `BUTTON BOARD v1` and the date in the free space.
7. Load your fab's rules, run `DRC` until it is clean, and run `RATSNEST` until no airwires are left.
8. Push to 3D PCB and look at it from every side.

The whole board is 12 cm², less than a sixth of the personal limit.

## 11. Common mistakes

- **An outline with a gap.** The 3D model and the manufacturing outputs come out wrong. Draw it as one closed shape.
- **Routing before placing.** Every later move means ripping up traces. Place everything, then route.
- **Copper hard against the edge.** The router bit can cut it or leave it exposed. Keep 0.5 mm.
- **A stale pour.** After moving a trace, the old fill is still there until `RATSNEST` recalculates it, and the DRC checks what is there.
- **Text over pads.** It gets clipped and blocks solder.
- **Trusting the 2D view for fit.** Check heights and openings in 3D before ordering.

## 12. Practice

1. Which layer holds the board outline, and why must it be one closed shape?
2. What does an airwire tell you?
3. Why place every part before routing any trace?
4. What minimum width does a 2 A trace need on standard 1 oz outer copper, for a 10 °C rise?
5. A trace carries 20 mA to an LED. What width should it be, and why not narrower?
6. How do you make a ground pour in Fusion?
7. What does the DRC not check, and how do you check it instead?
8. What hole does an M3 mounting screw need?
9. Why is Push to 3D PCB worth a minute before ordering?

## 13. Answers

1. Layer 20, Dimension. A gap makes the 3D model and the manufacturing outputs get the board's edge wrong.
2. A connection in the schematic that is not copper yet.
3. Placement decides how easy routing is, and moving parts after routing means ripping up traces.
4. About 0.78 mm.
5. The 0.25 mm default, or wider if there is room. Narrower gains nothing and gets close to the fab's minimum.
6. Draw a POLYGON on the Bottom layer around the board, NAME it GND, and run RATSNEST.
7. That everything is routed. Run RATSNEST and check that no airwires are left.
8. 3.2 mm.
9. It shows whether connectors, buttons and holes line up with the enclosure, which a flat drawing hides.

## 14. Before moving on

[] I can draw a closed board outline on Dimension and place mounting holes
[] I place every part, following the airwires, before routing
[] I use 0.25 mm traces and clearance for signals, and size power traces from the current
[] I can route on two layers and know when Fusion places a via
[] I can make a ground pour and recalculate it with RATSNEST
[] I label connector pins, polarity, the board's name and its version on the silkscreen
[] I run DRC with my fab's rules, and RATSNEST until no airwires are left
[] I check the fit in 3D before ordering

## 15. Programs to build

++ Lay out the button-and-LED board from section 10, with a clean DRC and no airwires left.
++ Lay the same board out again at 30 × 20 mm, and write down what got harder.
++ Route one board with the autorouter and one by hand, and compare the two.
++ Load the design rules file published by the fab you plan to use, and see whether your layout still passes.
++ Lay out the board for your own project, with its connectors placed to match your enclosure.


---


## Design 5 — Fusion: Ordering Your First PCB

*Lesson version 1*

!! FULL LESSON. Covers the checks before export, the 1:1 paper test for footprints, the files a factory needs, exporting Gerber and drill files from Fusion, checking them in a viewer, choosing order options, optional assembly and the files it needs, soldering a through-hole board in the right order, a safe first power-up and test, and keeping a revision log. Pairs with the "Fusion 3" deck. Budget about 1.5 hours, plus the wait for the boards. Do Fusion 2 first.

Ordering a board is cheap and slow: the money is small, but a mistake costs a week or more of waiting. So everything in this lesson is about finding mistakes before you press order, and about bringing the board up safely when it arrives.

## 1. Checks before you export

Every one of these, every time:

[] The ERC is clean, or every warning is understood and approved
[] The DRC is clean with the fab's rules
[] `RATSNEST` reports no airwires left
[] The outline is one closed shape on Dimension
[] Every connector pin is labelled, and polarity is marked
[] The board's name, version and date are on the silkscreen
[] The 3D check shows the board fits its enclosure
[] The 1:1 paper test passes

## 2. The 1:1 paper test

Print the board at exactly 100% scale, with any "fit to page" option turned off; printing the 2D PCB to a PDF and printing that also works. Measure the outline with a ruler to prove the scale. Then push the real parts' leads through the paper at each footprint.

If the leads do not line up with the pads, the footprint is wrong. Finding that on paper costs one sheet; finding it on the boards costs the order and another week.

## 3. What a factory needs

A PCB factory, a **fab**, does not read Fusion files. It needs one file per manufacturing layer, in the **Gerber** format, plus a drill file:

@@@
top copper and bottom copper     the traces, pads and pours
top and bottom solder mask       where the mask is opened over pads
top silkscreen                   the printed labels (bottom too, if used)
board outline                    where the board is cut
NC drill (Excellon)              every hole: position and size
@@@

Fusion can also export ODB++, a single-package format some fabs accept. Gerber is the safe default; every fab takes it.

## 4. Exporting from Fusion

The 2D PCB's manufacturing tools export everything at once. In recent versions, the export is called **Export Gerber, NC Drill, Assembly and Drawing Outputs**, and it produces a ZIP file containing every layer. Older versions and older tutorials use the **CAM Processor** with a job file supplied by the fab. If the menu has moved, search Fusion's help for "export Gerber".

The default settings suit most fabs. Upload the ZIP as it is; do not unzip and rename the files.

## 5. Checking the files

The Gerbers are what gets made, not the design. Look at them before ordering. Most fabs render an uploaded ZIP as a picture of both sides of the board, and free Gerber viewers do the same. Check:

- every layer is present: both coppers, both masks, the silkscreen, the outline and the drills
- the holes line up with the pads
- the outline measures what you designed
- the silkscreen is readable and clear of the pads
- the ground pour is there, with a gap around everything that is not ground

!! If it is not in the Gerbers, it will not be on the board, however it looked in Fusion.

## 6. Choosing order options

For a first board the defaults are right:

@@@
layers           2
thickness        1.6 mm
copper weight    1 oz (35 µm)
surface finish   HASL, lead-free if you prefer
solder mask      any colour; green is usually the cheapest and fastest
quantity         the minimum the fab allows, often 5
@@@

Everything else on the order form, such as impedance control, gold edge connectors or tighter tolerances, costs more, and personal projects do not need it. Small two-layer boards are inexpensive at the big fabs, but shipping and import charges can cost more than the boards themselves, so compare the total, not the board price.

## 7. Assembly, if you want it

Many fabs will also solder the parts on, which is called **PCB assembly**. It is mainly for surface-mount parts too small to solder comfortably by hand. It needs two more files:

- **A BOM** (bill of materials): each part's value, footprint and an orderable part number.
- **A CPL** (component placement list, also called a centroid or pick-and-place file): each part's position and rotation on the board.

Each fab wants its own format. For JLCPCB, Fusion needs a third-party script (a ULP) or some editing in a spreadsheet to produce them. For a first, through-hole board, skip assembly and solder it yourself.

## 8. Soldering a through-hole board

Solder the lowest parts first, so each part is held flat against the board when you turn it over:

1. resistors
2. diodes and LEDs, checking polarity
3. the button
4. headers and anything else tall

**Polarity**: an LED's long lead is the anode, and the flat on its rim marks the cathode, matching the flat drawn on the footprint. A diode's band and an electrolytic capacitor's stripe both mark the end that goes towards the lower voltage: the cathode, and the negative lead.

**A good joint**: heat the pad and the lead together for a second or two, feed solder into the joint (not onto the iron), take the solder away, then the iron. A good joint is a shiny cone that wets both the pad and the lead. Trim the leads afterwards, holding the cut end, because it flies.

Wear eye protection, work with ventilation for the flux fumes, and wash your hands after handling leaded solder.

## 9. The first power-up

1. **Look** at every joint under good light for solder bridges between pads.
2. **Test for a short** with the meter's continuity or resistance mode between 5V and GND, before anything is connected. It should not beep. A short here would trip the Arduino's USB fuse or, on a bench supply, run straight into the current limit.
3. **Power it gently.** Use a bench supply with the current limit set low, such as 50 mA, or the Arduino's 5 V pin, powered from USB.
4. **Measure** 5 V at the board's header.
5. **Test each function** with a small sketch (C++ 7): blink the LED pin, then print the button pin's state to Serial and press it.

If something does not work, go back to the schematic, measure each net in turn, and compare what you measure with what it should be (Bench 1).

## 10. Revisions

A first board often needs a fix: a cut trace, a bodge wire, a part turned round. Keep a revision log next to the design files: each problem, its fix on this board, and the change for the next version. Bump the version on the silkscreen for the next order, so the boards can never be confused.

Never edit the Gerbers to fix something. Change the design and export again, so the design stays the true record of the board.

## 11. Common mistakes

- **Ordering without the paper test.** The most common first-board failure is a footprint for a slightly different part.
- **A missing layer**, usually the outline or the drill file. Check the viewer before paying.
- **Silkscreen text too small** to read, or printed over pads.
- **Soldering the tall parts first**, so the short ones fall out when you turn the board over.
- **Powering up without the short test.**
- **No version number**, and then two boards nobody can tell apart.

## 12. Practice

1. What does the 1:1 paper test catch, and how do you prove the print is at scale?
2. Which files does a fab need for a two-layer board?
3. Why check the Gerbers in a viewer when the design looked right in Fusion?
4. What thickness and copper weight should a first board use?
5. What two files does PCB assembly need, and what is in each?
6. In what order do you solder a resistor, a pin header and a button, and why?
7. What do you test before powering a new board for the first time, and with what?
8. Why change the design instead of editing the Gerbers?

## 13. Answers

1. A footprint that does not match the real part. Measure the printed outline with a ruler.
2. Gerbers for top and bottom copper, top and bottom solder mask, the silkscreen and the board outline, plus an NC drill file.
3. The Gerbers are what gets made. A missing layer or a wrong outline only shows up in them.
4. 1.6 mm and 1 oz copper.
5. A BOM with each part's value, footprint and part number, and a CPL with each part's position and rotation.
6. The resistor, then the button, then the header: lowest first, so each part is held flat when the board is turned over.
7. That there is no short between 5V and GND, using a multimeter's continuity or resistance mode.
8. So the design stays the true record of the board, and the next export does not lose the fix.

## 14. Before moving on

[] I run every check in section 1 before exporting
[] I print the board at 1:1 and test every footprint with the real part
[] I can export Gerber and drill files from Fusion as a ZIP
[] I check every layer in a Gerber viewer before ordering
[] I can choose sensible order options and compare the total cost
[] I know what PCB assembly needs, and when a first board can skip it
[] I solder lowest parts first and check polarity
[] I test for shorts before the first power-up, and power up with a current limit
[] I keep a revision log and change the design, not the Gerbers

## 15. Programs to build

++ Run the paper test on the button-and-LED board with your real parts, and fix any footprint that fails.
++ Export the button-and-LED board, check every layer in a Gerber viewer, and get a quote from two fabs, comparing the totals with shipping.
++ Order the board, solder it in the right order, test for shorts, and run a sketch that lights the LED while the button is pressed.
++ Start a revision log for the board and write down at least one improvement for version 2.
++ Take your own project from breadboard to ordered PCB: schematic, ERC, layout, DRC, 3D check, paper test, Gerbers.


# PART 2 — FLASHCARDS


Format: each deck lists `Front`, `Back`, `Also accepted` and `Module`.
Decks map one-to-one onto the lessons above.


---


## Deck: Design 3 — Fusion schematic & parts

The personal-use limits, parts and footprints, nets and supply symbols, names, values and the ERC.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| How many schematic sheets does Fusion for Personal Use allow? | 2 | two | Fusion Electronics |
| Board area limit of Fusion for Personal Use | 80 cm² | 80 cm2, 80 square centimetres, 80 square centimeters, 80 | Fusion Electronics |
| Program whose commands the Fusion electronics command line uses | EAGLE | Eagle | Fusion Electronics |
| What are the three linked documents of a Fusion electronics design? | A schematic, a 2D PCB and a 3D PCB |  | Fusion Electronics |
| Where should you make connection changes? | In the schematic | the schematic, schematic | Fusion Electronics |
| EAGLE's older name for a footprint | Package | a package | Parts and footprints |
| What joins a part's symbol to its footprint in Fusion? | The component | component, a component, device, the device | Parts and footprints |
| Why does the footprint matter more than the symbol? | The factory makes the footprint; a wrong one means the part does not fit |  | Parts and footprints |
| Kind of part to choose for a first hand-soldered board | Through-hole | through hole, THT | Parts and footprints |
| Command that places a part | ADD | add | Parts and footprints |
| Pitch of a standard pin header | 2.54 mm | 2.54mm, 0.1 in, 0.1 inch, 2.54 | Parts and footprints |
| Pin spacing of a quarter-watt resistor footprint | 10.16 mm | 10.16mm, 0.4 in, 0.4 inch, 10.16 | Parts and footprints |
| Command that draws a connection in the schematic | NET | net | Nets and supply symbols |
| Two GND symbols with no wire between them: connected? | Yes | yes | Nets and supply symbols |
| Two nets given the same name: connected? | Yes | yes | Nets and supply symbols |
| Command that checks the schematic for drawing mistakes | ERC | erc, electrical rule check | Names, values and the ERC |
| What does an ERC net with only one pin usually mean? | A net stopped just short of a pin, so it was never attached |  | Names, values and the ERC |
| What can you do with an ERC warning you understand and accept? | Approve it | approve | Names, values and the ERC |
| LED current on the worked board: 5 V, a 2.0 V LED and 220 Ω | About 14 mA | 14 mA, 14mA, 14, 13.6 mA | Worked board |
| On the worked board, what does BTN read while the button is pressed? | LOW | low, 0 | Worked board |
| Why keep R2 on the worked board when INPUT_PULLUP exists? | So the board works with any microcontroller |  | Worked board |


---


## Deck: Design 4 — Fusion layout & routing

Layers, outlines and holes, placement, trace widths, routing, pours, silkscreen, DRC and 3D.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| Thin straight line joining pads that are not yet connected by copper | Airwire | an airwire, air wire, airwires | The board and its outline |
| Layer that holds the board outline | Dimension, layer 20 | dimension, 20, layer 20 | The board and its outline |
| What happens if the board outline has a small gap? | The 3D model and manufacturing outputs get the board's edge wrong |  | The board and its outline |
| Hole size for an M3 mounting screw | 3.2 mm | 3.2mm, 3.2 | The board and its outline |
| Copper clearance to keep from the board edge | 0.5 mm | 0.5mm, 0.5 | The board and its outline |
| What do you do before routing any trace? | Place every part | place all parts, placement, place the parts | Placing parts |
| Command that redraws airwires along the shortest paths | RATSNEST | ratsnest | Placing parts |
| Where does a decoupling capacitor go? | Right against the power pins of its chip |  | Placing parts |
| Safe default trace width and clearance for signals | 0.25 mm | 0.25mm, 10 mil, 0.25 | Traces and routing |
| Minimum width for 1 A on 1 oz outer copper at a 10 °C rise | 0.30 mm | 0.3 mm, 0.3mm, 0.30mm, 0.3 | Traces and routing |
| Minimum width for 2 A on 1 oz outer copper at a 10 °C rise | 0.78 mm | 0.78mm, 0.8 mm, 0.78 | Traces and routing |
| Plated hole that carries a trace to the other layer | A via | via | Traces and routing |
| Command that turns a trace back into an airwire | RIPUP | ripup | Traces and routing |
| How do you make a ground pour? | Draw a POLYGON on Bottom, NAME it GND, and run RATSNEST |  | Ground pour and silkscreen |
| Thin spokes joining a pad to a copper pour | Thermals | thermal, thermal relief, thermal reliefs | Ground pour and silkscreen |
| Most useful text to put on the silkscreen | The connector pin labels | pin labels, connector pin labels | Ground pour and silkscreen |
| What does the DRC not check? | That everything is routed | unrouted airwires, unrouted connections, whether everything is routed, routing | DRC and 3D |
| File extension of an EAGLE or Fusion design rules file | .dru | dru | DRC and 3D |
| Command that turns the board into a solid model with its parts | Push to 3D PCB | push to 3d | DRC and 3D |
| Size of the worked button-and-LED board | 40 × 30 mm | 40 x 30 mm, 40x30 mm, 40 x 30, 40x30, 40 by 30 mm | Worked layout |
| Trace width used for 5V, LED and BTN on the worked board | 0.4 mm | 0.4mm, 0.4 | Worked layout |
| Which layer carries the worked board's ground pour? | The bottom | bottom, bottom layer, the bottom layer, layer 16 | Worked layout |


---


## Deck: Design 5 — Ordering your first PCB

Pre-export checks, the paper test, Gerbers and drill files, order options, assembly files, soldering and bring-up.

| Front | Back | Also accepted | Module |
|-------|------|---------------|--------|
| What does printing the board at 1:1 and pushing the real parts through the paper catch? | Footprints that do not match the real parts |  | Checks and the paper test |
| How do you prove a 1:1 print is at scale? | Measure the printed board outline with a ruler |  | Checks and the paper test |
| File format a fab needs for each board layer | Gerber | gerbers, RS-274X | Files for the fab |
| Format of the drill file | Excellon | NC drill, Excellon NC drill | Files for the fab |
| What does Fusion's Gerber export produce? | A ZIP file | ZIP, a zip, zip file | Files for the fab |
| Why check the Gerbers in a viewer? | They are what gets made; missing layers only show there |  | Files for the fab |
| Standard thickness for a first board | 1.6 mm | 1.6mm, 1.6 | Ordering |
| Standard copper weight for a first board | 1 oz | 1oz, 1 ounce, 35 µm, 35 um | Ordering |
| Usual minimum quantity for a PCB order | 5 | five | Ordering |
| File that lists each part's position and rotation for assembly | CPL | centroid, pick and place, pick-and-place, component placement list | Ordering |
| File that lists each part's value, footprint and part number | BOM | bill of materials | Ordering |
| What do you solder first on a through-hole board? | The lowest parts | lowest parts, resistors, the resistors | Soldering |
| Which LED lead is the anode? | The long one | long lead, the long lead, long | Soldering |
| What does a diode's band mark? | The cathode | cathode | Soldering |
| Test to run between 5V and GND before first power-up | Continuity, for a short | continuity, a short test, short test, resistance | Bring-up and revisions |
| Why power a new board from a current-limited supply the first time? | So a short draws only a little current instead of damaging parts |  | Bring-up and revisions |
| Why change the design instead of editing the Gerbers? | So the design stays the true record of the board |  | Bring-up and revisions |
