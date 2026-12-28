# gambit · esp32 bridge firmware

i chose the 38 pin ESP32-WROOM-32 for the [Bridge controller](../Electronics/README.md). the pi works out the route and sends it over USB one straight section at a time

i have desktop results for the code. i still need to check motor direction, travel, pickup, speed and heat on the board

## build

i use PlatformIO with Espressif32 6.10.0 and the generic ESP32 Dev Module. from the Firmware folder i can run `pio run -e bridge` or use the helper below on macOS or Linux

```sh
./pio-local run
./pio-local device list
```

i disconnect load power before flashing. PlatformIO uploads `.pio/build/bridge/firmware.bin` with the matching bootloader and partition table. i replace PORT with the USB device from the list

```sh
./pio-local run -t upload --upload-port PORT
.venv/bin/python tools/console.py PORT
```

the console sends `PING` every 350 ms and hides `PONG` replies. i use Ctrl-C to send the stop byte. closing the input disarms the board

opening the port can reset the esp32. it won’t arm or home on its own. for Arduino-ESP32 4.0.0 i can use `tools/arduino-build.sh`

## wiring before power

i follow the [wiring drawing](../Electronics/Wiring.svg), [pin list](../Electronics/Bridge/Pins.csv) and [power notes](../Electronics/README.md#power-and-bring-up). the coil needs the Bridge MOSFET and flyback circuit

- **J5 is reserved for stop.** Use an isolated normally closed contact between pin 2 (GPIO21, labelled SDA) and pin 4 (GND). an open circuit latches ESTOP. pins 1 and 3 stay unused. the firmware does not run I²C on J5. do not connect load voltage to any GPIO.
- provide a separate physical disconnect for 12 V motor and coil power. the J5 interrupt requests immediate off through GPIO4 low and GPIO23 high. software, the USB stop and the 4 s coil deadline cannot protect against a failed MCU or a shorted transistor.
- J3 and J4 take normally open X-min and Y-min switches to ground on GPIO32 and GPIO33. no independent maximum switches are present. A broken min-switch wire looks like an unpressed switch. A seek can hit a physical obstruction before the software travel bound.
- A uses STEP/DIR 16/17 and B uses 18/19. shared enable is active low on 23. check driver orientation, standalone straps, winding pairs and current limits before running with motors attached.
- J6–J9 connect A–D. S0–S3 use GPIO25/26/27/14. read lines use external pull-ups on the Matrix boards and GPIO36/39/34/35. GPIO13 drives the AHCT buffer and 64 GRB pixels. the intensity cap reduces demand but cannot replace current limiting.

## calibration and bring-up

1. with load power disconnected check STATUS, manually actuate each min switch and verify LIM changes from 00 to 10 or 01. open the stop contact and verify ESTOP. closing the contact alone must not restart anything. confirm enable and magnet pin levels during boot and reset.
2. set the motion scale and limits from measurements. with a belt drive, nominal steps/mm = motor full steps per revolution × microsteps per full step ÷ (belt pitch in mm × pulley teeth). for example 200 × 8 ÷ (2 × 20) gives 40. verify the actual pulley, belt and driver.
3. with the board disarmed use `CAL sx sy xSwitch ySwitch xMax yMax signA signB`. distances are mm relative to the board centre. X increases toward h, Y toward rank 8. signs are 1 or -1. example for **simulation only** is `CAL 40 40 -221 -180 221 180 1 1`. nothing is preconfigured on a fresh board. CAL without arguments reads flash. scales must be 10–160, switch coordinates −300 to −178 and upper limits 175–300. set upper limits within verified usable travel. the firmware adds a 3 mm release margin at the minimum ends. the example therefore cannot reach the leftmost tray or bottom slot. do not extend travel just to accept a command.
4. check direction with unloaded motors first. the CoreXY transform is A = X + Y and B = X − Y in calibrated steps. confirm negative X and negative Y travel toward the corresponding switches before coupling the belts. verify the stop disconnect and keep it accessible.
5. send RESET after a fault, then ARM and HOME. wait for DONE HOME. each axis releases an already active switch, seeks the minimum, backs away, slowly reapproaches and pulls off 3 mm. the switch must be stable for 8 ms. search is limited to the configured span plus 5 mm. release and second approach are limited to 6 mm each. the overall timeout is 120 s. A fault invalidates position.
6. check one short unloaded absolute move from the reported home position. measure actual travel along each axis. with power to the loads isolated and the controller disarmed, use e.g. `TRIM X 50 49.5` if 50 mm commanded produced 49.5 mm. this saves old scale × commanded / measured in NVS. the ratio must be 0.8–1.2. investigate larger errors mechanically. re-home and verify both axes. do not write calibration repeatedly during play.
7. test one tile and one dim pixel, then all four. verify a1, h1, a8 and h8 against [Squares.csv](../Electronics/Squares.csv). test the magnet separately only after confirming the actual switch circuit, coil rating, duty cycle and temperature. A maximum pulse duration does not limit cumulative heating.

## usb protocol

i send one uppercase ASCII command per line at 115200 baud, 8N1. each line needs LF or CRLF within 500 ms and can contain up to 99 characters. i keep the heartbeat running during moves and wait for each operation to finish. if i lose a reply i stop and home again before sending another move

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

the line planner synchronises motor pulses with integer error accumulation. requested path acceleration is 80 mm/s² with an 8,000 pulse/s ceiling per motor. the polling scheduler can run slower under load. DONE reports commanded pulses, with no encoder feedback. A limit during normal travel or a 30 s idle period while armed disables the drivers and requires a new home. coil timeout also aborts motion. long drags need validation against this limit. software stop leaves the last pixel display unchanged

i use `SCAN` with the magnet off and the carriage parked away from the pieces. the controller waits 100 µs per address and needs four matching sweeps. motion, an active coil or changing readings give `ERR UNSTABLE`

the result tells me which squares are occupied. i need the game history to work out which piece moved

## verification

i can repeat the [desktop checks](test/results.txt) with `./pio-local --version` then `test/run.sh` using Python 3 and a C++11 compiler. they use simulated GPIO, USB and a pySerial pseudo-terminal. they compare all sensor and pixel positions with the CSV and the GPIO map with the schematic. i still need to check real USB timing, LED signals, switch bounce, torque, limits, flash retention and magnetic interference
