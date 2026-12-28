---
title: "Automatic Chess Board"
github: "https://github.com/Dhairya-Dev-Singh/Automatic-Chess-Board"
description: "A physical chessboard that senses a player's move and moves the opponent's pieces using a magnet beneath the board."
created_at: "2026-12-27"
total_time: "4.5h"
---

# Automatic Chess Board — Development journal

## December 27, 2026: Project concept, requirements and initial architecture

While thinking of what to make next I had two ideas in mind. One was a desktop 3D scanner and the other was an automatic chess board. What I liked about the chess board was that I could play against a computer and still sit down with an actual chess board. I wanted to move my pawn and see the other pawn move on its own without having to enter my move on a laptop.
So the first thing I had to figure out was how to move the pieces. I thought of using an electromagnet under the board and moving it around using two motors. The idea is to use a CoreXY mechanism similar to what some 3D printers use. So instead of moving a print head around I would be moving the magnet.

<img src="https://raw.githubusercontent.com/TeaTimeIroh/AutomatedChessboard/c6ac9fa99e6160b4498323af27d3bbe7ec6c3d3d/docs/images/final_angled-view_20260501_181239.jpg" width="340" alt="Completed automatic chessboard">
<img src="https://raw.githubusercontent.com/TeaTimeIroh/AutomatedChessboard/c6ac9fa99e6160b4498323af27d3bbe7ec6c3d3d/docs/images/final_gantry-underside_20260429_174129.jpg" width="340" alt="CoreXY mechanism under the board">

*Reference photos by [TeaTimeIroh](https://github.com/TeaTimeIroh/AutomatedChessboard)*


Moving a pawn seemed simple enough. Then I thought about the knight. How do I get it out when there is a whole row of pawns in front of it?
So i am figuring it out....

**Total time spent: 1.5h**

## December 27, 2026: Figuring out how to move the knight and selecting the hardware

So what if I just slide the knight through the gap between two pawns?

Say I want to move my knight from g1 to f3 on the very first move. If I take it straight ahead I will hit the pawn on g2. So I could move it half a square to the left towards the bishop and then take it straight up along the line between the f2 and g2 pawns. Once it gets past them I just have to move it another half a square to the left to reach f3.

Now the question was how much space would I actually have between the pawns. If I make each square 50 mm wide and give each pawn a 20 mm base there would be a 30 mm gap between them. With a 20 mm base on the knight as well I would have 5 mm left on either side.

<img width="840" height="490" alt="Illustration of the knight moving between two pawns" src="https://github.com/user-attachments/assets/f0fcab9e-4a89-4298-8765-20c6c4acd3d6" />

The thing is I doubt I would place every pawn exactly in the centre of its square while playing. So before making the whole board I want to try this with two pawns and a knight and see how far off centre I can place a pawn before the knight hits it.

For the hardware my first thought was to use a Raspberry Pi 5 with 8 GB of RAM. I could run Stockfish on it and also use it to figure out how to get the piece to its destination. For a move like g1 to f3 the Pi would have to work out those three small movements even though Stockfish only gives me one move.

I was thinking of using a Raspberry Pi Pico to handle the actual movement. The Pi 5 could send it the route over USB and the Pico would control the two NEMA 17 stepper motors using TMC2209 drivers. I would use GT2 belts and pulleys to move the electromagnet under the board and a MOSFET to switch it on and off.

I also need a way for the board to know when I move my piece. For now I am thinking of putting a small magnet in the base of each piece and a Hall sensor under each square. That adds up to 64 sensors so I could use four 16 channel multiplexers to read them with the Pico. One thing I still need to check is whether the electromagnet under the board will trigger the sensors as well.

**Total time spent: 3h**

## December 28, 2026: Changing the controller and sketching the movement

Earlier I was thinking of using a Pico with the Raspberry Pi. I already have the 8 GB Raspberry Pi 5 and for the controller I have now decided to go with the 38 pin ESP32-WROOM-32 DevKit. The one I looked at on Robu was listed at ₹462.

I drew the two NEMA 17 motors at right angles to each other to show how I want the electromagnet to reach any square. The idea is to move it under the piece first and only then switch it on. Otherwise it might end up dragging another piece along the way.

![Sketch guide showing the two axes and the jobs of the Pi and ESP32](Images/Journal/03/axes.svg)

The Pi will work out where the piece has to go and the ESP32 will handle the motors and read the sensors. My sketch shows the directions I need to move in. I still have to figure out the actual belt routing and check the pins before I start the circuit in KiCad.

[Planned time](JOURNAL-PLAN.md) · 1.5h

**Total time spent: ___h**

## December 28, 2026: Where does the magnet go in each piece?

I made rough sketches of all six chess pieces. The part I kept drawing in each one was the little space at the bottom for the magnet.

I want the base to sit flat on the board. If the magnet sticks out even a little then the piece could rock. If I put it too far inside the base there will be more space between it and the electromagnet underneath.

![Concept section based on the piece sketches showing the magnet pocket and playing surface](Images/Journal/04/piece-base.svg)

Before I model all six pieces in Fusion 360 I want to try just the base of a pawn. I still need to check how thick I can make the plastic and whether the pawn will follow the magnet through it.

[Planned time](JOURNAL-PLAN.md) · 1h

**Total time spent: ___h**

## December 28, 2026: Making room for the captured pieces

I drew the board from the top and left space on both sides for the pieces that get taken. White pieces go on the left and black pieces go on the right. This means the magnet has to travel outside the playing area as well.

With 50 mm squares the playing area comes to 400 mm across. In my rough sketch the whole board is 600 mm by 600 mm and about 100 mm high. That leaves 100 mm on either side for the trays including the space the frame will take up.

![Proposed layout based on the top and side views with capture trays and front controls](Images/Journal/05/layout.svg)

I drew the display and buttons on the opposite side in my first sketch and tried putting them closer to me in the dimensioned one. I have also left space for a knob. I still need to decide where the speaker goes.

My printer has a build volume of 300 × 320 × 320 mm so even the playing area by itself is too big to print in one go. One option is to split it into four 200 mm squares and print the frame separately. The first thing I want to check is whether a piece can slide across the joint without getting stuck.

[Planned time](JOURNAL-PLAN.md) · 2h

**Total time spent: ___h**
