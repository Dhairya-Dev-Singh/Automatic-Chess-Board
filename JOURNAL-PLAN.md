# Automatic Chess Board • 63.7-hour design plan

The [journal](JOURNAL.md) has **5 of 29 entries**. Entries 01–02 account for **4.5h logged**. Entries 03–05 have **4.5h planned** with actual times pending. Entries 06–29 have **54.7h planned**.

**Next up** · Entry 06 covers the six piece models in Fusion 360. Start with the pawn base and measure the magnet before setting the pocket size.

After each entry update both files in the same commit. Link the plan row to the journal heading, use the session date, record what changed and keep any unfinished checks visible. Update the totals and next task. Keep estimates in this plan.

**24–26 December** · Check for dated sketches, notes or photos. If you worked on the board then, use the actual dates and time. If the idea came later, leave these days blank. Avoid counting a session twice.

Use the questions below to guide the work. Save the image suggested for each session in `Images/Journal/NN/` using its two-digit number. Keep the underlying editable file too. For the journal, write what happened in your own words, include a real progress image and finish with `**Total time spent: Xh**`. Keep each entry under five hours. Update the header with the sum of actual times only.

## 01–04 · Concept and feasibility · 7h

- **01 · 27 Dec · 1.5h logged** — [Project concept and first sketch](JOURNAL.md#december-27-2026-01-project-concept-and-first-sketch) · Sketched the playing area, controls and capture trays. Add the underside view when the drive layout is settled.
- **02 · 27 Dec · 3h logged** — [Getting the knight past the pawns and choosing the hardware](JOURNAL.md#december-27-2026-02-getting-the-knight-past-the-pawns-and-choosing-the-hardware) · Sketched the knight route and calculated 5 mm clearance on each side. Try a pawn shifted 3 mm towards the route on a 50 mm grid.
- **03 · 28 Dec · 1.5h planned** — [Switching from the Pico to the ESP32](JOURNAL.md#december-28-2026-03-switching-from-the-pico-to-the-esp32) · **Time pending**. Selected the 38-pin ESP32-WROOM-32 DevKit and sketched the motion system. Verify the pin map and USB serial connection before wiring.
- **04 · 28 Dec · 1h planned** — [Magnet pockets and the gap under the board](JOURNAL.md#december-28-2026-04-magnet-pockets-and-the-gap-under-the-board) · **Time pending**. Sketched magnet pockets for all six pieces. Measure the full gap and test a pawn base across a sample surface.

## 05–12 · Mechanical CAD · 20h

- **05 · 28 Dec · 2h planned** — [Board dimensions and captured pieces](JOURNAL.md#december-28-2026-05-board-dimensions-and-captured-pieces) · **Time pending**. Sketched a 400 mm grid inside a 600 × 600 × 100 mm enclosure. Check the outermost tray slots in Fusion 360.
- **06 · 31 Dec · 3h planned** — Model the six printable pieces in Fusion 360. Save a screenshot of the set and a section through the widest base showing the magnet pocket and any felt.
- **07 · 1 Jan · 2.5h planned** — Size the frame around the required travel. Save a dimensioned view showing mounting holes, corners and rail spacing.
- **08 · 2 Jan · 3h planned** — Fit the rails, bridge and carriage. Show opposite travel limits and measure the distance to the first obstruction.
- **09 · 3 Jan · 3h planned** — Trace both CoreXY belts in different colours. Capture the top view and a side view at the belt crossing. Check clamps and tensioner access.
- **10 · 4 Jan · 2h planned** — Fit the electromagnet and its cable. Show a section through the holder at the closest and furthest adjustment.
- **11 · 5 Jan · 1.5h planned** — Can a captured piece reach the last free storage slot? Show a crowded position and the proposed route to that slot.
- **12 · 6 Jan · 3h planned** — Fit the enclosure, Pi 5 with cooler, ESP32, drivers, switches and connectors. Save a cover-off view and a closed view. Check USB access, ventilation and cable travel.

## 13–18 · Circuits and custom PCB · 13h

- **13 · 7 Jan · 2h planned** — Map every endpoint from the ESP32 to the drivers, switches, sensors and magnet control. Save the pin map and off-board wiring drawing with connector names.
- **14 · 8 Jan · 2.5h planned** — Draw one 16-square sensor module and map its channels to board coordinates. Show the sensor orientation, multiplexer connections and how four modules cover all 64 squares.
- **15 · 9 Jan · 2h planned** — Check both TMC2209 modules and the magnet switch against their datasheets. Capture the motor connections, enable signals, MOSFET, flyback protection and default-off state.
- **16 · 10 Jan · 1.5h planned** — Account for the Pi supply, motor and magnet supply, logic levels and any LED load. Save the power diagram and annotated current budget. Flag unknown ratings.
- **17 · 11 Jan · 3.5h planned** — Place and route the sensor module. Save placement and finished copper views with dimensions. Overlay the squares and check connector clearance under the moving board mechanism.
- **18 · 12 Jan · 1.5h planned** — Run ERC and DRC. Save the results and a 3D view of the board in the assembly. Record any unresolved warnings and inspect the manufacturing exports.

## 19–24 · Firmware and software · 15h

- **19 · 13 Jan · 3h planned** — Implement motion commands and homing. Capture a trace for a straight move and a diagonal, showing both motor step counts. Label simulated output clearly.
- **20 · 14 Jan · 2h planned** — Process square changes. Capture the sequence for a lift, replacement and capture. What happens when the destination ends up occupied again?
- **21 · 15 Jan · 1.5h planned** — Connect the Pi and ESP32 over USB serial. Show a command, acknowledgement and timeout test. Check what happens to the magnet when communication stops.
- **22 · 16 Jan · 2h planned** — Validate moves and connect Stockfish. Save a terminal trace for e2 to e4 and an illegal opening move. Distinguish a fixed test reply from an engine response.
- **23 · 17 Jan · 3.5h planned** — Plan paths using the actual piece radii. Save the g1 to f3 path and a blocked example. Show the minimum clearance and what the controller does when no path is available.
- **24 · 18 Jan · 3h planned** — Replay the opening, a capture and castling in simulation. Save before and after views with expected and observed square occupancy.

## 25–26 · Review · 3h

- **25 · 19 Jan · 1.5h planned** — Reconcile the parts list with the assembly and circuit. Save a supplier quote or non-personal checkout summary showing shipping. Check module quantities and print costs.
- **26 · 20 Jan · 1.5h planned** — Ask another builder to check fit, wiring and motion. Save the final full assembly and any before and after views of corrections. Record remaining risks honestly.

## 27–29 · Checks before manufacturing · 5.7h

- **27 · 21 Jan · 2h planned** — Check the panel joints in Fusion 360 and the slicer. Verify that each section fits the 300 × 320 mm bed with adhesion margins. Save a cross-section of the seam and a print preview. If you print a sample, record whether a piece catches when crossing in either direction.
- **28 · 22 Jan · 2h planned** — Check whether the carriage magnet could interfere with the Hall sensors. Map the closest approach in the assembly. If hardware is available, compare readings with the carriage parked, passing underneath and energised. Keep predicted and measured results separate.
- **29 · 23 Jan · 1.7h planned** — Check whether the carriage can reach the outermost capture slots within the 600 mm enclosure. Save the travel limits and a simulated capture with a nearly full tray. Record which slots remain accessible.

## Files to collect

- **CAD** — Full assembly STEP including electronics and purchased parts, plus editable CAD. Save the Fusion 360 source as F3D or an F3Z archive for linked designs. Include printable STL or 3MF files and cut profiles where applicable. Replace placeholder dimensions after measuring the parts.
- **PCB** — For each distinct board keep the KiCad project, schematic, layout, custom libraries, Gerbers and drill files. One repeated tile design can cover four positions. Identify the quantity and orientations. A second custom controller board is optional.
- **Wiring** — Label off-board cables at both ends. Include the power inputs, Pi USB connection, controller, sensors, motor drivers, motors, limit switches, electromagnet and optional LEDs. Save the editable diagram and a readable PNG or PDF.
- **Software** — Keep firmware sources and build configuration, Pi application, dependencies, launch instructions, test inputs and logs. Document hardware tests separately from simulations.
- **Root files** — BOM.csv with quantities, prices, direct product links and a total including shipping. Mark parts already owned and include their price. In your own README include motivation, project photos, full CAD, PCB and schematic screenshots, external wiring and a BOM table at the end.
- **Journal** — Write your own entries from session notes. Record actual time, changes, failed attempts and what remains uncertain. Review the AI-assisted drafts before submission and replace them with your own account.

[Fabricate submission checklist](https://fabricate.hackclub.com/docs/submitting) · [Journal format](https://fabricate.hackclub.com/docs/journaling) · [BOM guidance](https://fabricate.hackclub.com/docs/faq-repo-bom)
