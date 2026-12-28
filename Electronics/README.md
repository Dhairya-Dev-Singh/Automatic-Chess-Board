# gambit electronics · rev a

i split the 400 × 400 mm playing area into four Matrix boards. one Bridge controller connects all four to the esp32

i used my sketches and the [Fusion model](../CAD/DESIGN.md) as a starting point for the KiCad 10 layout. i still need to check the fit with real parts

[Wiring drawing](Wiring.svg) · [Square map](Squares.csv) · [PCB parts and quantities](Board-BOM.csv) · [Power and bring-up](#power-and-bring-up)

![Wiring diagram with the four tile positions, Hall channels and LED indices](Wiring.svg)

## bridge · one controller

[KiCad project](Bridge/Bridge.kicad_pro) · [Schematic PDF](Bridge/Bridge.pdf) · [Connector and pin list](Bridge/Pins.csv) · [STEP](Bridge/Bridge.step) · [Gerbers and drills for review](Bridge/Bridge-review.zip)

![Bridge with empty driver and ESP32 sockets](Bridge/Bridge.png)

i left four 3.2 mm holes on the 151 × 83 mm controller with centres 4 mm from each edge. the STEP file shows the sockets. i still need to fit the DevKit, drivers, heatsinks and plugs under the lid with room for the USB cable and no metal near the antenna

- **J1 and J2** take two 19-way sockets on 2.54 mm pitch. row centres are **25.40 mm apart**. with the antenna up, the upper left pin is 3V3 and the upper right is GND. compare every pin to the purchased 38-pin WROOM-32 board. the listing photo alone cannot establish row spacing or pinout. VIN is deliberately open. the Pi powers the DevKit via USB and runs the game, interface and engine.
- **J3 and J4** connect X and Y dry contacts to GPIO32 and GPIO33. each has a 10 kΩ pull-up and 100 nF filter. A closed contact reads low. use a travel timeout and check for disconnected switches.
- **J5** exposes 3V3, SDA on GPIO21, SCL on GPIO22 and ground. the [ESP32 firmware](../Firmware/README.md) reserves pin 2 (GPIO21) and pin 4 (GND) for an isolated normally closed stop contact. an open circuit trips the firmware stop. leave pins 1 and 3 unused. do not connect an I²C peripheral with this configuration. the display, dial, buttons and speaker are separate Pi-side peripherals. their exact interfaces remain open.
- **J6 through J9** take ten-pin JST PH plugs. fit four straight-through leads from pin 1 to TP1 through pin 10 to TP10. check pin numbering at both ends. clamp the loom to the enclosure and keep solder joints clear of the moving mechanism.
- **A1 and A2** each take two eight-way sockets, 12.7 mm apart. install only modules matching the [Watterott v2 top view](https://learn.watterott.com/silentstepstick/pinconfig/tmc2209/tmc2209_v2.png). EN and VM go at the marked ends. GPIO23 controls both enables with a 4.7 kΩ pull-up to disable them when logic is powered and the GPIO floats. GPIO16/17 drive STEP/DIR A and GPIO18/19 drive STEP/DIR B. MS1 and MS2 are low for 1/8 steps on the reference module. pins 4–6 stay open for standalone operation. no UART traces.
- **J10 and J11** take motors A and B. check the winding pairs with the motor disconnected. pins 1–2 form one pair and 3–4 the other. A and B are coupled motors in CoreXY.
- **J12** pin 1 is VM. pin 2 returns through Q1. GPIO4 drives its gate through 100 Ω with a 47 kΩ pull-down. D1 is the flyback path with its stripe toward VM. confirm the actual SS34 is the SMA package. check Q1 and D1 temperatures and switch transients with the intended cable and duty cycle. A pull-down alone cannot stop an output stuck high.

## matrix · four interchangeable tiles

[KiCad project](Matrix/Matrix.kicad_pro) · [Schematic PDF](Matrix/Matrix.pdf) · [Pin list](Matrix/Pins.csv) · [STEP](Matrix/Matrix.step) · [Gerbers and drills for review](Matrix/Matrix-review.zip)

![Matrix tile with four rows of Hall sensors and pixels](Matrix/Matrix.png)

i plan to mount all four tiles facing up. from White’s side the pads on A and B face rank 8. i turn C and D 180° so their pads face rank 1. the tile centres are at X and Y = ±100 mm. each 199.5 mm tile leaves a 0.5 mm seam. the sensors start 24.75 mm from the edges at 50 mm intervals. the four 3.2 mm holes sit 5.75 mm in from the edges

my original Fusion model put some parts underneath. on the PCB the LEDs face the pieces. i need room above the board for the tallest part, solder and wiring. the light openings go 5 mm to the right of the sensors on A and B and to the left on C and D. i need to measure a real LED before cutting those openings

i get 5 mm from the top of the board to the bottom of the PCB with a 2 mm deck, a 1.4 mm spacer and a 1.6 mm board

that leaves 0.7 mm above the pole. i need to check the full path with a sample tile and cable. if i lower the pole i’ll have to check the pull on the pawn again

### reading the field

1. put the channel number 0–15 onto S0 through S3 using GPIO25, 26, 27 and 14. S0 is the least significant bit. the four CD74HC4067 multiplexers are always enabled.
2. allow the lines to settle. read GPIO36, 39, 34 and 35 for tiles A, B, C and D. each 5 V DRV5033AJ has an open-drain output. the selected line has a 4.7 kΩ pull-up to 3.3 V at the mux common pin. low means a magnetic field was detected. test settling time with the actual looms.
3. sample several stable scans with the carriage parked and magnet off. A sensor reports occupancy only. the software must infer piece identity and handle ambiguous captures.
4. send LED data on GPIO13 through the 5 V AHCT buffer. each tile returns the last pixel to Bridge, which forwards it to the next loom through 68 Ω. the final output is available on Bridge TP1. for an initial test connect A first. each missing tile breaks the downstream chain. keep data runs short and verify levels and ringing at the next DIN.

i expected the first light to be on a1. on the unrotated board the top row goes from H00 to H03 but pixel 0 starts on the right

i use [Squares.csv](Squares.csv) to match them up. a1 is on tile D at channel 3 on GPIO35 and uses pixel 48. part numbers start at 1 while channels and pixels start at 0

## power and bring-up

i need three separate regulated positive feeds with a common return. rev A lacks an input fuse, reverse polarity protection, an independent magnet timeout and a hardware emergency stop. before connecting the modules i need external current limits, branch protection and a physical disconnect for the 12 V loads. i also need to check power sequencing and pin states when a module is off

- **Pi and logic** use the Pi’s own supply. budget for the Pi, cooler, front panel and USB-powered ESP32. the DevKit regulator supplies the multiplexers, pull-ups and driver VIO. the stop contact at J5 needs no external power.
- **J13** pin 1 takes regulated 5 V and pin 2 ground. A full-white planning case uses 64 × 36 mA for the specified pixels plus 64 × 2.7 mA typical for the Hall sensors, about **2.48 A** before the buffer, losses and margin. this is an estimate, not a current rating. each tile would draw about 0.62 A in this case. start with a single dim pixel. measure voltage drop, temperature and current before increasing brightness. set a firmware brightness limit based on those measurements.
- **J14** pin 1 takes externally protected 12 V and pin 2 ground. budget the simultaneous measured input currents of both drivers plus the cold coil current (12 V divided by measured coil resistance in ohms), transients and margin. driver input current differs from winding current. actual motor, driver and magnet ratings are required to select fuses, wires and the supply. review the shared 1 mm VM routing, 0.75 mm load traces, connectors, copper weight, Q1 dissipation and flyback energy against those loads.

start with unpowered continuity and polarity checks. test each supply using current limiting with loads removed. verify the boot and reset states with a scope before fitting the drivers or magnet. disconnect power before changing wiring. test one tile with a piece magnet, then check the empty squares while the carriage passes. set driver current from the selected module’s instructions and motor rating before testing motion. check end stops, power loss, USB loss and thermal shutdown behaviour. require a timeout that disables motion and the coil if communication stops

## fabrication review

the layer order is F.Cu signals and loads, In1.Cu ground, In2.Cu 5 V and B.Cu signals. nominal FR-4 thickness is 1.6 mm. minimum design clearance is 0.18 mm. vias are 0.60 mm with a 0.30 mm drill. confirm the fabricator’s stack-up, plating, drill tolerance, solder mask and stencil rules. use the centre of Edge.Cuts for dimensions

the two review ZIPs each contain eleven Gerber plots, separate plated and non-plated drills and the job file. each represents **one board**. inspect in the fabricator’s viewer before release. the position CSVs use KiCad footprint origins in mm, with Y negative down the board. check assembly rotations and origins with the assembler. TP pads are part of the copper. the [quantity list](Board-BOM.csv) counts a pair of socket strips as one driver socket assembly. add plug-in modules, mating connectors, crimps, cables, power protection, Pi and external hardware separately. use appropriately rated capacitors, including at least 25 V for the VM bypass positions. verify actual capacitor dimensions

[Bridge ERC](Bridge/ERC.txt) · [Bridge DRC](Bridge/DRC.txt) · [Matrix ERC](Matrix/ERC.txt) · [Matrix DRC](Matrix/DRC.txt)

KiCad 10.0.9 reported zero ERC and DRC violations, zero unconnected pads and zero schematic parity issues. the project uses local symbols and installed KiCad footprints. ERC checks the declared electrical pin types. passive connectors and module headers still need manual pinout checks. these reports do not establish electrical performance, load capacity or assembly clearance

### files and regeneration

i open each project in KiCad 10 with the standard libraries. i keep regenerated copies separate because the generator won’t include hand edits

to rebuild on macOS i use KiCad 10 and a C++17 compiler from the Electronics folder

```sh
K=/Applications/KiCad/KiCad.app/Contents
export PATH="$K/MacOS:$PATH"
export KICAD10_FOOTPRINT_DIR="$K/SharedSupport/footprints"
export KICAD10_3DMODEL_DIR="$K/SharedSupport/3dmodels"
export KP="$K/Frameworks/Python.framework/Versions/3.9/bin/python3"
bash Source/rebuild.sh "$(mktemp -d)/Gambit"
```

to refresh existing designs i save and close KiCad first. i run `bash Source/export.sh` to refill and save both boards and export the files. then i run `python3 Source/check.py` and `python3 Source/drawing.py` to check placement and update the parts list, square map and wiring diagram. if i edit the netlist by hand i update the source pin lists too

### design references

- [Espressif ESP32-DevKitC V4 header reference](https://docs.espressif.com/projects/esp-idf/en/v4.4.1/esp32/get-started/get-started-devkitc.html) and [Watterott TMC2209 pinout and modes](https://learn.watterott.com/silentstepstick/pinconfig/tmc2209/)
- TI [DRV5033, DBZ package](https://www.ti.com/lit/ds/symlink/drv5033.pdf), [CD74HC4067, PW package](https://www.ti.com/lit/ds/symlink/cd74hc4067.pdf) and [SN74AHCT1G125, DBV package](https://www.ti.com/lit/ds/symlink/sn74ahct1g125.pdf)
- [Worldsemi WS2812B-2020, C965555](https://datasheet.lcsc.com/datasheet/pdf/fa8a6e6f798ba5cc95814978f8bc7219.pdf?productCode=C965555) and [AOS AO3400A](https://www.aosmd.com/products/mosfets/low-voltage-mosfets-12v-30v/ao3400a)
- [KiCad libraries](https://www.kicad.org/libraries/) for footprints and component models under the [KiCad library licence](https://www.kicad.org/libraries/license/). LED2020.step was drawn separately in Fusion.
