# Automatic Chess Board • 63.7-hour design plan

The [journal](JOURNAL.md) has **5 timed entries and 18 design entries awaiting actual times**. The [six remaining session outlines](#session-outlines) are below. Entries 01–05 have **9.5h logged**. The **54.2h** allocated to entries 06–29 are estimates. The dates below for those sessions are planning dates. The design notes were recorded on 28 December.

**Next up** · Bench-check the [ESP32 firmware](Firmware/README.md) for entry 19 with the actual switches and drivers. The design entries also have open checks, especially the PCB fit and the magnet clearance.

When you finish a session, move its outline from the planned section of JOURNAL.md to the actual date and replace the prompts with your observations and photo. Update both files in the same commit. Link the plan row to the journal heading, use the session date, record what changed and keep any unfinished checks visible. Update the totals and next task. Use each planned duration as the default estimate. When actual hours are confirmed, update the journal and mark the plan row as logged.

**24–26 December** · Check for dated sketches, notes or photos. If you worked on the board then, use the actual dates and time. If the idea came later, leave these days blank. Avoid counting a session twice.

Follow the [Fabricate journal format](https://fabricate.hackclub.com/docs/journaling). Once confirmed, replace each planned duration with the actual time spent. Save the image suggested for each session in `Images/Journal/NN/` using its two-digit number. Keep the underlying editable file too. For the journal, write what happened in your own words, include a real progress image and finish with `**Total time spent: Xh**`. Keep each entry under five hours. Update the header with the sum of actual times only.

## 01–04 · Concept and feasibility · 7.5h

- **01 · 27 Dec · 1.5h logged** — [Project concept and first sketch](JOURNAL.md#december-27-2026-01-project-concept-and-first-sketch) · Sketched the playing area, controls and capture trays. Add the underside view when the drive layout is settled.
- **02 · 27 Dec · 3h logged** — [Getting the knight past the pawns and choosing the hardware](JOURNAL.md#december-27-2026-02-getting-the-knight-past-the-pawns-and-choosing-the-hardware) · Sketched the knight route and calculated 5 mm clearance on each side. Try a pawn shifted 3 mm towards the route on a 50 mm grid.
- **03 · 28 Dec · 2h logged** — [Switching from the Pico to the ESP32](JOURNAL.md#december-28-2026-03-switching-from-the-pico-to-the-esp32) · Selected the 38-pin ESP32-WROOM-32 DevKit and sketched the motion system. Verify the pin map and USB serial connection before wiring.
- **04 · 28 Dec · 1h logged** — [Magnet pockets and the gap under the board](JOURNAL.md#december-28-2026-04-magnet-pockets-and-the-gap-under-the-board) · Sketched magnet pockets for all six pieces. Measure the full gap and test a pawn base across a sample surface.

## 05–12 · Mechanical CAD · 20h

- **05 · 28 Dec · 2h logged** — [Board dimensions and captured pieces](JOURNAL.md#december-28-2026-05-board-dimensions-and-captured-pieces) · Sketched a 400 mm grid inside a 600 × 600 × 100 mm enclosure. Check the outermost tray slots in Fusion 360.
- **06 · 31 Dec · 3h planned** — [Modelling the six pieces in Fusion 360](JOURNAL.md#december-28-2026-06-modelling-the-six-pieces-in-fusion-360) · **Progress recorded 28 Dec** · Model the six printable pieces in Fusion 360. Save a screenshot of the set and a section through the widest base showing the magnet pocket and any felt.
- **07 · 1 Jan · 2.5h planned** — [Sizing the frame](JOURNAL.md#december-28-2026-07-sizing-the-frame) · **Progress recorded 28 Dec** · Size the frame around the required travel. Save a dimensioned view showing mounting holes, corners and rail spacing.
- **08 · 2 Jan · 3h planned** — [Checking the carriage travel](JOURNAL.md#december-28-2026-08-checking-the-carriage-travel) · **Progress recorded 28 Dec** · Fit the rails, bridge and carriage. Show opposite travel limits and measure the distance to the first obstruction.
- **09 · 3 Jan · 3h planned** — [Following both CoreXY belts](JOURNAL.md#december-28-2026-09-following-both-corexy-belts) · **Progress recorded 28 Dec** · Trace both CoreXY belts in different colours. Capture the top view and a side view at the belt crossing. Check clamps and tensioner access.
- **10 · 4 Jan · 2h planned** — [Fitting the electromagnet](JOURNAL.md#december-28-2026-10-fitting-the-electromagnet) · **Progress recorded 28 Dec** · Fit the electromagnet and its cable. Show a section through the holder at the closest and furthest adjustment.
- **11 · 5 Jan · 1.5h planned** — [Finding a route into the tray](JOURNAL.md#december-28-2026-11-finding-a-route-into-the-tray) · **Progress recorded 28 Dec** · Can a captured piece reach the last free storage slot? Show a crowded position and the proposed route to that slot.
- **12 · 6 Jan · 3h planned** — [Closing the enclosure](JOURNAL.md#december-28-2026-12-closing-the-enclosure) · **Progress recorded 28 Dec** · Fit the enclosure, Pi 5 with cooler, ESP32, drivers, switches and connectors. Save a cover-off view and a closed view. Check USB access, ventilation and cable travel.

## 13–18 · Circuits and custom PCB · 13h

[Rev A KiCad prototypes](Electronics/README.md) · [Wiring and tile orientation](Electronics/Wiring.svg) · [Square map](Electronics/Squares.csv). Use these AI-generated files for design review. Record measurements, changes and actual time separately when working through the sessions.

- **13 · 7 Jan · 2h planned** — [Mapping the ESP32 connections](JOURNAL.md#december-28-2026-13-mapping-the-esp32-connections) · **Progress recorded 28 Dec** · Map every endpoint from the ESP32 to the drivers, switches, sensors and magnet control. Save the pin map and off-board wiring drawing with connector names.
- **14 · 8 Jan · 2.5h planned** — [Mapping the 64 squares](JOURNAL.md#december-28-2026-14-mapping-the-64-squares) · **Progress recorded 28 Dec** · Draw one 16-square sensor module and map its channels to board coordinates. Show the sensor orientation, multiplexer connections and how four modules cover all 64 squares.
- **15 · 9 Jan · 2h planned** — [Controlling the motors and magnet](JOURNAL.md#december-28-2026-15-controlling-the-motors-and-magnet) · **Progress recorded 28 Dec** · Check both TMC2209 modules and the magnet switch against their datasheets. Capture the motor connections, enable signals, MOSFET, flyback protection and default-off state.
- **16 · 10 Jan · 1.5h planned** — [Working out the power budget](JOURNAL.md#december-28-2026-16-working-out-the-power-budget) · **Progress recorded 28 Dec** · Account for the Pi supply, motor and magnet supply, logic levels and any LED load. Save the power diagram and annotated current budget. Flag unknown ratings.
- **17 · 11 Jan · 3.5h planned** — [Laying out the sensor PCB](JOURNAL.md#december-28-2026-17-laying-out-the-sensor-pcb) · **Progress recorded 28 Dec** · Place and route the sensor module. Save placement and finished copper views with dimensions. Overlay the squares and check connector clearance under the moving board mechanism.
- **18 · 12 Jan · 1.5h planned** — [Checking the KiCad files](JOURNAL.md#december-28-2026-18-checking-the-kicad-files) · **Progress recorded 28 Dec** · Run ERC and DRC. Save the results and a 3D view of the board in the assembly. Record any unresolved warnings and inspect the manufacturing exports.

## 19–24 · Firmware and software · 15h

[Controller source](Firmware/src/main.cpp) · [Desktop test results](Firmware/test/results.txt) · [USB console](Firmware/tools/console.py). Entries 19–21 have simulation evidence for pulse counts, sensor masks and communication faults. A physical move, capture recognition and a real Pi-to-ESP32 exchange still need verification. The scheduled hours remain estimates. [Pi software tests](Pi/results.txt) cover entries 20–24 with simulated board inputs, real Stockfish and a mocked USB exchange. The [application guide](Pi/README.md) lists the hardware checks still needed.

- **19 · 13 Jan · 3h planned** — [Homing and moving one square](#19-homing-and-moving-one-square) · Implement motion commands and homing. Capture a trace for a straight move and a diagonal, showing both motor step counts. Label simulated output clearly.
- **20 · 14 Jan · 2h planned** — [Reading a move from the sensors](#20-reading-a-move-from-the-sensors) · Process square changes. Capture the sequence for a lift, replacement and capture. What happens when the destination ends up occupied again?
- **21 · 15 Jan · 1.5h planned** — [Connecting the Pi and ESP32](#21-connecting-the-pi-and-esp32) · Connect the Pi and ESP32 over USB serial. Show a command, acknowledgement and timeout test. Check what happens to the magnet when communication stops.
- **22 · 16 Jan · 2h planned** — [Asking Stockfish for a reply](#22-asking-stockfish-for-a-reply) · Validate moves and connect Stockfish. Save a terminal trace for e2 to e4 and an illegal opening move. Distinguish a fixed test reply from an engine response.
- **23 · 17 Jan · 3.5h planned** — [Checking the knight route](JOURNAL.md#december-28-2026-23-checking-the-knight-route) · **Progress recorded 28 Dec** · Plan paths using the actual piece radii. Save the g1 to f3 path and a blocked example. Show the minimum clearance and what the controller does when no path is available.
- **24 · 18 Jan · 3h planned** — [Replaying a short game](#24-replaying-a-short-game) · Replay the opening, a capture and castling in simulation. Save before and after views with expected and observed square occupancy.

## 25–26 · Review · 3h

- **25 · 19 Jan · 1.5h planned** — [Checking the parts list](JOURNAL.md#december-28-2026-25-checking-the-parts-list) · **Progress recorded 28 Dec** · Reconcile the parts list with the assembly and circuit. Save a supplier quote or non-personal checkout summary showing shipping. Check module quantities and print costs.
- **26 · 20 Jan · 1.5h planned** — [Reviewing the assembly](#26-reviewing-the-assembly) · Ask another builder to check fit, wiring and motion. Save the final full assembly and any before and after views of corrections. Record remaining risks honestly.

## 27–29 · Checks before manufacturing · 5.2h

- **27 · 21 Jan · 2h planned** — [Checking the printed seams](JOURNAL.md#december-28-2026-27-checking-the-printed-seams) · **Progress recorded 28 Dec** · Check the panel joints in Fusion 360 and the slicer. Verify that each section fits the 300 × 320 mm bed with adhesion margins. Save a cross-section of the seam and a print preview. If you print a sample, record whether a piece catches when crossing in either direction.
- **28 · 22 Jan · 2h planned** — [Checking magnetic interference](JOURNAL.md#december-28-2026-28-checking-magnetic-interference) · **Progress recorded 28 Dec** · Check whether the carriage magnet could interfere with the Hall sensors. Map the closest approach in the assembly. If hardware is available, compare readings with the carriage parked, passing underneath and energised. Keep predicted and measured results separate.
- **29 · 23 Jan · 1.2h planned** — [Checking the last capture slot](JOURNAL.md#december-28-2026-29-checking-the-last-capture-slot) · **Progress recorded 28 Dec** · Check whether the carriage can reach the outermost capture slots within the 600 mm enclosure. Save the travel limits and a simulated capture with a nearly full tray. Record which slots remain accessible.

## Session outlines

### 19. Homing and moving one square

*13 Jan 2027 · 3h planned*

**Does the magnet end up where the software thinks it is?**

Compare a 50 mm straight move with a diagonal move after homing. Record both motor step counts and the final position. Label a calculated or simulated position separately from a measured one.

*Image to save* — A motion trace showing the origin, command and end position.

### 20. Reading a move from the sensors

*14 Jan 2027 · 2h planned*

**How can a capture look like nothing happened on the destination square?**

Record a lift and replacement on the same square. Then trace a capture one event at a time. Compare the intermediate changes with the final occupancy and note where the move becomes ambiguous.

*Image to save* — A timestamped sequence showing the source and destination bits.

### 21. Connecting the Pi and ESP32

*15 Jan 2027 · 1.5h planned*

**How does the Pi know a move has finished?**

Compare receipt of a USB command with completion of the movement. Check a repeated command and a missing reply. Record whether either case could repeat a move and what happens to the magnet.

*Image to save* — A serial log for a normal reply and a timeout with the controller state.

### 22. Asking Stockfish for a reply

*16 Jan 2027 · 2h planned*

**Can the board reject a bad move before the motors start?**

From the initial position compare e2 to e4 with e2 to e5. Record the actual engine reply for the legal move. Keep a scripted e7 to e5 demonstration separate from the engine test.

*Image to save* — The input position, legality result and engine response in the terminal.

### 24. Replaying a short game

*18 Jan 2027 · 3h planned*

**Does the physical move sequence match the chess position?**

Try e4 e5 Nf3 Nc6 Bc4 Nf6 O-O in simulation. Check the king on g1 and rook on f1. Reset and try e4 d5 exd5 to check that the captured pawn leaves the board before the white pawn arrives.

*Image to save* — Before and after positions for castling and the capture with any mismatches highlighted.

### 26. Reviewing the assembly

*20 Jan 2027 · 1.5h planned*

**What did another builder notice that the drawings missed?**

Ask someone to follow the assembly and wiring without extra explanation. Record their actual feedback and the change it led to. Keep unresolved issues visible even if the model looks finished.

*Image to save* — The area they flagged and the revised view if it changed.

## Files to collect

- **CAD** — Full assembly STEP including electronics and purchased parts, plus editable CAD. Save the Fusion 360 source as F3D or an F3Z archive for linked designs. Include printable STL or 3MF files and cut profiles where applicable. Replace placeholder dimensions after measuring the parts.
- **PCB** — For each distinct board keep the KiCad project, schematic, layout, custom libraries, Gerbers and drill files. One repeated tile design can cover four positions. Identify the quantity and orientations. A second custom controller board is optional.
- **Wiring** — Label off-board cables at both ends. Include the power inputs, Pi USB connection, controller, sensors, motor drivers, motors, limit switches, electromagnet and optional LEDs. Save the editable diagram and a readable PNG or PDF.
- **Software** — Keep firmware sources and build configuration, Pi application, dependencies, launch instructions, test inputs and logs. Document hardware tests separately from simulations.
- **Root files** — BOM.csv with quantities, prices, direct product links and a total including shipping. Mark parts already owned and include their price. In your own README include motivation, project photos, full CAD, PCB and schematic screenshots, external wiring and a BOM table at the end.
- **Journal** — Write your own entries from session notes. Record actual time, changes, failed attempts and what remains uncertain. Review the AI-assisted drafts before submission and replace them with your own account.

[Fabricate submission checklist](https://fabricate.hackclub.com/docs/submitting) · [Journal format](https://fabricate.hackclub.com/docs/journaling) · [BOM guidance](https://fabricate.hackclub.com/docs/faq-repo-bom)
