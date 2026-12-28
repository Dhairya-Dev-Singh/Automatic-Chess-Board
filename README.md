# Gambit · Automatic Chess Board

> AI-assisted project reference draft. Physical assembly and independent review are pending. See the [Fabricate checklist](Docs/Submission.md) before submission.

The idea is to play against a computer while sitting at a real board. Move a white pawn by hand and watch Black reply without entering the move on a laptop.

![Fusion assembly with pieces and side trays](CAD/Previews/Gambit.png)

[Assembly and setup](Docs/Build.md) · [Open design issues](Docs/Review.md) · [Journal](JOURNAL.md) · [Plan](JOURNAL-PLAN.md) · [Budget](Docs/Budget.md)

## From a move to a motor command

Four Matrix tiles report which of the 64 squares are occupied. The [Raspberry Pi 5 application](Pi/README.md) compares changes against legal moves, asks Stockfish for a reply and plans a path around the other pieces. A knight can slide between two pawns along the boundary between squares. The planner assumes centred 20 mm pieces on a 50 mm grid.

The [ESP32 firmware](Firmware/README.md) receives waypoints over USB and coordinates two CoreXY motors with the electromagnet. Captured pieces go into the side trays. Hand captures need tray confirmation and promotions need a manual swap. Reset depends on the current session’s piece inventory. Difficulty, move history and PGN export use the terminal. The front panel is a design concept.

[Existing Pi results](Pi/results.txt) and [firmware records](Firmware/test/results.txt) cover desktop behaviour. No physical motion is verified.

## Mechanical design

Open the [Fusion assembly](CAD/Gambit.f3d), [STEP study](CAD/Gambit.step) or [print guide](CAD/DESIGN.md). The 600 × 600 mm enclosure splits into sections for a 300 × 320 mm bed. Resolve tray travel, cable clearance, mounts and panel joints before ordering.

![Exploded assembly](CAD/Previews/Exploded.png)

## Electronics

[KiCad projects and power notes](Electronics/README.md) · [Square map](Electronics/Squares.csv) · [Component counts](Electronics/Board-BOM.csv)

### Bridge × 1

![Controller layout](Electronics/Bridge/Bridge.png)

[Full Bridge schematic](Electronics/Bridge/Bridge.pdf)

![Controller schematic](Docs/Bridge-schematic.png)

### Matrix × 4

![Sensor tile layout](Electronics/Matrix/Matrix.png)

[Full Matrix schematic](Electronics/Matrix/Matrix.pdf)

![Sensor schematic](Docs/Matrix-schematic.png)

### External wiring

J5 pins 2 and 4 serve the normally closed stop contact. Leave pins 1 and 3 unused. Provide independent load isolation. Follow the [installation](Docs/Build.md#install), [calibration](Docs/Build.md#calibrate-before-play) and [troubleshooting](Docs/Build.md#troubleshooting) notes.

![External connections](Docs/Wiring.png)

## Bill of materials

[Full CSV](BOM.csv) · [Pricing assumptions and shipping](Docs/Budget.md)

Full budget **₹91,373.94 (US$976.53)** including delivery to 560059. With the 8 GB Pi 5 already owned the estimated cash needed is **₹74,423.94 (US$795.38)**.

Quantities include packs, spare boards and optional controls. Allowances are estimates. Prices and compatibility need confirmation.

| Part or purchase unit | Qty | Unit ₹ | Total ₹ | Total USD | Source |
|---|---:|---:|---:|---:|---|
| Raspberry Pi 5 8GB (owned) | 1 | 16950.00 | 16950.00 | 181.15 | [Listing](https://www.silverlineelectronics.in/products/raspberry-pi-5-model-b-8gb-ram) |
| Active cooler | 1 | 450.00 | 450.00 | 4.81 | [Listing](https://www.silverlineelectronics.in/products/official-raspberry-pi-5-active-cooler) |
| Pi 27W USB-C supply | 1 | 1749.00 | 1749.00 | 18.69 | [Listing](https://probots.co.in/raspberry-pi-27w-usb-c-power-supply-white-in-plug.html) |
| 32GB microSD | 1 | 950.00 | 950.00 | 10.15 | [Listing](https://www.flipkart.com/sandisk-ultra-32-gb-microsdhc-class-10-48-mb-s-memory-card/p/itmf8wcuehkpknv7) |
| ESP32 WROOM 38 pin | 1 | 479.04 | 479.04 | 5.12 | [Listing](https://probots.co.in/esp32-wroom-32-nodemcu-38-pin-micro-usb-development-board.html) |
| USB A to Micro B data | 1 | 120.00 | 120.00 | 1.28 | [Allowance](https://robocraze.com/products/usb-to-micro-usb-cable?_pos=1&_sid=053ff3e9a&_ss=r) |
| JK42HS40-1204AF-02 NEMA17 | 2 | 659.00 | 1318.00 | 14.09 | [Listing](https://shop.aibo8.in/product/jk42hs40-1204af-02-nema17-4-2-kg-cm-stepper-motor-d-type-shaft/) |
| TMC2209 modules with heatsinks | 2 | 419.99 | 839.98 | 8.98 | [Listing](https://spare3d.in/product/tmc2209-v2-stepper-motor-driver/) |
| KK-P20/15 12V coil check holder | 1 | 191.00 | 191.00 | 2.04 | [Listing](https://robu.in/product/electric-sucker-electromagnet-kk-p20-15-12v/) |
| 8x2 mm magnets pack of ten (32 fitted) | 4 | 79.00 | 316.00 | 3.38 | [Listing](https://www.indianhobbycenter.com/products/8x2-mm-neodymium-disc-strong-magnet-pack-of-10) |
| MGN12H 500 mm rail and block check stroke | 3 | 6564.00 | 19692.00 | 210.45 | [Listing](https://shop2india.com/products/mgn12-500mm-linear-rail-guide-with-mgn12h-block-cnc-tool_1150832) |
| GT2 6 mm metres request continuous | 6 | 113.10 | 678.60 | 7.25 | [Listing](https://www.theengineerstore.in/products/1-meter-x-gt2-open-timing-belt-6mm-width-pitch-2mm-for-3d-printer) |
| GT2 20T 5 mm drive pulley | 2 | 99.00 | 198.00 | 2.12 | [Listing](https://www.rytronics.in/product/gt2-6mm-belt-width-20-teeth-5mm-bore-timing-pulley/) |
| 5 mm bore idler provisional | 8 | 99.99 | 799.92 | 8.55 | [Listing](https://thinkrobotics.com/products/gt2-idler-pulley-1pc) |
| Belt clamp | 4 | 139.24 | 556.96 | 5.95 | [Listing](https://www.imakerstore.com/gt2-gt3-timing-belt-fixing-clamp) |
| 2020 bridge stock confirm cut length | 1 | 299.00 | 299.00 | 3.20 | [Allowance](https://www.superbtech.in/product/v-slot-2020-aluminium-extrusion-profile) |
| 2020 bracket | 4 | 28.00 | 112.00 | 1.20 | [Listing](https://www.fastdep.in/product/tslot-corner-bracket-20mm/) |
| M3 hardware kit 100 pcs | 2 | 249.00 | 498.00 | 5.32 | [Listing](https://makerbazar.in/products/100pcs-assorted-m3-nut-bolt-washer-screw-pack-kits-ss304) |
| M3 insert pack | 2 | 54.00 | 108.00 | 1.15 | [Allowance](https://rpishop.in/products/brass-insert-nut) |
| M3 standoffs pack of ten | 2 | 150.00 | 300.00 | 3.21 | [Allowance](https://thinkrobotics.com/products/m3-nylon-standoff) |
| Epoxy | 1 | 150.00 | 150.00 | 1.60 | [Allowance](https://www.rcmarketcity.com/rc-planes-rc-market-city-india/rc-plane-building-materials/araldite-standard-epoxy-india) |
| Cable ties pack | 1 | 49.00 | 49.00 | 0.52 | [Listing](https://electronicspices.com/product-category/wires-cables-cable-tie-heat-shrink-tube/cable-tie) |
| Idler shafts spacers T nuts feet strain relief and seam supports | 1 | 1200.00 | 1200.00 | 12.82 | Allowance |
| Bridge four layer lot of five (1 fitted) | 1 | 3133.25 | 3133.25 | 33.49 | [Allowance](https://www.whypcb.com/) |
| Matrix four layer lot of five (4 fitted) | 1 | 9950.06 | 9950.06 | 106.34 | [Allowance](https://www.whypcb.com/) |
| Paste stencil per design confirm margins | 2 | 2000.00 | 4000.00 | 42.75 | [Allowance](https://www.whypcb.com/) |
| DRV5033AJQDBZRQ1 Hall check DBZ | 64 | 45.57 | 2916.48 | 31.17 | [Listing](https://www.mouser.in/en/ProductDetail/Texas-Instruments/DRV5033AJQDBZRQ1?qs=beZBGHSk9c32LMY1Jc459Q%3D%3D) |
| WS2812B-2020 | 64 | 6.20 | 396.80 | 4.24 | [Listing](https://techtonions.com/product/ws2812b-2020-is-an-addressable-rgb-pixel-led) |
| CD74HC4067PWR | 4 | 157.35 | 629.40 | 6.73 | [Listing](https://www.lioncircuits.com/parts/CD74HC4067PWR) |
| SN74AHCT1G125DBVR (1 fitted) | 5 | 13.25 | 66.25 | 0.71 | [Listing](https://lcscindia.com/part/SN74AHCT1G125DBVR) |
| AO3400A | 1 | 3.90 | 3.90 | 0.04 | [Listing](https://capi.ktron.in/product/ao3400a-n-channel-mosfet/) |
| SS34 SMA | 1 | 1.38 | 1.38 | 0.01 | [Listing](https://capi.ktron.in/product/ss34-3a-40v-schottky-diode/) |
| 100nF 0603 | 139 | 2.00 | 278.00 | 2.97 | [Listing](https://tecnomate.in/component-library/smd-ceramic-capacitor-100nf-0603-50v) |
| 10uF 0805 | 8 | 9.00 | 72.00 | 0.77 | [Listing](https://www.ktron.in/product/10uf-16v-ceramic-capacitor-mlcc-smd-0805/) |
| 100uF 25V radial | 2 | 6.00 | 12.00 | 0.13 | [Listing](https://probots.co.in/100uf-25v-electrolytic-capacitor.html) |
| 470uF 10V radial | 1 | 2.42 | 2.42 | 0.03 | [Listing](https://www.ktron.in/product/10v-470uf-electrolytic-capacitor/) |
| 10k 0603 | 2 | 0.20 | 0.40 | 0.00 | [Listing](https://www.ktron.in/product/resistor-10k-ohms-1-10w-smd-0603/) |
| 68 ohm 0603 pack of 20 (4 fitted) | 1 | 16.52 | 16.52 | 0.18 | [Listing](https://www.electronicscomp.com/electronic-components/smd-components/smd-resistors/68-ohm-smd-resistor-0603-package-india?limit=50) |
| 47k 0603 | 2 | 1.60 | 3.20 | 0.03 | [Listing](https://evelta.com/47k-1-0603-smd-resistor-royal-ohm-0603saf4702t5e/) |
| 4.7k 0603 | 5 | 0.22 | 1.10 | 0.01 | [Listing](https://www.ktron.in/product/resistor-4-7k-ohms-1-1-10w-smd-0603/) |
| 100 ohm 0603 | 1 | 0.38 | 0.38 | 0.00 | [Listing](https://capi.ktron.in/product/resistor-100-ohms-1-1-16w-smd-0603/) |
| Female 40 way socket cut two 19 and four 8 | 3 | 20.00 | 60.00 | 0.64 | [Allowance](https://evelta.com/berg-strip-female-1x40-2-54-mm-0-1-inch-pitch/) |
| MKDS 1.5/2 5.08 mm | 2 | 163.27 | 326.54 | 3.49 | [Listing](https://www.tanotis.com/products/phoenix-contact-mkds-1-5-2-5-08-bk-wire-to-board-terminal-block-5-08-mm-2-ways-26-awg-14-awg-1-5-mm-sup2-screw-1718760) |
| XH 2 pin header | 3 | 4.07 | 12.21 | 0.13 | [Listing](https://www.dnatechindia.com/2-pin-2-50mm-jst-xh-straight-male-connector-buy-in-india.html?limit=50&page=1) |
| XH 4 pin header | 3 | 3.25 | 9.75 | 0.10 | [Listing](https://sharvielectronics.com/product/4-pin-jst-xh-male-straight-2515-connector-2-54mm-pitch/) |
| PH 10 pin header | 4 | 50.00 | 200.00 | 2.14 | [Listing](https://probots.co.in/10-pin-jst-ph-2mm-top-entry-header-straight.html) |
| Solder paste | 1 | 199.00 | 199.00 | 2.13 | [Allowance](https://mobilechip.in/product/rf4-solder-cream-50g-lead-free-solder-paste-welding-flux/) |
| XH 2 pin cable | 3 | 25.00 | 75.00 | 0.80 | [Allowance](https://circuitcomps.com/collections/jst-xh-2-5mm/products/jst-xh-2-pin-female-connector-2-5mm-pitch-with-30cm-wire) |
| XH 4 pin lead verify key and pitch | 3 | 33.60 | 100.80 | 1.08 | [Listing](https://probots.co.in/4-pin-jst-xh-polarised-connector-2-54mm-pitch-male-female-with-wire.html) |
| PH 10 way lead to solder pads check reach | 4 | 99.00 | 396.00 | 4.23 | [Allowance](https://partsbaba.com/products/10-pin-jst-ph-2-0mm-one-side-female-30cm) |
| KW12 min switch | 2 | 5.65 | 11.30 | 0.12 | [Listing](https://edzeal.in/product/micro-switch-kw-12-with-lever-3-pins/) |
| NC stop button for J5 | 1 | 325.00 | 325.00 | 3.47 | [Listing](https://www.d2cgate.com/shop/product/22mm-2nc-metal-mushroom-head-emergency-stop-push-switch-f-rotary-43780) |
| Independent DC load disconnect verify rating | 1 | 45.00 | 45.00 | 0.48 | [Listing](https://www.bulkybaba.in/product?slug=r13-9-10a-12v-dc-toggle-switch---heavy-duty-spco-hard-plastic---bulkybaba) |
| Inline fuse holder | 2 | 11.60 | 23.20 | 0.25 | [Listing](https://www.ktron.in/product/fuse-holder-inline-efh-1m/) |
| 5x20 fuse kit verify DC ratings | 1 | 329.00 | 329.00 | 3.52 | [Listing](https://www.flyrobo.in/5x20mm-fast-blow-glass-fuse-assortment-kit-100-pcs) |
| 12V 5A adapter provisional | 1 | 429.00 | 429.00 | 4.58 | [Listing](https://robocraze.com/products/kento-g-12v-power-adapter-5a-60w-with-5-5mm-dc-plug-standard-ac-to-dc-power-supply) |
| 5V 4A adapter provisional | 1 | 472.00 | 472.00 | 5.04 | [Listing](https://roboticsdna.in/product/5v-4a-single-pin-dc-adapter/) |
| Barrel terminal adapter verify rating | 2 | 17.70 | 35.40 | 0.38 | [Listing](https://rajivelectronics.com/product/dc-power-jack-female-connector-with-2-pin-screw-terminal-2-1x5-5mm) |
| 22AWG wire 10m | 1 | 364.62 | 364.62 | 3.90 | [Listing](https://www.electronicscomp.com/high-quality-ultra-flexible-22awg-silicone-wire-10m-black) |
| 18AWG wire metre | 4 | 59.00 | 236.00 | 2.52 | [Listing](https://robotools.in/shop/wires-and-cables/silicone-wires/18-to-22-awg/high-quality-ultra-flexible-18awg-silicone-wire-1m-black/) |
| Ribbon cable unit | 2 | 21.50 | 43.00 | 0.46 | [Allowance](https://sharvielectronics.com/product/10-core-ribbon-cable-10-cor-flat-cable-2-54mm-pitch-1-meter-length/) |
| 40 mm 5V fan | 1 | 221.00 | 221.00 | 2.36 | [Listing](https://www.indiamart.com/proddetail/centiot-4020-5v-dc-brushless-cooling-fan-xh2-54-2pin-40mm-x-40mm-x-20mm-ventilation-cooling-fan-20880714762.html?pos=8) |
| Heat shrink flux solder and insulation | 1 | 350.00 | 350.00 | 3.74 | Allowance |
| DWIN HDW043_001L verify bezel | 1 | 3980.00 | 3980.00 | 42.54 | [Listing](https://rees52.com/products/dwin-hdw043_001l-4-3-inch-480x800-hdmi-lcd-display-with-capacitive-touch-high-resolution-screen-for-embedded-systems-raspberry-pi-arduino-diy-electronics) |
| Micro HDMI cable | 1 | 250.00 | 250.00 | 2.67 | [Allowance](https://techtonics.in/product/micro-hdmi-to-hdmi-cable-for-raspberry-pi-4b/) |
| EC11 encoder | 1 | 47.00 | 47.00 | 0.50 | [Listing](https://www.flyrobo.in/ec11-rotary-encoder-with-switch-digital-potentiometer-20mm) |
| Push button 12 mm | 2 | 159.00 | 318.00 | 3.40 | [Listing](https://probots.co.in/metal-push-button-switch-waterproof-12mm-3-6v-green-ring-momentary.html) |
| USB speaker | 1 | 500.00 | 500.00 | 5.34 | [Allowance](https://colgroad.com/product/mini-external-usb-stereo-speaker-for-raspberry-pi/) |
| Black PLA 1 kg | 4 | 1299.00 | 5196.00 | 55.53 | [Listing](https://robu.in/product/sunlu-pla-plus-2-0-black-filament/) |
| White PLA 1 kg | 1 | 949.00 | 949.00 | 10.14 | [Listing](https://www.aurum3d.com/product/aurum3d-pla-1-75mm-filament-1kg-white/) |
| Electricity | 1 | 176.08 | 176.08 | 1.88 | Allowance |
| Domestic parcels to 560059 | 44 | 99.00 | 4356.00 | 46.55 | Allowance |
| PCB freight | 1 | 250.00 | 250.00 | 2.67 | Allowance |
| Bulky goods supplement | 1 | 400.00 | 400.00 | 4.27 | Allowance |
| Import freight reserve | 1 | 1200.00 | 1200.00 | 12.82 | Allowance |
| **Full budget** | | | **91373.94** | **976.53** | Includes shipping |
| **Cash needed** | | | **74423.94** | **795.38** | Pi owned |
