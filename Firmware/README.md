# Gambit · ESP32 Bridge firmware

Standalone motion, sensing and lighting for the **38-pin ESP32-WROOM-32** on [Bridge Rev A](../Electronics/README.md). The Pi sends absolute waypoints over USB. The firmware handles individual straight segments. Chess rules, move recognition, collision avoidance and waypoint selection belong on the Pi.

**Bench prototype.** The build and desktop tests do not establish correct motor polarity, mechanical clearance, magnetic pickup, actual speed or thermal limits. No physical board was connected during development.

## Build

From this directory use PlatformIO Core with `pio run -e bridge`. The project pins Espressif32 6.10.0 and the generic ESP32 Dev Module. The local helper below sets up an isolated Python environment and PlatformIO cache on macOS or Linux.

```sh
./pio-local run
./pio-local device list
```

The application is written to `.pio/build/bridge/firmware.bin`. Use PlatformIO upload so the bootloader and partition table go to the matching offsets. Disconnect load power for initial flashing. Replace PORT with the actual USB serial device.

```sh
./pio-local run -t upload --upload-port PORT
.venv/bin/python tools/console.py PORT
```

The console sends PING every 350 ms and hides PONG replies. Ctrl-C sends the stop byte. End of input disarms. Opening the port can reset the ESP32. No automatic arming or homing on connection. For a separate build with Arduino-ESP32 4.0.0 installed in Arduino IDE, run `tools/arduino-build.sh`.

## Wiring before power

Use [Wiring.svg](../Electronics/Wiring.svg) and check the exact [header pinout](../Electronics/Bridge/Pins.csv). The magnet must use the Bridge MOSFET and flyback circuit. Follow the [power and thermal checks](../Electronics/README.md#power-and-bring-up).

- **J5 is reserved for stop.** Use an isolated normally closed contact between pin 2 (GPIO21, labelled SDA) and pin 4 (GND). An open circuit latches ESTOP. Pins 1 and 3 stay unused. The firmware does not run I²C on J5. Do not connect load voltage to any GPIO.
- Provide a separate physical disconnect for 12 V motor and coil power. The J5 interrupt requests immediate off through GPIO4 low and GPIO23 high. Software, the USB stop and the 4 s coil deadline cannot protect against a failed MCU or a shorted transistor.
- J3 and J4 take normally open X-min and Y-min switches to ground on GPIO32 and GPIO33. No independent maximum switches are present. A broken min-switch wire looks like an unpressed switch. A seek can hit a physical obstruction before the software travel bound.
- A uses STEP/DIR 16/17 and B uses 18/19. Shared enable is active low on 23. Check driver orientation, standalone straps, winding pairs and current limits before running with motors attached.
- J6–J9 connect A–D. S0–S3 use GPIO25/26/27/14. Read lines use external pull-ups on the Matrix boards and GPIO36/39/34/35. GPIO13 drives the AHCT buffer and 64 GRB pixels. The intensity cap reduces demand but cannot replace current limiting.

## Calibration and bring-up

1. With load power disconnected check STATUS, manually actuate each min switch and verify LIM changes from 00 to 10 or 01. Open the stop contact and verify ESTOP. Closing the contact alone must not restart anything. Confirm enable and magnet pin levels during boot and reset.
2. Set the motion scale and limits from measurements. With a belt drive, nominal steps/mm = motor full steps per revolution × microsteps per full step ÷ (belt pitch in mm × pulley teeth). For example 200 × 8 ÷ (2 × 20) gives 40. Verify the actual pulley, belt and driver.
3. With the board disarmed use `CAL sx sy xSwitch ySwitch xMax yMax signA signB`. Distances are mm relative to the board centre. X increases toward h, Y toward rank 8. Signs are 1 or -1. Example for **simulation only** is `CAL 40 40 -221 -180 221 180 1 1`. Nothing is preconfigured on a fresh board. CAL without arguments reads flash. Scales must be 10–160, switch coordinates −300 to −178 and upper limits 175–300. Set upper limits within verified usable travel. The firmware adds a 3 mm release margin at the minimum ends. The example therefore cannot reach the leftmost tray or bottom slot. Do not extend travel just to accept a command.
4. Check direction with unloaded motors first. The CoreXY transform is A = X + Y and B = X − Y in calibrated steps. Confirm negative X and negative Y travel toward the corresponding switches before coupling the belts. Verify the stop disconnect and keep it accessible.
5. Send RESET after a fault, then ARM and HOME. Wait for DONE HOME. Each axis releases an already active switch, seeks the minimum, backs away, slowly reapproaches and pulls off 3 mm. The switch must be stable for 8 ms. Search is limited to the configured span plus 5 mm. Release and second approach are limited to 6 mm each. The overall timeout is 120 s. A fault invalidates position.
6. Check one short unloaded absolute move from the reported home position. Measure actual travel along each axis. With power to the loads isolated and the controller disarmed, use e.g. `TRIM X 50 49.5` if 50 mm commanded produced 49.5 mm. This saves old scale × commanded / measured in NVS. The ratio must be 0.8–1.2. Investigate larger errors mechanically. Re-home and verify both axes. Do not write calibration repeatedly during play.
7. Test one tile and one dim pixel, then all four. Verify a1, h1, a8 and h8 against [Squares.csv](../Electronics/Squares.csv). Test the magnet separately only after confirming the actual switch circuit, coil rating, duty cycle and temperature. A maximum pulse duration does not limit cumulative heating.

## USB protocol

115200 baud, 8N1. One uppercase ASCII command per LF terminated line, optionally CRLF. At most 99 characters. Finish each line within 500 ms. Send one operation at a time, with heartbeats continuing during moves. Stop and re-home after an uncertain result. Never blindly resend a motion command.

| Command | Effect or reply |
| --- | --- |
| `STATUS` | State, armed, homed, busy, coil, X/Y **steps**, X/Y switch bits, stop input and calibration validity. X/Y are valid only after homing while idle. |
| `PING` | PONG. Send at least every 500 ms while armed. Only PING refreshes the 1.5 s link deadline after ARM. |
| `!` or `STOP` | Latch stop, disable drivers, cut magnet and invalidate home. The byte ! acts immediately on receipt and discards through LF. |
| `DISARM` | Disable outputs and forget home. An existing fault stays latched. |
| `RESET` | Clear the fault while disarmed with stop contact closed. |
| `CAL`, `TRIM` | Disarmed only. See calibration above. |
| `ARM` | Require valid saved calibration and closed stop loop. Drivers stay disabled until HOME. |
| `HOME` | ACK HOME then DONE HOME or FAULT. X before Y. Magnet must be off. |
| `MOVE x y speed` | Absolute mm and 1–60 mm/s. ACK MOVE then DONE MOVE or FAULT. No motion queue. |
| `MAG 1`, `MAG 0` | Enable only while homed and idle. Off accepted during motion. Repeating ON does not extend the 4 s deadline. |
| `SCAN` | BOARD followed by 16 hex digits. Bit 0 is a1, bit 7 h1, bit 63 h8. 1 means field detected. |
| `LED index r g b` | Set one square. Index uses the same 0–63 order as SCAN. Intensities are integers 0–32. |
| `DARK` | Clear pixels. LED updates require idle motion, no fault and magnet off. |

The line planner synchronises motor pulses with integer error accumulation. Requested path acceleration is 80 mm/s² with an 8,000 pulse/s ceiling per motor. The polling scheduler can run slower under load. DONE reports commanded pulses, with no encoder feedback. A limit during normal travel or a 30 s idle period while armed disables the drivers and requires a new home. Coil timeout also aborts motion. Long drags need validation against this limit. Software stop leaves the last pixel display unchanged.

SCAN waits for four matching sweeps with 100 µs mux settling per address. It returns ERR UNSTABLE during motion, while the coil is active or while readings change. Park the carriage away from the field to check for magnetic interference. The bit mask does not identify pieces or distinguish capture history.

## Verification

Run `test/run.sh` after `./pio-local --version` with Python 3 and a C++11 compiler. The console test uses a pseudo-terminal with pySerial. It runs the production state machine with simulated GPIO and USB, checks every Hall input and pixel against the CSV and compares the GPIO definitions with the Bridge schematic export. [Recorded desktop results](test/results.txt) are simulated. Real USB timing, RMT signalling, switch bounce, motor torque, limits, ESP32 flash retention and electromagnetic behaviour still need bench tests.
