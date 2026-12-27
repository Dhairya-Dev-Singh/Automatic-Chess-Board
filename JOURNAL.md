---
title: "Automatic Chess Board"
github: "https://github.com/Dhairya-Dev-Singh/Automatic-Chess-Board"
description: "A physical chessboard that senses a player's move and moves the opponent's pieces using a magnet beneath the board."
created_at: "2026-12-27"
total_time: "0h"
---

# Automatic Chess Board — Development journal

## December 27, 2026: Project concept, requirements and initial architecture

**Phase 1 · Entry 01 · Planning draft**

The goal is to play against Stockfish on a physical board without entering moves on a laptop. The first demonstration will be one complete turn. White plays **e2 → e4** by hand. The board detects the move and slides Black’s pawn from **e7 → e5**. For this test the reply is fixed so the same movement can be repeated. Later, Stockfish will choose the reply.

### How the board should respond

| Step | What to check |
| --- | --- |
| Detect | Lifting the pawn leaves e2 empty. The board waits for placement before interpreting the move. |
| Validate | Once e4 is occupied, the Pi checks the move against the game position. An illegal move such as e2 → e5 must leave the motors idle. |
| Move | The carriage travels to e7 with the magnet off, engages the pawn, moves to e5 and releases it. |
| Verify | After the magnet moves clear, e7 should be empty and e5 occupied. All other squares should match the position before Black’s reply. A mismatch pauses play for correction. |

### Initial architecture

```mermaid
flowchart TD
    S[Hall sensors and multiplexers] -->|Square occupancy| E[ESP32 DevKit]
    E -->|USB serial · readings and status| P[Raspberry Pi 5 · 8 GB]
    P -->|USB serial · planned moves| E
    P <--> C[Chess rules and Stockfish]
    E --> D[Two stepper drivers]
    D --> X[CoreXY carriage]
    E --> M[Magnet driver and electromagnet]
    L[Homing switches] --> E
```

The Pi keeps the game position and plans a route. The ESP32 coordinates the two motors, switches the magnet and reports sensor readings. The controller choices are settled. The exact ESP32 board variant, sensor layout and magnet still need verification.

### First calculation

With 50 mm squares, the playing area is **400 × 400 mm**. Taking the lower-left corner of a1 as the origin and measuring toward h1 and a8, the centre of e7 is (225, 325) mm and e5 is (225, 225) mm. The carriage must pull the pawn **100 mm** straight down the file.

A harder test is sliding between two occupied squares. With centred pieces and 20 mm diameter bases, the nominal gap on each side of the moving piece is **25 − 10 − 10 = 5 mm**. A piece placed 3 mm off-centre toward the path leaves just 2 mm on that side. A small grid test should check for contact and magnetic interference before the piece dimensions are fixed.

### What remains open

A sensor reports whether a square is occupied. It cannot identify the piece. During a capture the destination may be occupied both before and after the move, so the next design task is to sketch the sequence of lifts and placements and decide when the board should ask the player for confirmation.

<!-- Add your own session notes and a photo or screenshot of your work here.
     Record the actual session duration below and update total_time above. -->

**Total time spent: pending**
