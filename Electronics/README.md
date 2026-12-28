# Gambit electronics · Rev A

**Prototype for review.** One Bridge carrier and four identical Matrix tiles cover the 400 × 400 mm playing field. Codex generated these KiCad 10 designs from Dhairya’s sketches, hardware choices and [Fusion study](../CAD/DESIGN.md). The checks below are digital. No hardware has been built or tested from these files.

[Wiring drawing](Wiring.svg) · [Square map](Squares.csv) · [PCB parts and quantities](Board-BOM.csv) · [Power and bring-up](#power-and-bring-up)

![Wiring diagram with the four tile positions, Hall channels and LED indices](Wiring.svg)

## Bridge · one controller

[KiCad project](Bridge/Bridge.kicad_pro) · [Schematic PDF](Bridge/Bridge.pdf) · [Layer plots](Bridge/Bridge-Layers.pdf) · [Connector and pin list](Bridge/Pins.csv) · [STEP](Bridge/Bridge.step) · [Gerbers and drills for review](Bridge/Bridge-review.zip)

![Bridge with empty driver and ESP32 sockets](Bridge/Bridge.png)

The 151 × 83 mm carrier has four Ø3.2 mm holes, each 4 mm from both adjacent edges. Keep the antenna end clear of metal and check the USB plug and cable bend with the home and auxiliary headers installed. The STEP model shows the sockets. Add the actual DevKit, drivers, heatsinks, plugs and wires to the assembly before checking the lid.

- **J1 and J2** take two 19-way sockets on 2.54 mm pitch. Row centres are **25.40 mm apart**. With the antenna up, the upper left pin is 3V3 and the upper right is GND. Compare every pin to the purchased 38-pin WROOM-32 board. The listing photo alone cannot establish row spacing or pinout. VIN is deliberately open. The Pi powers the DevKit via USB and runs the game, interface and engine.
- **J3 and J4** connect X and Y dry contacts to GPIO32 and GPIO33. Each has a 10 kΩ pull-up and 100 nF filter. A closed contact reads low. Use a travel timeout and check for disconnected switches.
- **J5** exposes 3V3, SDA on GPIO21, SCL on GPIO22 and ground. The [ESP32 firmware](../Firmware/README.md) reserves pin 2 (GPIO21) and pin 4 (GND) for an isolated normally closed stop contact. An open circuit trips the firmware stop. Leave pins 1 and 3 unused. Do not connect an I²C peripheral with this configuration. The display, dial, buttons and speaker are separate Pi-side peripherals. Their exact interfaces remain open.
- **J6 through J9** take ten-pin JST PH plugs. Fit four straight-through leads from pin 1 to TP1 through pin 10 to TP10. Check pin numbering at both ends. Clamp the loom to the enclosure and keep solder joints clear of the moving mechanism.
- **A1 and A2** each take two eight-way sockets, 12.7 mm apart. Install only modules matching the [Watterott v2 top view](https://learn.watterott.com/silentstepstick/pinconfig/tmc2209/tmc2209_v2.png). EN and VM go at the marked ends. GPIO23 controls both enables with a 4.7 kΩ pull-up to disable them when logic is powered and the GPIO floats. GPIO16/17 drive STEP/DIR A and GPIO18/19 drive STEP/DIR B. MS1 and MS2 are low for 1/8 steps on the reference module. Pins 4–6 stay open for standalone operation. No UART traces.
- **J10 and J11** take motors A and B. Check the winding pairs with the motor disconnected. Pins 1–2 form one pair and 3–4 the other. A and B are coupled motors in CoreXY.
- **J12** pin 1 is VM. Pin 2 returns through Q1. GPIO4 drives its gate through 100 Ω with a 47 kΩ pull-down. D1 is the flyback path with its stripe toward VM. Confirm the actual SS34 is the SMA package. Check Q1 and D1 temperatures and switch transients with the intended cable and duty cycle. A pull-down alone cannot stop an output stuck high.

## Matrix · four interchangeable tiles

[KiCad project](Matrix/Matrix.kicad_pro) · [Schematic PDF](Matrix/Matrix.pdf) · [Layer plots](Matrix/Matrix-Layers.pdf) · [Pin list](Matrix/Pins.csv) · [STEP](Matrix/Matrix.step) · [Gerbers and drills for review](Matrix/Matrix-review.zip)

![Matrix tile with four rows of Hall sensors and pixels](Matrix/Matrix.png)

Install with all components toward the playing surface. From White, A and B have pads toward rank 8. C and D rotate 180° with pads toward rank 1. Tile centres sit at X and Y of ±100 mm. The 199.5 mm outlines give a 0.5 mm seam. The first sensor is 24.75 mm from each adjacent edge. The remaining sensors have 50 mm pitch. Four Ø3.2 mm holes have 5.75 mm edge offsets.

**Resolve the vertical stack before ordering.** The original Fusion study places some components underneath. This PCB puts them on the playing side so the LEDs face the pieces. Allow pockets or a spacer for the tallest component, solder, harness and strain relief. Provide translucent windows 5 mm to the right of each sensor on A/B and left on C/D. The LED STEP file is a simplified envelope. Check the actual parts.

With a 2 mm deck, an illustrative 1.4 mm spacer and a 1.6 mm PCB, the underside reaches Z = −5.0 mm. The pole at −5.7 mm would have just **0.7 mm** nominal clearance before sag, fasteners and tolerances. This example does not establish fit. Check the whole sweep with a sample tile and cable. Revise the support or pole height if necessary and retest magnetic coupling.

### Reading the field

1. Put the channel number 0–15 onto S0 through S3 using GPIO25, 26, 27 and 14. S0 is the least significant bit. The four CD74HC4067 multiplexers are always enabled.
2. Allow the lines to settle. Read GPIO36, 39, 34 and 35 for tiles A, B, C and D. Each 5 V DRV5033AJ has an open-drain output. The selected line has a 4.7 kΩ pull-up to 3.3 V at the mux common pin. Low means a magnetic field was detected. Test settling time with the actual looms.
3. Sample several stable scans with the carriage parked and magnet off. A sensor reports occupancy only. The software must infer piece identity and handle ambiguous captures.
4. Send LED data on GPIO13 through the 5 V AHCT buffer. Each tile returns the last pixel to Bridge, which forwards it to the next loom through 68 Ω. The final output is available on Bridge TP1. For an initial test connect A first. Each missing tile breaks the downstream chain. Keep data runs short and verify levels and ringing at the next DIN.

The top row on an unrotated tile reads H00–H03 from left to right. Pixel 0 is on the right. [Squares.csv](Squares.csv) contains every address. For example a1 is D, channel 3, GPIO35, global pixel 48. Sensor and LED references start at 1. Channels and global pixels start at 0.

## Power and bring-up

Use regulated low-voltage supplies. The returns are common. Keep the three positive supplies separate. Rev A has no onboard input fuse, reverse-polarity protection, independent magnet timeout or emergency stop. Provide external current limits, branch protection and a physical disconnect for the 12 V loads. Confirm supply sequencing and powered-off pin behaviour on the actual modules before connecting them together.

- **Pi and logic** use the Pi’s own supply. Budget for the Pi, cooler, front panel and USB-powered ESP32. The DevKit regulator supplies the multiplexers, pull-ups and driver VIO. The stop contact at J5 needs no external power.
- **J13** pin 1 takes regulated 5 V and pin 2 ground. A full-white planning case uses 64 × 36 mA for the specified pixels plus 64 × 2.7 mA typical for the Hall sensors, about **2.48 A** before the buffer, losses and margin. This is an estimate, not a current rating. Each tile would draw about 0.62 A in this case. Start with a single dim pixel. Measure voltage drop, temperature and current before increasing brightness. Set a firmware brightness limit based on those measurements.
- **J14** pin 1 takes externally protected 12 V and pin 2 ground. Budget the simultaneous measured input currents of both drivers plus the cold coil current (12 V divided by measured coil resistance in ohms), transients and margin. Driver input current differs from winding current. Actual motor, driver and magnet ratings are required to select fuses, wires and the supply. Review the shared 1 mm VM routing, 0.75 mm load traces, connectors, copper weight, Q1 dissipation and flyback energy against those loads.

Start with unpowered continuity and polarity checks. Test each supply using current limiting with loads removed. Verify the boot and reset states with a scope before fitting the drivers or magnet. Disconnect power before changing wiring. Test one tile with a piece magnet, then check the empty squares while the carriage passes. Set driver current from the selected module’s instructions and motor rating before testing motion. Check end stops, power loss, USB loss and thermal shutdown behaviour. Require a timeout that disables motion and the coil if communication stops.

## Fabrication review

The layer order is F.Cu signals and loads, In1.Cu ground, In2.Cu 5 V and B.Cu signals. Nominal FR-4 thickness is 1.6 mm. Minimum design clearance is 0.18 mm. Vias are 0.60 mm with a 0.30 mm drill. Confirm the fabricator’s stack-up, plating, drill tolerance, solder mask and stencil rules. Use the centre of Edge.Cuts for dimensions. Layer PDFs are scaled for viewing.

The two review ZIPs each contain eleven Gerber plots, separate plated and non-plated drills and the job file. Each represents **one board**. Inspect in the fabricator’s viewer before release. The position CSVs use KiCad footprint origins in mm, with Y negative down the board. Check assembly rotations and origins with the assembler. TP pads are part of the copper. The [quantity list](Board-BOM.csv) counts a pair of socket strips as one driver socket assembly. Add plug-in modules, mating connectors, crimps, cables, power protection, Pi and external hardware separately. Use appropriately rated capacitors, including at least 25 V for the VM bypass positions. Verify actual capacitor dimensions.

[Bridge ERC](Bridge/ERC.txt) · [Bridge DRC](Bridge/DRC.txt) · [Matrix ERC](Matrix/ERC.txt) · [Matrix DRC](Matrix/DRC.txt)

KiCad 10.0.9 reported zero ERC and DRC violations, zero unconnected pads and zero schematic parity issues. The project uses local symbols and installed KiCad footprints. ERC checks the declared electrical pin types. Passive connectors and module headers still need manual pinout checks. These reports do not establish electrical performance, load capacity or assembly clearance.

### Files and regeneration

Open the two projects independently in KiCad 10 with the standard libraries installed. Use the checked-in files directly for editing. The generator builds a new copy from its original parameters and will not include later hand edits.

On macOS with KiCad 10 and a C++17 compiler installed, run from the Electronics folder.

```sh
K=/Applications/KiCad/KiCad.app/Contents
export PATH="$K/MacOS:$PATH"
export KICAD10_FOOTPRINT_DIR="$K/SharedSupport/footprints"
export KICAD10_3DMODEL_DIR="$K/SharedSupport/3dmodels"
export KP="$K/Frameworks/Python.framework/Versions/3.9/bin/python3"
bash Source/rebuild.sh "$(mktemp -d)/Gambit"
```

For existing boards, save and close KiCad, then run `bash Source/export.sh`, `python3 Source/check.py` and `python3 Source/drawing.py` in order. The first command refills and saves both boards and refreshes their exports. The other two verify the pin and placement CSVs and regenerate the quantity list, square mapping and drawing. Refresh the source pin lists if changing the netlist by hand.

### Design references

- [Espressif ESP32-DevKitC V4 header reference](https://docs.espressif.com/projects/esp-idf/en/v4.4.1/esp32/get-started/get-started-devkitc.html) and [Watterott TMC2209 pinout and modes](https://learn.watterott.com/silentstepstick/pinconfig/tmc2209/)
- TI [DRV5033, DBZ package](https://www.ti.com/lit/ds/symlink/drv5033.pdf), [CD74HC4067, PW package](https://www.ti.com/lit/ds/symlink/cd74hc4067.pdf) and [SN74AHCT1G125, DBV package](https://www.ti.com/lit/ds/symlink/sn74ahct1g125.pdf)
- [Worldsemi WS2812B-2020, C965555](https://datasheet.lcsc.com/datasheet/pdf/fa8a6e6f798ba5cc95814978f8bc7219.pdf?productCode=C965555) and [AOS AO3400A](https://www.aosmd.com/products/mosfets/low-voltage-mosfets-12v-30v/ao3400a)
- [KiCad libraries](https://www.kicad.org/libraries/) for footprints and component models under the [KiCad library licence](https://www.kicad.org/libraries/license/). LED2020.step was drawn separately in Fusion.
