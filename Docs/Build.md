# Assembly and commissioning guide

Design prototype only. Resolve the [review findings](Review.md) first. These instructions describe future work. No successful physical assembly is claimed.

## Mechanical sequence

1. Open [Gambit](../CAD/Gambit.f3d) and [exploded view](../CAD/Previews/Exploded.png). Locate White at the controls. Mark the field centre as zero and a1 at (−175, −175) mm. Check the actual guide stroke, pulley planes and panel joints. Design rigid seam supports and removable fasteners before printing a full case.
2. Use [print counts](Print.csv) and [orientation notes](../CAD/DESIGN.md). Start with two adjacent sections, a square and one pawn. Check the 8.3 × 2.25 mm pocket against an 8 × 2 mm magnet. Keep magnets secured. Confirm attraction with a consistent pole orientation before bonding and sealing. Keep the base flush.
3. Dry-fit floor sections A1 through C3. Square the frame by matching diagonals. Mount parallel side guides and the cross guide. With power isolated move the empty carriage by hand through the intended range. Leave room for the cable loop and end stops. Align pulleys and idlers with each belt plane using the [drive view](../CAD/Previews/Mechanism.png). Clamp the belt ends and balance tension without twisting the bridge.
4. Fit the X and Y minimum switches before the mechanical stops. Mount the pole below the field. Leave the lid removable. Check the full path beneath all four tiles and tray slots with the actual wire loops. Reject any contact or binding.
5. Arrange four field substrates and 32 squares per colour on 50 mm centres with a1 dark. Join the four half trays into two rows of 16. Keep all seams level. Fit walls and front panel only after verifying connector access, airflow and service clearance.

## Electronics with all supplies disconnected

Use the [wiring drawing](../Electronics/Wiring.svg), [pin list](../Electronics/Bridge/Pins.csv) and [power notes](../Electronics/README.md#power-and-bring-up). Populate one Bridge and initially one Matrix. Check IC pin 1, LED direction, D1 stripe toward VM and electrolytic polarity. Inspect for shorts before inserting modules. Use the specified standalone TMC2209 pinout. Confirm winding pairs on J10 and J11 and connect the coil to J12. Never unplug a powered motor.

Wire NO minima to J3/J4 and isolated NC stop to J5 pins 2 and 4. Fit a separate accessible 12 V disconnect. Route J6–J9 to Matrix A–D, pin 1 to TP1 through pin 10 to TP10. Secure looms away from the carriage. Follow [Squares.csv](../Electronics/Squares.csv) for orientation. Keep Pi USB-C, J13 5 V and J14 12 V positive feeds separate with common returns. Pin 1 is positive on both input blocks. Get branch protection, supply ratings and polarity reviewed before applying power.

## Install

From the checkout with motor and coil power isolated, attach the ESP32 over a USB data cable. Replace PORT with the device shown by PlatformIO.

```sh
cd Firmware
./pio-local run
./pio-local device list
./pio-local run -t upload --upload-port PORT
.venv/bin/python tools/console.py PORT
```

On Raspberry Pi OS start at the repository root in a second shell.

```sh
cd Pi
sudo apt update
sudo apt install stockfish python3-venv
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
ls /dev/serial/by-id/
```

## Calibrate before play

1. Keep the loads isolated. Use the console for heartbeats. Read `STATUS`. Each switch should change LIM from 00 to 10 or 01. Opening J5 must latch ESTOP. Closing it must leave motion disabled.
2. Measure the switch positions and usable upper limits from the centre. Calculate steps/mm as full steps × microsteps divided by belt pitch × tooth count in parentheses. For 200 × 8 / (2 × 20) this is 40. With outputs disarmed enter `CAL sx sy xSwitch ySwitch xMax yMax signA signB` using measured values. Read back with `CAL`. Account for 3 mm pull-off.
3. Follow the [direction and homing procedure](../Firmware/README.md#calibration-and-bring-up) before coupling belts. Only after the electrical and mechanical checks, clear resolved faults with `RESET`, then `ARM` and `HOME`. Wait for `DONE HOME`. Start unloaded and keep the disconnect accessible.
4. Measure a short absolute move within verified travel. Disarm and isolate loads before correction. For a commanded 50 mm and measured 49.5 mm use `TRIM X 50 49.5`. Repeat for Y with actual measurements and home again. Validate corners, switches and tray limits before attaching pieces.
5. With the coil off compare `SCAN` to the square map. Check a1 using `LED 0 1 0 0` then `DARK`. Commission one tile before adding the other three. Verify pickup, release, thermal limits and nearby sensor behaviour separately before play.

Close the console before opening the [Pi application](../Pi/README.md#physical-mode). From Pi use `.venv/bin/python main.py --engine /usr/games/stockfish --port /dev/serial/by-id/DEVICE` with the actual device only after commissioning. Start with standard placement and empty trays. Defer [boot startup](../Pi/README.md#start-at-boot) until supervised operation is reliable.

## Troubleshooting

- **No USB reply** — Close competing serial programs. Check data cable, device permissions and 115200 baud. A port open can reset the ESP32.
- **ESTOP or link fault** — Isolate loads. Inspect J5 and heartbeat traffic. Correct the cause before reset and homing. Never bypass the stop.
- **Diagonal drift or wrong axis** — Check motor pairs, driver straps, belt tension and signs. A pure X move should produce equal counts on both motors.
- **Unstable scan** — Park away from pieces with magnet off. Check tile order, grounding and the 5 V drop. A capture needs an observable empty interval.
- **Unreachable tray or dropped piece** — Stop and restore the board and trays manually. Check travel, seams, magnetic gap and coil deadline. Avoid retrying an uncertain move.
- **Engine missing** — Check the Stockfish executable path and installed weights. Launch under the same account used for setup.
