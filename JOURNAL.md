---
title: "Automatic Chess Board"
github: "https://github.com/Dhairya-Dev-Singh/Automatic-Chess-Board"
description: "A physical chessboard that senses a player's move and moves the opponent's pieces using a magnet beneath the board."
created_at: "2026-12-27"
total_time: "9.5h"
---

# automatic chess board

[29 session plan](JOURNAL-PLAN.md) · **9.5h logged** of **63.7h planned**

> AI assisted draft. only entries 01 to 05 have confirmed times. software images show saved code and logs

## december 27, 2026: 01. project concept and first sketch

i had two ideas for my next project. one was a 3d scanner and the other was a chess board that could move pieces on its own

<img src="Images/Journal/01/top-view.webp" width="760" alt="Top view with capture trays, speaker, display and controls">

i liked the chess board more. i wanted to move my pawn and watch the computer move its pawn right in front of me

i thought of moving a magnet under the board with two motors. but how would the knight get past all those pawns?

**Total time spent: 1.5h**

## december 27, 2026: 02. getting the knight past the pawns and choosing the hardware

what if the knight just slides between two pawns?

<img src="Images/Journal/02/knight-paths.webp" width="760" alt="Two early sketches of a knight sliding between pawns">

with 50 mm squares and 20 mm pieces the knight gets 5 mm on each side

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

i almost forgot about the nose of the knight. it could hit a pawn even if the base fits

<img src="CAD/Previews/Profiles.png" width="760" alt="Six Fusion profiles with the same base width">

the nose fits inside the same 20 mm circle as the base in the [model](CAD/Pieces)

**Total time planned: 3h**

## december 28, 2026: 07. sizing the frame

*scheduled for 1 jan 2027*

i thought 100 mm on each side was plenty of room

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

i used two colours so i could follow each belt around the corners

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

i thought i would need 64 pins just for the sensors

<img src="Images/Journal/13/headers.png" width="560" alt="J1 and J2 from the Bridge schematic with the antenna end at the top">

four chips let me read four squares at a time. i still need to check the [pin layout](Electronics/Bridge/Pins.csv) against my esp32

**Total time planned: 2h**

## december 28, 2026: 14. mapping the 64 squares

*scheduled for 8 jan 2027*

i thought a1 would be the first light. turns out its number is 48 because the two boards near me are turned around

<img src="Electronics/Wiring.svg" width="950" alt="Wiring drawing with the Hall channel and LED index for every square">

i can use the [square map](Electronics/Squares.csv) to find each sensor and light

**Total time planned: 2.5h**

## december 28, 2026: 15. controlling the motors and magnet

*scheduled for 9 jan 2027*

what happens if the esp32 restarts halfway through a move?

<img src="Images/Journal/15/drivers.png" width="950" alt="KiCad schematic detail showing the two driver sockets and the magnet switch">

the resistors help keep the motors and magnet off during startup. i still need a separate switch to cut the power if the code freezes

**Total time planned: 2h**

## december 28, 2026: 16. working out the power budget

*scheduled for 10 jan 2027*

i was surprised by how much power the lights need. all 64 lights on white could draw about 2.3 amps

<img src="Images/Journal/16/supplies.png" width="560" alt="Separate 5 V and 12 V inputs in the Bridge schematic">

with the sensors that comes to about 2.48 amps on the [5 volt supply](Electronics/README.md#power-and-bring-up)

**Total time planned: 1.5h**

## december 28, 2026: 17. laying out the sensor pcb

*scheduled for 11 jan 2027*

four squares are 200 mm wide but the [sensor board](Electronics/Matrix/Matrix.kicad_pcb) is only 199.5 mm wide

<img src="Electronics/Matrix/Matrix.png" width="760" alt="KiCad render of one 16 square sensor PCB with flat solder pads">

the half mm gap between boards keeps the sensors 50 mm apart even at the join

<img src="Images/Journal/17/copper.png" width="580" alt="Top copper exported from the Matrix KiCad layer plots">

**Total time planned: 3.5h**

## december 28, 2026: 18. checking the kicad files

*scheduled for 12 jan 2027*

i wanted to see if i had missed any connections

<img src="Electronics/Bridge/Bridge.png" width="760" alt="KiCad render of the controller with the ESP32 and driver sockets empty">

the saved checks for the [controller](Electronics/Bridge/DRC.txt) and [sensor board](Electronics/Matrix/DRC.txt) showed no unconnected pads. i still need to check the fit inside the case

**Total time planned: 1.5h**

## december 28, 2026: 19. homing and moving one square

*scheduled for 13 jan 2027*

one square takes 2000 steps on each motor in the [saved simulation](Firmware/test/results.txt)

![Saved firmware desktop results](Docs/Motion.png)

moving one square up and one across takes 4000 steps on one motor while the other stays still

**Total time planned: 3h**

## december 28, 2026: 20. reading a move from the sensors

*scheduled for 14 jan 2027*

what if i pick up a pawn and put it back?

![Detector input masks from the Pi source](Docs/Sensors.png)

the [code](Pi/test_game.py) ignores that. for a capture it needs to see the empty square before i put my pawn down

**Total time planned: 2h**

## december 28, 2026: 21. connecting the pi and esp32

*scheduled for 15 jan 2027*

the first reply from the esp32 just means it got the move

![Serial request loop in the Pi software](Docs/Serial.png)

the [pi](Pi/robot.py) waits for the second reply before turning the magnet off. the saved run used a mock connection

**Total time planned: 1.5h**

## december 28, 2026: 22. asking stockfish for a reply

*scheduled for 16 jan 2027*

i wanted to see what stockfish would play after e4

![Existing terminal log with simulated coordinates and live Stockfish](Docs/Stockfish.png)

it played d5 in the [saved game](Pi/results.txt). the engine was real but the board was simulated

**Total time planned: 2h**

## december 28, 2026: 23. checking the knight route

*scheduled for 17 jan 2027*

the knight has 5 mm on each side when the pawns are centred

<img src="Images/Journal/02/knight-movement.webp" width="760" alt="Original notebook sketch of the knight passing between two pawns">

if i leave the pawn on f2 just 5 mm too far to the right it touches the knight in the [calculation](Images/Journal/23/knight-clearance.csv)

**Total time planned: 3.5h**

## december 28, 2026: 24. replaying a short game

*scheduled for 18 jan 2027*

castling counts as one move but the board has to move the king and the rook

![Existing desktop results for castling and capture](Docs/Replay.png)

the [saved desktop checks](Pi/results.txt) also cover bringing a captured pawn back from the tray during reset

**Total time planned: 3h**

## december 28, 2026: 25. checking the parts list

*scheduled for 19 jan 2027*

i almost counted just one sensor board. i need four so that makes 64 sensors and 64 lights

<img src="Electronics/Matrix/Matrix.png" width="760" alt="One of the four identical sensor boards counted in the parts list">

i kept the pi 5 in the [parts list](BOM.csv) even though i already have one

**Total time planned: 1.5h**

## december 28, 2026: 26. reviewing the assembly

*scheduled for 20 jan 2027*

the carriage moves back 3 mm after it hits the switch. with the example settings that leaves the whole left tray out of reach

![Fusion view of the drive and tray area](CAD/Previews/Mechanism.png)

i added this to the [review notes](Docs/Review.md). i still need someone else to check the design

**Total time planned: 1.5h**

## december 28, 2026: 27. checking the printed seams

*scheduled for 21 jan 2027*

the biggest [panel](Images/Journal/27/panel-sizes.csv) is 222 mm across so it fits on my printer

<img src="Images/Journal/05/dimensions.webp" width="760" alt="Original dimensions used to divide the deck into printable sections">

i want to slide a pawn over the join both ways to see if it gets stuck

**Total time planned: 2h**

## december 28, 2026: 28. checking magnetic interference

*scheduled for 22 jan 2027*

could the magnet under the board trick a sensor into thinking a piece is there?

<img src="CAD/Previews/Exploded.png" width="480" alt="Exploded Fusion view showing the sensor layer between the deck and the magnet">

the new design leaves only 0.7 mm under the sensor board. i still need to check the reading with and without a pawn

**Total time planned: 2h**

## december 28, 2026: 29. checking the last capture slot

*scheduled for 23 jan 2027*

i wanted to know if a piece could reach the last empty slot with all the others full

<img src="Images/Journal/29/corner.png" width="760" alt="Upper right capture slots beside h8 in the Fusion top view">

the [route calculation](Images/Journal/29/slot-clearance.csv) leaves 3 mm between pieces at the tightest point. i still need to check if the carriage can get that far

**Total time planned: 1.2h**
