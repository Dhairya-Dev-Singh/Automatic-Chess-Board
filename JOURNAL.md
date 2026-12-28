---
title: "Automatic Chess Board"
github: "https://github.com/Dhairya-Dev-Singh/Automatic-Chess-Board"
description: "A physical chessboard that senses a player's move and moves the opponent's pieces using a magnet beneath the board."
created_at: "2026-12-27"
total_time: "9.5h"
---

# Automatic Chess Board — Development journal

> AI-assisted reference draft. Later dates mark documentation updates. Code and log images are typeset excerpts of saved files. No new simulation or hardware run was made for this update.

[29-session plan](JOURNAL-PLAN.md) · **9.5h logged** of **63.7h planned**

Entries 01–05 have confirmed times. The later entries document the [Fusion models](CAD/DESIGN.md), [KiCad designs](Electronics/README.md) and calculations recorded on 28 December. Codex helped create and check those files. The pictures are notebook photos, model views and circuit drawings. Physical tests are still open.

The 29 entries add up to **63.7h** including 9.5h logged and 54.2h estimated. The six new notes use existing software records and a desk review. Independent feedback remains open.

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

## December 28, 2026: 06. Modelling the six pieces in Fusion 360

*Scheduled for 31 Dec 2026*

The knight was the one I was worried about. Even if the base cleared the pawns what if its nose hit one of them?

The [six STL files](CAD/Pieces) all fit inside a 10 mm radius from the centre. That includes the nose and the crown of the queen. The pawn is 32.65 mm tall and the king goes up to 60 mm.

<img src="CAD/Previews/Profiles.png" width="760" alt="Six Fusion profiles with the same base width">

The pocket in the base is 8.3 mm across and 2.25 mm deep. With an 8 × 2 mm magnet that leaves just 0.15 mm on each side. I want to try one pawn before printing the other 31 pieces.

**Total time planned: 3h**

## December 28, 2026: 07. Sizing the frame

*Scheduled for 1 Jan 2027*

In my sketch I had left 100 mm on either side of the board. Looking at the top view I realised the important distance was how far the magnet had to go after it reached the h file.

The centre of h4 is 175 mm from the middle of the board. The tray is at 221 mm so the magnet needs to go another 46 mm. That leaves 79 mm from the centre of the magnet to the outside of the case.

<img src="CAD/Previews/Top.png" width="760" alt="Top view with one row of captured pieces on each side">

Some of that space goes into the carriage and the rails. I still need the actual mounting dimensions before fixing the holes.

**Total time planned: 2.5h**

## December 28, 2026: 08. Checking the carriage travel

*Scheduled for 2 Jan 2027*

The corner squares were an easy place to start. To reach h8 the magnet needs to go 175 mm right and 175 mm up. The last slot beside it is another 46 mm right and 5 mm up.

<img src="CAD/Previews/Mechanism.png" width="760" alt="Fusion view of the rails and bridge with the playing surface hidden">

The [Fusion travel check](CAD/DESIGN.md#verification-and-limits) covered 221 mm either side of the centre and 180 mm forwards and backwards. The moving parts cleared the fixed parts in that check. The cable was left out and the check didn’t compare moving parts with each other. I still need to see where the cable folds when the bridge comes all the way towards me.

**Total time planned: 3h**

## December 28, 2026: 09. Following both CoreXY belts

*Scheduled for 3 Jan 2027*

My first sketch had one motor for each direction. With CoreXY both motors stay on the frame and the two belts move the same carriage.

<img src="Images/Journal/09/belts.png" width="760" alt="Detail from the Fusion model showing the two belt paths at the rear corners">

The copper and brass colours make it easier to follow each belt around the corners. From above they look quite close together. The view I still need is from the side where the belts cross. I also need enough room to reach the tensioners once the frame is together.

**Total time planned: 3h**

## December 28, 2026: 10. Fitting the electromagnet

*Scheduled for 4 Jan 2027*

The little round part in the middle is where the electromagnet goes. The space reserved for it is 20 mm across and 19 mm tall.

<img src="Images/Journal/10/carriage.png" width="760" alt="Electromagnet and holder at the centre of the carriage">

In the first model the top of the magnet sits 5.7 mm below the playing surface. The multiplexer comes down to 4.9 mm below it. That leaves 0.8 mm between them. Even a small bend in the board could use up most of that gap.

The new PCB has the components facing up so this measurement only applies to the first model. I still need to check the holder adjustment and the wire coming out of the magnet.

**Total time planned: 2h**

## December 28, 2026: 11. Finding a route into the tray

*Scheduled for 5 Jan 2027*

Say the piece on h4 gets taken and the only free spot is at the far end of the tray. If I drag it straight towards that spot it runs into the pieces already there.

<img src="Images/Journal/11/tray.png" width="300" alt="Right hand tray beside the g and h files in the Fusion top view">

There is a gap between the h file and the tray. Their centres are 46 mm apart so a path halfway between them runs along X = 198 mm. With 20 mm pieces that leaves 3 mm on each side.

The route I want to try is to slide the captured piece 23 mm to the right then go along that gap and turn into the empty spot. [Entry 29](#december-28-2026-29-checking-the-last-capture-slot) checks the same idea with the other slots filled.

**Total time planned: 1.5h**

## December 28, 2026: 12. Closing the enclosure

*Scheduled for 6 Jan 2027*

I ended up keeping the display on my side. If I’m sitting on the white side I can reach the knob without putting my hand over the pieces. The speaker grille is on the left and the buttons are on the right.

<img src="CAD/Previews/Gambit.png" width="760" alt="Assembled Fusion model with the display and controls facing White">

With the [cover off](CAD/Previews/Mechanism.png) the electronics sit along the front. Those blocks only reserve space. The next fit check needs the actual [controller PCB](Electronics/Bridge/Bridge.step) with the ESP32 plugged in. I also need to leave room for the USB plug and the Pi cooler.

**Total time planned: 3h**

## December 28, 2026: 13. Mapping the ESP32 connections

*Scheduled for 7 Jan 2027*

I was counting how many pins I would need for 64 squares. With four multiplexers I can give all four the same address and read one square from each at the same time. That brings it down to eight GPIO pins.

<img src="Images/Journal/13/headers.png" width="560" alt="J1 and J2 from the Bridge schematic with the antenna end at the top">

GPIO25, 26, 27 and 14 select the channel. GPIO36, 39, 34 and 35 read tiles A to D. The Pi can use USB to talk to the ESP32.

The [pin list](Electronics/Bridge/Pins.csv) follows the 38 pin WROOM board. The sockets are 25.4 mm apart in KiCad. I still need to measure that distance on the actual DevKit and compare the labels on both rows.

**Total time planned: 2h**

## December 28, 2026: 14. Mapping the 64 squares

*Scheduled for 8 Jan 2027*

I expected a1 to be the first sensor. Then I noticed that the two tiles closest to me have to turn around so their wires come out towards the edge.

<img src="Electronics/Wiring.svg" width="950" alt="Wiring drawing with the Hall channel and LED index for every square">

So a1 is actually on tile D. It goes to J9 and reads on GPIO35 at channel 3. Its LED is number 48. Even on the same tile the LEDs go back and forth while the sensor numbers go left to right.

The [mapping check](Electronics/Source/check.py) found 64 different squares and every LED number from 0 to 63 exactly once in the [square list](Electronics/Squares.csv). I still want to light up the four corners first when I have the boards.

**Total time planned: 2.5h**

## December 28, 2026: 15. Controlling the motors and magnet

*Scheduled for 9 Jan 2027*

What happens if the ESP32 restarts while it’s dragging a piece?

The two TMC2209 drivers share an enable line on GPIO23. A 4.7 kΩ resistor pulls that line high so both drivers should stay disabled while the pin is floating and the logic supply is on.

<img src="Images/Journal/15/drivers.png" width="950" alt="KiCad schematic detail showing the two driver sockets and the magnet switch">

GPIO4 controls the magnet through an AO3400A. A 47 kΩ resistor pulls the gate down and the SS34 diode gives the coil current a path when the switch turns off.

That still leaves one problem. If the program freezes with GPIO4 high the resistor won’t turn the magnet off. I need to check the reset behaviour and add a timeout and a way to cut the 12 V supply.

**Total time planned: 2h**

## December 28, 2026: 16. Working out the power budget

*Scheduled for 10 Jan 2027*

I hadn’t expected the lights to take this much current. With all 64 LEDs showing white at 36 mA each the LEDs alone come to about 2.3 A. The Hall sensors add another 0.17 A using the typical current in the datasheet.

<img src="Images/Journal/16/supplies.png" width="560" alt="Separate 5 V and 12 V inputs in the Bridge schematic">

So the first estimate for the 5 V input is 2.48 A before losses and extra margin. The Pi has its own supply and powers the ESP32 over USB. The motors and magnet share the 12 V input.

I still need the motor driver input currents and the cold resistance of the magnet before choosing the 12 V supply. The [power notes](Electronics/README.md#power-and-bring-up) have the assumptions and [datasheets](Electronics/README.md#design-references).

**Total time planned: 1.5h**

## December 28, 2026: 17. Laying out the sensor PCB

*Scheduled for 11 Jan 2027*

The PCB is 199.5 mm wide but four squares take up 200 mm. I wanted to check what happens to the distance between sensors where two boards meet.

<img src="Electronics/Matrix/Matrix.png" width="760" alt="KiCad render of one 16 square sensor PCB with flat solder pads">

The last sensor is 24.75 mm from the edge. Then there’s a 0.5 mm gap and another 24.75 mm to the next sensor. That adds up to exactly 50 mm.

<img src="Images/Journal/17/copper.png" width="580" alt="Top copper exported from the Matrix KiCad layer plots">

The ten flat pads along the edge are for the wires. The [tile layout](Electronics/Matrix/Matrix.kicad_pcb) puts the LEDs 5 mm beside the sensors. The light openings need to swap sides on the two rotated tiles.

**Total time planned: 3.5h**

## December 28, 2026: 18. Checking the KiCad files

*Scheduled for 12 Jan 2027*

The first thing I wanted to check was whether all the connections in the drawing actually made it onto the PCB.

<img src="Electronics/Bridge/Bridge.png" width="760" alt="KiCad render of the controller with the ESP32 and driver sockets empty">

KiCad reported zero electrical and layout violations on both boards. There were no unconnected pads or differences between the schematics and the layouts. The controller is 151 × 83 mm and each sensor tile is 199.5 mm square. Both drill files for the mounting holes show four 3.2 mm holes per board.

The [Bridge checks](Electronics/Bridge/DRC.txt) and [Matrix checks](Electronics/Matrix/DRC.txt) only cover the design files. I still need to inspect the Gerbers in a separate viewer and fit both STEP models into the case before ordering.

**Total time planned: 1.5h**

## December 28, 2026: 19. Homing and moving one square

*Scheduled for 13 Jan 2027*

One square is 50 mm. At 40 steps per mm that comes to 2000 steps. What confused me at first was that moving straight across the board needs both motors.

The [saved trace](Firmware/test/results.txt) shows 2000 steps on each motor. Going 50 mm across and 50 mm up changes that to 4000 on A and zero on B. The simulated pulse intervals went from 8904 to 704 and back up to 12504 microseconds. I still need to measure where the carriage actually stops after homing.

![Saved firmware desktop results](Docs/Motion.png)

**Total time planned: 3h**

## December 28, 2026: 20. Reading a move from the sensors

*Scheduled for 14 Jan 2027*

What if I pick up a pawn and put it right back? The [detector example](Pi/test_game.py) starts by lifting the pawn on e2. Putting it back leaves the game alone. Moving it to e4 gives the same new position twice before the app accepts the move.

Captures are trickier. After e4 and d5 the square d5 looks occupied both before and after the capture. The useful bit is the moment when the black pawn is gone and the white one hasn’t landed yet. I still need to find out how easily the sensors can miss that gap.

![Detector input masks from the Pi source](Docs/Sensors.png)

**Total time planned: 2h**

## December 28, 2026: 21. Connecting the Pi and ESP32

*Scheduled for 15 Jan 2027*

The Pi needs to know when it can send the next move. ACK MOVE just means the ESP32 accepted this one. If the Pi switches the magnet off then the piece could stop halfway across a square.

The [serial loop](Pi/robot.py) keeps sending PING while it waits for DONE MOVE. If the reply gets lost I don’t know where the piece ended up. Sending the move again would be a guess. The saved checks used a mock port and a [pseudo-terminal](Firmware/test/results.txt). The USB cable between the two boards still needs a check.

![Serial request loop in the Pi software](Docs/Serial.png)

**Total time planned: 1.5h**

## December 28, 2026: 22. Asking Stockfish for a reply

*Scheduled for 16 Jan 2027*

The first line that caught my eye in the [terminal log](Pi/results.txt) was “Illegal or ambiguous move”. There’s no drag after it. The first drag comes after e2e4.

Stockfish 17.1 replied with d7d5 in this game. That takes the black pawn from y = 125 to y = 25. The engine was running for real and the board coordinates were simulated. A different game could get a different reply.

![Existing terminal log with simulated coordinates and live Stockfish](Docs/Stockfish.png)

**Total time planned: 2h**

## December 28, 2026: 23. Checking the knight route

*Scheduled for 17 Jan 2027*

Back to the question from my first entry. How far off centre can I leave the pawn on f2 before the knight touches it?

<img src="Images/Journal/02/knight-movement.webp" width="760" alt="Original notebook sketch of the knight passing between two pawns">

For g1 to f3 the centre of the knight travels 25 mm left then 100 mm forwards and another 25 mm left. Using the 10 mm radius from the piece models gives 5 mm of space on each side of the middle part.

The [clearance calculation](Images/Journal/23/knight-clearance.csv) shifts the f2 pawn towards g2 by 1 mm at a time. At 3 mm there’s only 2 mm left. At 5 mm the pieces touch. At 6 mm they overlap by 1 mm.

A Hall sensor can tell me the pawn is on f2 but it can’t tell me how well I centred it. I still need to decide when the software should stop and ask me to straighten a piece.

**Total time planned: 3.5h**

## December 28, 2026: 24. Replaying a short game

*Scheduled for 18 Jan 2027*

After e4 e5 Nf3 Nc6 Bc4 Nf6 I can castle. It takes one move in the game history but the board has to move two pieces. The [saved example](Pi/test_game.py) checks for two drags and reads the PGN back to compare positions.

The shorter game e4 d5 exd5 puts a captured pawn in the right tray at x = 221 mm. Reset needs to bring that pawn back too. Both examples passed in the [desktop record](Pi/results.txt). The tray has no sensors so the real board still depends on each piece staying where it was put.

![Existing desktop results for castling and capture](Docs/Replay.png)

**Total time planned: 3h**

## December 28, 2026: 25. Checking the parts list

*Scheduled for 19 Jan 2027*

The first thing to watch out for in the parts list is that the drawing only shows one sensor board. I need four of them.

<img src="Electronics/Matrix/Matrix.png" width="760" alt="One of the four identical sensor boards counted in the parts list">

That makes 64 Hall sensors, 64 LEDs and four multiplexers. Each tile also has 33 small 100 nF capacitors. That’s 132 just for the tiles. The [PCB parts list](Electronics/Board-BOM.csv) has separate columns for one board and the full set.

I already have the Raspberry Pi 5 so I counted it in the [full budget](Docs/Budget.md) and took it out of what I still need to spend. The three rails alone came to ₹19,692. I want to check how far the carriage can actually travel before buying them.

**Total time planned: 1.5h**

## December 28, 2026: 26. Reviewing the assembly

*Scheduled for 20 Jan 2027*

I had drawn the last slot right at the edge of travel. Then I checked what happens after homing. The carriage backs away from the switch by 3 mm. With the example settings that puts the left limit at −218 mm and the tray at −221 mm. That leaves the whole left row out of reach.

The [review notes](Docs/Review.md) also show just 0.7 mm under the proposed sensor stack. I need to check the actual board and cable clearance before settling on the mount. This was a desk review. I still need another builder to go through it.

![Fusion view of the drive and tray area](CAD/Previews/Mechanism.png)

**Total time planned: 1.5h**

## December 28, 2026: 27. Checking the printed seams

*Scheduled for 21 Jan 2027*

The 600 mm case won’t fit on my printer so the deck, walls and floor are split into smaller parts in [PanelCuts](CAD/PanelCuts.f3d).

<img src="Images/Journal/05/dimensions.webp" width="760" alt="Original dimensions used to divide the deck into printable sections">

The [dimensions from the 31 panel and surface STLs](Images/Journal/27/panel-sizes.csv) put the longest horizontal side at 222 mm. A field panel measures 199.95 mm across. That leaves about 50 mm on either side if it’s centred along the 300 mm side of the bed.

The part I’m more worried about is the join. Two panels can fit on the printer separately and still leave a small step when they meet. I want to check the brim in the slicer and slide a pawn over a sample joint in both directions.

**Total time planned: 2h**

## December 28, 2026: 28. Checking magnetic interference

*Scheduled for 22 Jan 2027*

The magnet that moves a piece could also make an empty square look occupied. The closest it gets to a sensor is when it passes directly underneath the centre of a square.

<img src="CAD/Previews/Exploded.png" width="480" alt="Exploded Fusion view showing the sensor layer between the deck and the magnet">

With the new tile facing up I need space above it for the components. If I allow 1.4 mm for that space then the 2 mm deck and 1.6 mm PCB bring the underside down to 5 mm below the surface. The pole is at 5.7 mm. That leaves 0.7 mm of mechanical clearance before anything bends.

That gap tells me how close the parts get. It doesn’t tell me what the sensor will read. I still need to compare an empty square with the carriage parked away, directly underneath and switched on. Then I can repeat it with a pawn.

**Total time planned: 2h**

## December 28, 2026: 29. Checking the last capture slot

*Scheduled for 23 Jan 2027*

For the last slot I wanted to see if I could get a piece all the way from h4 to the top of the right tray without moving anything else.

<img src="Images/Journal/29/corner.png" width="760" alt="Upper right capture slots beside h8 in the Fusion top view">

The [route calculation](Images/Journal/29/slot-clearance.csv) uses 20 mm circles. It leaves one tray slot free at a time and fills the other 15. It also puts a piece on every other square along the nearest file. The starting square is h4 on the right and a4 on the left.

On the right the piece goes out to X = 198 mm then along the gap to the height of the free slot and finally across to X = 221 mm. The left side mirrors that route. The smallest gap was 3 mm for all 32 destinations. Going straight from h4 to the top slot would hit another piece.

The last slot is right at the proposed travel limit. There’s no extra travel there to correct for a misplaced stop. I still need to check the real carriage and cable at that corner.

**Total time planned: 1.2h**
