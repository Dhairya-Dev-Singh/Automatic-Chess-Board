# Gambit · ESP32 Bridge firmware

I use the 38 pin ESP32-WROOM-32 on [Bridge Rev A](../Electronics/README.md) to drive the motors, read the sensors and light the squares. The Pi handles chess rules and sends the path over USB one straight segment at a time.

I only have desktop results so far. Motor direction, travel, pickup, speed and heat still need checking on the board.

## Build

I build from the Firmware folder with PlatformIO Core using `pio run -e bridge`. The project uses Espressif32 6.10.0 and the generic ESP32 Dev Module. On macOS or Linux I can use the local helper to keep Python and the PlatformIO cache inside the project.

```sh
./pio-local run
./pio-local device list
```

I disconnect load power before flashing. PlatformIO uploads `.pio/build/bridge/firmware.bin` with the matching bootloader and partition table. I replace PORT with the USB device from the list.

```sh
./pio-local run -t upload --upload-port PORT
.venv/bin/python tools/console.py PORT
```

The console sends PING every 350 ms and hides PONG replies. Ctrl-C sends the stop byte. End of input disarms. Opening the port can reset the ESP32. No automatic arming or homing on connection. For a separate build with Arduino-ESP32 4.0.0 installed in Arduino IDE, run `tools/arduino-build.sh`.

## Wiring before power

I follow the [wiring drawing](../Electronics/Wiring.svg), [pin list](../Electronics/Bridge/Pins.csv) and [power notes](../Electronics/README.md#power-and-bring-up). The coil needs the Bridge MOSFET and flyback circuit.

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

I send one uppercase ASCII command per line at 115200 baud, 8N1. Each line needs LF or CRLF within 500 ms and can contain up to 99 characters. I keep the heartbeat running during moves and wait for each operation to finish. If I lose a reply I stop and home again before sending another move.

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

I can repeat the [desktop checks](test/results.txt) with `./pio-local --version` then `test/run.sh` using Python 3 and a C++11 compiler. They use simulated GPIO, USB and a pySerial pseudo-terminal. They compare all sensor and pixel positions with the CSV and the GPIO map with the schematic. I still need to check real USB timing, LED signals, switch bounce, torque, limits, flash retention and magnetic interference.
