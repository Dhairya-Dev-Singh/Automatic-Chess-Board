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

*Reference photos of the board and its underside by [TeaTimeIroh](https://github.com/TeaTimeIroh/AutomatedChessboard)*

Moving a pawn seemed simple enough. Then I thought about the knight. How do I get it out when there is a whole row of pawns in front of it?
So i am figuring it out....

**Total time spent: 1.5h**

## December 27, 2026: Figuring out how to move the knight and selecting the hardware

So what if I just slide the knight through the gap between two pawns?

Say I want to move my knight from g1 to f3 on the very first move. If I take it straight ahead I will hit the pawn on g2. So I could move it half a square to the left towards the bishop and then take it straight up along the line between the f2 and g2 pawns. Once it gets past them I just have to move it another half a square to the left to reach f3.

Now the question was how much space would I actually have between the pawns. If I make each square 50 mm wide and give each pawn a 20 mm base there would be a 30 mm gap between them. With a 20 mm base on the knight as well I would have 5 mm left on either side.

![Proposed knight path from g1 to f3 with 5 mm clearance on each side](Images/Journal/02/knight-route.svg)

The thing is I doubt I would place every pawn exactly in the centre of its square while playing. So before making the whole board I want to try this with two pawns and a knight and see how far off centre I can place a pawn before the knight hits it.

For the hardware my first thought was to use a Raspberry Pi 5 with 8 GB of RAM. I could run Stockfish on it and also use it to figure out how to get the piece to its destination. For a move like g1 to f3 the Pi would have to work out those three small movements even though Stockfish only gives me one move.

I was thinking of using a Raspberry Pi Pico to handle the actual movement. The Pi 5 could send it the route over USB and the Pico would control the two NEMA 17 stepper motors using TMC2209 drivers. I would use GT2 belts and pulleys to move the electromagnet under the board and a MOSFET to switch it on and off.

I also need a way for the board to know when I move my piece. For now I am thinking of putting a small magnet in the base of each piece and a Hall sensor under each square. That adds up to 64 sensors so I could use four 16 channel multiplexers to read them with the Pico. One thing I still need to check is whether the electromagnet under the board will trigger the sensors as well.

**Total time spent: 3h**
