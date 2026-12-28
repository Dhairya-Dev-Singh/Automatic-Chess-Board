---
title: "Automatic Chess Board"
github: "https://github.com/Dhairya-Dev-Singh/Automatic-Chess-Board"
description: "A physical chessboard that senses a player's move and moves the opponent's pieces using a magnet beneath the board."
created_at: "2026-12-27"
total_time: "4.5h"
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

**Total time spent: pending**

## December 28, 2026: 04. Magnet pockets and the gap under the board

I made rough sketches of all six chess pieces. The part I kept drawing in each one was the little space at the bottom for the magnet.

I want the base to sit flat on the board. If the magnet sticks out even a little then the piece could rock. If I put it too far inside the base there will be more space between it and the electromagnet underneath.

<img src="Images/Journal/04/magnet-pockets.webp" width="760" alt="Side view of the board and all six pieces with magnet pockets">

Before I model all six pieces in Fusion 360 I want to try just the base of a pawn. I need to allow for the plastic surface and the sensor board as well as the gap above the electromagnet. I still need to check whether the pawn will follow the magnet through all of that.

**Total time spent: pending**

## December 28, 2026: 05. Board dimensions and captured pieces

I drew the board from the top and left space on both sides for the pieces that get taken. White pieces go on the left and black pieces go on the right. This means the magnet has to travel outside the playing area as well.

With 50 mm squares the playing area comes to 400 mm across. In my rough sketch the whole board is 600 mm by 600 mm and about 100 mm high. That leaves 100 mm on either side for the trays including the space the frame will take up. The next thing to check in Fusion 360 is whether the magnet can reach the last slot in each tray.

<img src="Images/Journal/05/dimensions.webp" width="760" alt="Dimensioned board sketch with capture lanes and front controls">

I drew the display and buttons on the opposite side in my first sketch and tried putting them closer to me in the dimensioned one. I have also left space for a knob. I still need to decide where the speaker goes.

My printer has a build volume of 300 × 320 × 320 mm so even the playing area by itself is too big to print in one go. One option is to split it into four 200 mm squares and print the frame separately. The first thing I want to check is whether a piece can slide across the joint without getting stuck.

**Total time spent: pending**
