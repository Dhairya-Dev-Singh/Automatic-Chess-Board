---
title: "Automatic Chess Board"
github: "https://github.com/Dhairya-Dev-Singh/Automatic-Chess-Board"
description: "A physical chessboard that senses a player's move and moves the opponent's pieces using a magnet beneath the board."
created_at: "2026-12-27"
total_time: "9.5h"
---

# Automatic Chess Board — Development journal

[Design plan for 29 entries](JOURNAL-PLAN.md) · **Target time: 63.7h**

## December 27, 2026: 01. Project concept and first sketch

While thinking of what to make next I had two ideas in mind. One was a desktop 3D scanner and the other was an automatic chess board. What I liked about the chess board was that I could play against a computer and still sit down with an actual chess board. I wanted to move my pawn and see the other pawn move on its own without having to enter my move on a laptop.
So the first thing I had to figure out was how to move the pieces. I thought of using an electromagnet under the board and moving it around using two motors. The idea is to use a CoreXY mechanism similar to what some 3D printers use. So instead of moving a print head around I would be moving the magnet.

<img src="Images/Journal/01/top-view.webp" width="760" alt="Top view with capture trays, speaker, display and controls">

Moving a pawn seemed simple enough. Then I thought about the knight. How do I get it out when there is a whole row of pawns in front of it?
So I am figuring it out....

**Total time spent: 1.5h**

## December 27, 2026: 02. Getting the knight past the pawns and choosing the hardware

So what if I just slide the knight through the gap between two pawns?

<img src="Images/Journal/02/knight-paths.webp" width="760" alt="Two early sketches of a knight sliding between pawns">

Say I want to move my knight from g1 to f3 on the very first move. If I take it straight ahead I will hit the pawn on g2. So I could move it half a square to the left towards the bishop and then take it straight up along the line between the f2 and g2 pawns. Once it gets past them I just have to move it another half a square to the left to reach f3.

Now the question was how much space would I actually have between the pawns. If I make each square 50 mm wide and give each pawn a 20 mm base there would be a 30 mm gap between them. With a 20 mm base on the knight as well I would have 5 mm left on either side.

<img src="Images/Journal/02/knight-movement.webp" width="760" alt="Handwritten notes on moving the knight without pushing either pawn">

If one pawn is just 3 mm closer to the path then I only have 2 mm left on that side. I doubt I would place every pawn exactly in the centre of its square while playing. So before making the whole board I want to try this with two pawns and a knight and see how far off centre I can place a pawn before the knight hits it.

For the hardware my first thought was to use a Raspberry Pi 5 with 8 GB of RAM. I could run Stockfish on it and also use it to figure out how to get the piece to its destination. For a move like g1 to f3 the Pi would have to work out those three small movements even though Stockfish only gives me one move.

I was thinking of using a Raspberry Pi Pico to handle the actual movement. The Pi 5 could send it the route over USB and the Pico would control the two NEMA 17 stepper motors using TMC2209 drivers. I would use GT2 belts and pulleys to move the electromagnet under the board and a MOSFET to switch it on and off.

I also need a way for the board to know when I move my piece. For now I am thinking of putting a small magnet in the base of each piece and a Hall sensor under each square. That adds up to 64 sensors so I could use four 16 channel multiplexers to read them with the Pico. One thing I still need to check is whether the electromagnet under the board will trigger the sensors as well.

**Total time spent: 3h**

## December 28, 2026: 03. Switching from the Pico to the ESP32

Earlier I was thinking of using a Pico with the Raspberry Pi. I already have the 8 GB Raspberry Pi 5 and for the controller I have now decided to go with the 38 pin ESP32-WROOM-32 DevKit. The one I looked at on Robu was listed at ₹462.

<img src="Images/Journal/03/esp32-wroom-32.webp" width="300" alt="Robu reference image of the 38 pin ESP32-WROOM-32 development board">

I drew the two NEMA 17 motors at right angles to each other to show how I want the electromagnet to reach any square. The idea is to move it under the piece first and only then switch it on. Otherwise it might end up dragging another piece along the way.

<img src="Images/Journal/03/hardware.webp" width="760" alt="Hardware sketch showing the two motors, electromagnet and Raspberry Pi">

The Pi will work out where the piece has to go and send the route over USB. The ESP32 will handle the motors and read the sensors. My sketch shows the directions I need to move in. I still have to figure out the actual belt routing and check the pins before I start the circuit in KiCad.

**Total time spent: 2h**

## December 28, 2026: 04. Magnet pockets and the gap under the board

I made rough sketches of all six chess pieces. The part I kept drawing in each one was the little space at the bottom for the magnet.

I want the base to sit flat on the board. If the magnet sticks out even a little then the piece could rock. If I put it too far inside the base there will be more space between it and the electromagnet underneath.

<img src="Images/Journal/04/magnet-pockets.webp" width="760" alt="Side view of the board and all six pieces with magnet pockets">

Before I model all six pieces in Fusion 360 I want to try just the base of a pawn. I need to allow for the plastic surface and the sensor board as well as the gap above the electromagnet. I still need to check whether the pawn will follow the magnet through all of that.

**Total time spent: 1h**

## December 28, 2026: 05. Board dimensions and captured pieces

I drew the board from the top and left space on both sides for the pieces that get taken. White pieces go on the left and black pieces go on the right. This means the magnet has to travel outside the playing area as well.

With 50 mm squares the playing area comes to 400 mm across. In my rough sketch the whole board is 600 mm by 600 mm and about 100 mm high. That leaves 100 mm on either side for the trays including the space the frame will take up. The next thing to check in Fusion 360 is whether the magnet can reach the last slot in each tray.

<img src="Images/Journal/05/dimensions.webp" width="760" alt="Dimensioned board sketch with capture lanes and front controls">

I drew the display and buttons on the opposite side in my first sketch and tried putting them closer to me in the dimensioned one. I have also left space for a knob. I still need to decide where the speaker goes.

My printer has a build volume of 300 × 320 × 320 mm so even the playing area by itself is too big to print in one go. One option is to split it into four 200 mm squares and print the frame separately. The first thing I want to check is whether a piece can slide across the joint without getting stuck.

**Total time spent: 2h**

# Planned sessions 06–29

These are working notes for upcoming sessions. Only dated entries count towards the logged time. The [plan](JOURNAL-PLAN.md) holds the time estimates.

### 06. Modelling the six pieces in Fusion 360

**Will the knight actually fit between the pawns?**

The 5 mm clearance assumes every piece fits inside a 20 mm circle. Check the nose of the knight and the crown of the queen as well as the bases. Measure the magnet before sizing the pocket in the pawn.

*Image to save* — The six profiles together and a section through the pawn showing pocket depth and the bottom surface.

### 07. Sizing the frame

**How much of the 600 mm width can the carriage use?**

The 400 mm grid leaves two 100 mm strips. Mark where the tray slots, frame walls and rail mounts compete for that space. Measure from the centre of the magnet to the outside wall at each limit.

*Image to save* — A dimensioned top view with the extreme positions and the rail mounting holes.

### 08. Checking the carriage travel

**What hits the frame first?**

Move the bridge to all four corners in the assembly. Compare the position of the magnet with the required square centres. Check the bearings, brackets and cable bend before accepting the travel range.

*Image to save* — Two opposite corners with the smallest gap marked in millimetres.

### 09. Following both CoreXY belts

**Can each belt make a full loop without rubbing?**

Trace one belt at a time from its carriage clamp through the pulleys and back. Look at the crossing from the side and repeat with the bridge at the opposite end. Record where tension can be adjusted.

*Image to save* — A colour coded top view and a side view of the crossing.

### 10. Fitting the electromagnet

**How close can the magnet get to the underside of the board?**

Measure the surface thickness, sensor board clearance and holder adjustment separately. Move the carriage through its full travel and check that the cable has room at both ends.

*Image to save* — A section showing both holder limits and the cable path.

### 11. Finding a route into the tray

**What if the only empty slot is behind another piece?**

Sketch a capture with a nearly full tray. Mark which piece has to move first and trace a route wide enough for its base. Compare a slot near the grid with one in the outer row.

*Image to save* — A crowded tray with the route and the narrowest gap marked.

### 12. Closing the enclosure

**Can the lid close with the USB cable plugged in?**

The side sketch allows about 100 mm overall. Measure the Pi with its cooler and connectors fitted. Check access to the ESP32, the display and the knob while the carriage is at its nearest point.

*Image to save* — One view with the lid removed and a section through the tallest component.

### 13. Mapping the ESP32 connections

**Which pins are actually available on the 38 pin board?**

Match the board markings to the pinout before drawing any connections. Follow each signal from its GPIO to the remote connector. Flag input only pins and any pins shared with boot or serial functions.

*Image to save* — A labelled pin map and the off board wiring drawing with both ends named.

### 14. Mapping the 64 squares

**How will the software tell which sensor is under a1?**

Pick a corner of one 4 × 4 tile as the origin. Follow the 16 channels in order and check how rotating a tile changes the mapping. Look for missing or repeated coordinates across all four tiles.

*Image to save* — The KiCad schematic for one tile and its channel numbers overlaid on the grid.

### 15. Controlling the motors and magnet

**What happens to the magnet while the controller restarts?**

Check the exact driver modules and switch circuit against their datasheets. Trace the enable signals and the path for coil current when the switch turns off. Identify any state that still needs a bench check.

*Image to save* — The driver and magnet schematic with the default state and protection components visible.

### 16. Working out the power budget

**Which loads can be on at the same time?**

Separate the Pi supply from the motor, magnet and lighting loads. Use part ratings to estimate simultaneous demand on each supply. Keep missing values open and distinguish estimates from meter readings.

*Image to save* — The power diagram and current budget with a source for each rating.

### 17. Laying out the sensor PCB

**Will the sensors still line up when two tiles meet?**

With 50 mm squares the first and last centres on one four square row are 150 mm apart. Check the distance across a tile boundary as well. Look underneath for connectors in the carriage path.

*Image to save* — Placement and routed copper views with the grid and board edge visible.

### 18. Checking the KiCad files

**Would the manufactured board match the drawing?**

Run the schematic and layout checks. Inspect the drill holes and copper in a separate Gerber viewer. For each remaining warning record what it affects and whether it needs a change.

*Image to save* — Actual ERC and DRC results plus a 3D view of the PCB in place.

### 19. Homing and moving one square

**Does the magnet end up where the software thinks it is?**

Compare a 50 mm straight move with a diagonal move after homing. Record both motor step counts and the final position. Label a calculated or simulated position separately from a measured one.

*Image to save* — A motion trace showing the origin, command and end position.

### 20. Reading a move from the sensors

**How can a capture look like nothing happened on the destination square?**

Record a lift and replacement on the same square. Then trace a capture one event at a time. Compare the intermediate changes with the final occupancy and note where the move becomes ambiguous.

*Image to save* — A timestamped sequence showing the source and destination bits.

### 21. Connecting the Pi and ESP32

**How does the Pi know a move has finished?**

Compare receipt of a USB command with completion of the movement. Check a repeated command and a missing reply. Record whether either case could repeat a move and what happens to the magnet.

*Image to save* — A serial log for a normal reply and a timeout with the controller state.

### 22. Asking Stockfish for a reply

**Can the board reject a bad move before the motors start?**

From the initial position compare e2 to e4 with e2 to e5. Record the actual engine reply for the legal move. Keep a scripted e7 to e5 demonstration separate from the engine test.

*Image to save* — The input position, legality result and engine response in the terminal.

### 23. Checking the knight route

**When is the gap too narrow to use?**

Compare the original g1 to f3 sketch with the modelled piece sizes. Move one pawn towards the route in small steps. Record the minimum clearance and what the planner does when the route closes.

*Image to save* — Two path views showing a clear route and an obstructed one.

### 24. Replaying a short game

**Does the physical move sequence match the chess position?**

Try e4 e5 Nf3 Nc6 Bc4 Nf6 O-O in simulation. Check the king on g1 and rook on f1. Reset and try e4 d5 exd5 to check that the captured pawn leaves the board before the white pawn arrives.

*Image to save* — Before and after positions for castling and the capture with any mismatches highlighted.

### 25. Checking the parts list

**What would it cost to build a second board?**

Compare quantities in the assembly and schematic with the BOM. Mark the Pi 5 as already owned. Separate the cost of one sensor tile from the cost of four and include filament and delivery.

*Image to save* — A supplier quote with private details removed and the matching BOM lines.

### 26. Reviewing the assembly

**What did another builder notice that the drawings missed?**

Ask someone to follow the assembly and wiring without extra explanation. Record their actual feedback and the change it led to. Keep unresolved issues visible even if the model looks finished.

*Image to save* — The area they flagged and the revised view if it changed.

### 27. Checking the printed seams

**Will a pawn catch where the four panels meet?**

Preview a 200 mm panel on the 300 × 320 mm bed with the actual brim. If a sample is available slide a base across the joint in both directions. Record the result separately from the slicer preview.

*Image to save* — A section through the joint and the build plate preview or a photo of the sample.

### 28. Checking magnetic interference

**Can an empty square appear occupied when the carriage passes?**

Compare the same sensor with the carriage parked and moving. If hardware is available repeat with the magnet active and with a piece present. Keep predicted interference separate from observed readings.

*Image to save* — The sensor position relative to the magnet and any measured readings with their test conditions.

### 29. Checking the last capture slot

**Can the carriage reach the route planned in entry 11?**

Overlay the actual travel limits on the tray layout. Check each outer slot with the tray nearly full. Record which slots can be reached, which are blocked and what would have to change before manufacturing.

*Image to save* — A travel envelope overlay and a close view of the most restricted slot.
