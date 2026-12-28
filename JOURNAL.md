---
title: "Automatic Chess Board"
github: "https://github.com/Dhairya-Dev-Singh/Automatic-Chess-Board"
description: "I want to play chess against a computer on a real board that moves its own pieces."
created_at: "2026-12-27"
total_time: "9.5h"
---

# automatic chess board

[29 session plan](JOURNAL-PLAN.md) · **9.5h logged** of **63.7h planned**

> i used codex to help write these notes. i have confirmed the time for entries 01 to 05. the software images come from saved code and logs

## december 27, 2026: 01. project concept and first sketch

i was stuck between making a desktop 3d scanner and a chess board that could move its own pieces

<img src="Images/Journal/01/top-view.webp" width="760" alt="Top view with capture trays, speaker, display and controls">

i went with the chess board. i liked the idea of moving my pawn and watching the other pawn move on its own

i could use two motors to move a magnet under the board. that seemed easy enough for a pawn but the knight had a whole row of pawns in its way

**Total time spent: 1.5h**

## december 27, 2026: 02. getting the knight past the pawns and choosing the hardware

i drew a line between two pawns for the knight to follow

<img src="Images/Journal/02/knight-paths.webp" width="760" alt="Two early sketches of a knight sliding between pawns">

with 50 mm squares and 20 mm pieces i get 5 mm on either side if both pawns are in the middle of their squares

<img src="Images/Journal/02/knight-movement.webp" width="760" alt="Handwritten notes on moving the knight without pushing either pawn">

i picked the raspberry pi 5 to run the game and a pico to move the motors. a sensor under each square could tell when i moved a piece

**Total time spent: 3h**

## december 28, 2026: 03. switching from the pico to the esp32

i decided to use a 38 pin esp32 instead of the pico

<img src="Images/Journal/03/esp32-wroom-32.webp" width="300" alt="Robu reference image of the 38 pin ESP32-WROOM-32 development board">

the pi 5 will send the moves over usb. the esp32 will read the sensors and control the two motors and the magnet

<img src="Images/Journal/03/hardware.webp" width="760" alt="Hardware sketch showing the two motors, electromagnet and Raspberry Pi">

**Total time spent: 2h**

## december 28, 2026: 04. magnet pockets and the gap under the board

i drew all six pieces with a small hole at the bottom for a magnet

<img src="Images/Journal/04/magnet-pockets.webp" width="760" alt="Side view of the board and all six pieces with magnet pockets">

if the magnet sticks out the piece might wobble. i want to try one pawn first

**Total time spent: 1h**

## december 28, 2026: 05. board dimensions and captured pieces

i left space on both sides for captured pieces. white goes on the left and black on the right

<img src="Images/Journal/05/dimensions.webp" width="760" alt="Dimensioned board sketch with capture lanes and front controls">

the playing area is 400 mm across and the whole board is 600 mm wide. even the playing area is too big for my printer

**Total time spent: 2h**

## december 28, 2026: 06. modelling the six pieces in fusion 360

*scheduled for 31 dec 2026*

i was worried the nose of the knight might hit a pawn even if the base got through

<img src="CAD/Previews/Profiles.png" width="760" alt="Six Fusion profiles with the same base width">

the nose fits inside the same 20 mm circle as the base in the [model](CAD/Pieces)

**Total time planned: 3h**

## december 28, 2026: 07. sizing the frame

*scheduled for 1 jan 2027*

i left 100 mm on each side of the board for the trays and rails

<img src="CAD/Previews/Top.png" width="760" alt="Top view with one row of captured pieces on each side">

the magnet has to go another 46 mm past h4 to reach the tray. i still need room for the rails

**Total time planned: 2.5h**

## december 28, 2026: 08. checking the carriage travel

*scheduled for 2 jan 2027*

the magnet can reach h8 in the [model](CAD/DESIGN.md#verification-and-limits) but the last tray slot is even further away

<img src="CAD/Previews/Mechanism.png" width="760" alt="Fusion view of the rails and bridge with the playing surface hidden">

it needs to go 221 mm sideways and 180 mm up from the centre. i still need to check where the cable goes

**Total time planned: 3h**

## december 28, 2026: 09. following both corexy belts

*scheduled for 3 jan 2027*

i can follow the two belts around the corners more easily with one in copper and the other in brass

<img src="Images/Journal/09/belts.png" width="760" alt="Detail from the Fusion model showing the two belt paths at the rear corners">

with corexy both motors stay on the frame while the belts move the magnet

**Total time planned: 3h**

## december 28, 2026: 10. fitting the electromagnet

*scheduled for 4 jan 2027*

i left a space 20 mm wide and 19 mm tall for the magnet

<img src="Images/Journal/10/carriage.png" width="760" alt="Electromagnet and holder at the centre of the carriage">

the first model only had 0.8 mm to spare above it. i need to check that gap again with the new sensor board

**Total time planned: 2h**

## december 28, 2026: 11. finding a route into the tray

*scheduled for 5 jan 2027*

dragging a piece straight from h4 to the last slot could knock over another piece

<img src="Images/Journal/11/tray.png" width="300" alt="Right hand tray beside the g and h files in the Fusion top view">

my idea is to slide it 23 mm to the right first. then it can go along the gap and turn into the empty slot

**Total time planned: 1.5h**

## december 28, 2026: 12. closing the enclosure

*scheduled for 6 jan 2027*

i moved the screen and knob closer to me so i could reach them without leaning over the pieces

<img src="CAD/Previews/Gambit.png" width="760" alt="Assembled Fusion model with the display and controls facing White">

i still need to check if the plugs fit under the [cover](CAD/Previews/Mechanism.png)

**Total time planned: 3h**

## december 28, 2026: 13. mapping the esp32 connections

*scheduled for 7 jan 2027*

i have 64 sensors to connect to one esp32

<img src="Images/Journal/13/headers.png" width="560" alt="J1 and J2 from the Bridge schematic with the antenna end at the top">

four chips let me read four squares at a time. i still need to check the [pin layout](Electronics/Bridge/Pins.csv) against my esp32

**Total time planned: 2h**

## december 28, 2026: 14. mapping the 64 squares

*scheduled for 8 jan 2027*

i expected the light on a1 to be number 0. the two boards near me are turned around so a1 ended up at 48

<img src="Electronics/Wiring.svg" width="950" alt="Wiring drawing with the Hall channel and LED index for every square">

i can use the [square map](Electronics/Squares.csv) to find each sensor and light

**Total time planned: 2.5h**

## december 28, 2026: 15. controlling the motors and magnet

*scheduled for 9 jan 2027*

i want both motors and the magnet to stay off if the esp32 restarts

<img src="Images/Journal/15/drivers.png" width="950" alt="KiCad schematic detail showing the two driver sockets and the magnet switch">

the resistors help with that during startup. i still need a separate switch to cut power if the code freezes

**Total time planned: 2h**

## december 28, 2026: 16. working out the power budget

*scheduled for 10 jan 2027*

i got about 2.3 amps just for the 64 lights with all of them set to white

<img src="Images/Journal/16/supplies.png" width="560" alt="Separate 5 V and 12 V inputs in the Bridge schematic">

with the sensors that comes to about 2.48 amps on the [5 volt supply](Electronics/README.md#power-and-bring-up)

**Total time planned: 1.5h**

## december 28, 2026: 17. laying out the sensor pcb

*scheduled for 11 jan 2027*

i allowed 200 mm for four squares but the [sensor board](Electronics/Matrix/Matrix.kicad_pcb) is 199.5 mm wide

<img src="Electronics/Matrix/Matrix.png" width="760" alt="KiCad render of one 16 square sensor PCB with flat solder pads">

the half mm gap between boards keeps the sensors 50 mm apart even at the join

<img src="Images/Journal/17/copper.png" width="580" alt="Top copper exported from the Matrix KiCad layer plots">

**Total time planned: 3.5h**

## december 28, 2026: 18. checking the kicad files

*scheduled for 12 jan 2027*

i checked the reports for any connections i might have missed

<img src="Electronics/Bridge/Bridge.png" width="760" alt="KiCad render of the controller with the ESP32 and driver sockets empty">

the saved checks for the [controller](Electronics/Bridge/DRC.txt) and [sensor board](Electronics/Matrix/DRC.txt) showed no unconnected pads. i still need to check the fit inside the case

**Total time planned: 1.5h**

## december 28, 2026: 19. homing and moving one square

*scheduled for 13 jan 2027*

in the [saved simulation](Firmware/test/results.txt) i get 2000 steps on each motor for one square straight ahead

![Saved firmware desktop results](Docs/Motion.png)

moving one square up and one across takes 4000 steps on one motor while the other stays still

**Total time planned: 3h**

## december 28, 2026: 20. reading a move from the sensors

*scheduled for 14 jan 2027*

sometimes i pick up a pawn and put it right back. i don’t want that to count as a move

![Detector input masks from the Pi source](Docs/Sensors.png)

the [code](Pi/test_game.py) ignores that. for a capture i have to leave the square empty long enough for the sensors to notice

**Total time planned: 2h**

## december 28, 2026: 21. connecting the pi and esp32

*scheduled for 15 jan 2027*

i need to know when the piece has reached its square. the first reply from the esp32 only tells me it got the command

![Serial request loop in the Pi software](Docs/Serial.png)

the [pi](Pi/robot.py) waits for `DONE MOVE` before switching off the magnet. the saved run used a mock connection

**Total time planned: 1.5h**

## december 28, 2026: 22. asking stockfish for a reply

*scheduled for 16 jan 2027*

i picked e4 as the opening move to look at in the [saved game](Pi/results.txt)

![Existing terminal log with simulated coordinates and live Stockfish](Docs/Stockfish.png)

stockfish replied with d5. the engine was real and the board was simulated

**Total time planned: 2h**

## december 28, 2026: 23. checking the knight route

*scheduled for 17 jan 2027*

the knight has 5 mm on each side when the pawns are centred

<img src="Images/Journal/02/knight-movement.webp" width="760" alt="Original notebook sketch of the knight passing between two pawns">

if i leave the pawn on f2 just 5 mm too far to the right it touches the knight in the [calculation](Images/Journal/23/knight-clearance.csv)

**Total time planned: 3.5h**

## december 28, 2026: 24. replaying a short game

*scheduled for 18 jan 2027*

when i castle i make one move but the board has to slide the king and rook separately

![Existing desktop results for castling and capture](Docs/Replay.png)

the [saved desktop checks](Pi/results.txt) also cover bringing a captured pawn back from the tray during reset

**Total time planned: 3h**

## december 28, 2026: 25. checking the parts list

*scheduled for 19 jan 2027*

i need four copies of the sensor board. that gives me 64 sensors and 64 lights

<img src="Electronics/Matrix/Matrix.png" width="760" alt="One of the four identical sensor boards counted in the parts list">

i kept the pi 5 in the [parts list](BOM.csv) even though i already have one

**Total time planned: 1.5h**

## december 28, 2026: 26. reviewing the assembly

*scheduled for 20 jan 2027*

i found a problem with the example settings. the carriage backs away 3 mm from the switch and then it can’t reach the left tray

![Fusion view of the drive and tray area](CAD/Previews/Mechanism.png)

i still need someone else to check the design

**Total time planned: 1.5h**

## december 28, 2026: 27. checking the printed seams

*scheduled for 21 jan 2027*

the biggest [panel](Images/Journal/27/panel-sizes.csv) is 222 mm across so it fits on my printer

<img src="Images/Journal/05/dimensions.webp" width="760" alt="Original dimensions used to divide the deck into printable sections">

i want to slide a pawn over the join both ways to see if it gets stuck

**Total time planned: 2h**

## december 28, 2026: 28. checking magnetic interference

*scheduled for 22 jan 2027*

i need to check if the magnet under the board makes an empty square look occupied

<img src="CAD/Previews/Exploded.png" width="480" alt="Exploded Fusion view showing the sensor layer between the deck and the magnet">

there’s only 0.7 mm under the sensor board in this layout. i want to compare the readings with and without a pawn

**Total time planned: 2h**

## december 28, 2026: 29. checking the last capture slot

*scheduled for 23 jan 2027*

i looked at the hardest spot to reach in the tray with the other 15 slots full

<img src="Images/Journal/29/corner.png" width="760" alt="Upper right capture slots beside h8 in the Fusion top view">

the [route calculation](Images/Journal/29/slot-clearance.csv) leaves 3 mm between pieces at the tightest point. i still need to check if the carriage can get that far

**Total time planned: 1.2h**
