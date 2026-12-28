# Design review · 28 December 2026

AI-assisted desktop review of the existing files. Independent builder review remains open. Hold fabrication until the following issues are resolved.

1. **Tray reach.** [CAD](../CAD/DESIGN.md) places trays at X ±221 and Y ±180 mm. [Firmware](../Firmware/README.md) pulls off 3 mm. Its example minimum coordinates become −218 and −177. That excludes the entire left tray and the lowest right slot. Reaching the original layout would require switch positions at or beyond −224 and −183 plus physical travel for homing. The existing travel study stops short of that. Revise geometry or restrict slots in the planner before changing limits. A 500 mm guide with 445 mm required X travel leaves only 55 mm combined for the block and end margins.
2. **Magnet clearance.** The [electronics stack](../Electronics/README.md) gives 2 + 1.4 + 1.6 = 5 mm below the surface. A pole at −5.7 leaves 0.7 mm before bow, solder, wiring or fasteners. Replace the CAD envelopes with the populated boards and inspect the swept volume at seams. Check coupling through the complete stack before ordering four populated tiles. The proposed 15 mm coil also needs a revised mount for the 19 mm envelope.
3. **Stop circuit.** J5 still reads I²C on the drawing. Mark pins 2 and 4 as the isolated NC stop loop on the harness and next board revision. Leave 1 and 3 open. Require a separate DC-rated load disconnect, branch protection and a review of driver current limits. USB stop cannot isolate a failed MOSFET.
4. **Module fit.** Compare both 19-pin rows against the actual ESP32, including the 25.4 mm separation. Confirm driver orientation, connector keys, plug height and cable bend before ordering. The proposed display needs a bezel and interface review. The Pi app currently uses a terminal.
5. **Lost position.** [Pi control](../Pi/README.md) assumes centred pieces, unsensed trays and successful re-grips. After an interrupted drag a correct-looking occupancy mask cannot establish piece identity. Require manual recovery. Check the 4 s coil cutoff against each move and cumulative heating before unattended use.

## Independent review record

Have another builder trace the stop circuit, identify A–D from White’s side and follow one capture to the last tray slot. Record reviewer, date, revision, observed issue, change and evidence of closure here. No external sign-off has been received.
