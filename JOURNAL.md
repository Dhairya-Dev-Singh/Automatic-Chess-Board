---
title: "Automatic Chess Board"
github: "https://github.com/Dhairya-Dev-Singh/Automatic-Chess-Board"
description: "A physical chessboard that senses a player's move and moves the opponent's pieces using a magnet beneath the board."
created_at: "2026-12-27"
total_time: "0h"
---

# Automatic Chess Board — Development journal

## December 27, 2026: Project concept, requirements and initial architecture

While thinking of what to make next I had two ideas in mind. One was a desktop 3D scanner and the other was an automatic chess board. What I liked about the chess board was that I could play against a computer and still sit down with an actual chess board. I wanted to move my pawn and see the other pawn move on its own without having to enter my move on a laptop.

<img src="https://raw.githubusercontent.com/TeaTimeIroh/AutomatedChessboard/main/docs/images/final_angled-view_20260501_181239.jpg" alt="A finished automatic chess board with the pieces set up" width="540">

*Reference photo from [TeaTimeIroh’s AutomatedChessboard](https://github.com/TeaTimeIroh/AutomatedChessboard/blob/main/docs/images/final_angled-view_20260501_181239.jpg)*

So the first thing I had to figure out was how to move the pieces. I thought of using an electromagnet under the board and moving it around using two motors. The idea is to use a CoreXY mechanism similar to what some 3D printers use. So instead of moving a print head around I would be moving the magnet.

<img src="https://raw.githubusercontent.com/TeaTimeIroh/AutomatedChessboard/main/docs/images/final_gantry-underside_20260429_174129.jpg" alt="The CoreXY mechanism underneath the chess board" width="540">

*Reference photo from [TeaTimeIroh’s AutomatedChessboard](https://github.com/TeaTimeIroh/AutomatedChessboard/blob/main/docs/images/final_gantry-underside_20260429_174129.jpg)*

Moving a pawn seemed simple enough. Then I thought about the knight. How do I get it out when there is a whole row of pawns in front of it?

One way I could do this is by sliding the knight between two pawns. If I make each square 50 mm wide and the base of each piece 20 mm wide I would have 5 mm of space on either side of the knight. That is assuming I place both pawns exactly in the centre of their squares. So I want to try this out with just three pieces first.

I decided to go with a Raspberry Pi 5 with 8 GB of RAM and an ESP32 DevKit. The Pi will run Stockfish and figure out which path the piece should take. The ESP32 will control the motors and the electromagnet and read the Hall sensors under the squares.

For my first test I want to move my pawn from e2 to e4 and have the board move the black pawn from e7 to e5. I will keep the reply fixed for now so I can repeat the same test. With 50 mm squares that gives me a straight 100 mm move to start with.

<!-- Add your own progress photo and actual session time when available. -->

**Total time spent: pending**
