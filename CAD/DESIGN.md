# gambit • automatic chess board

![Gambit assembled](Previews/Gambit.png)

i keep the whole board in [Gambit.f3d](Gambit.f3d). when i want to see how the belts run i hide groups 02–06 and 09

[STEP assembly](Gambit.step) · [Exploded Fusion model](Exploded.f3d) · [Six piece profiles](Profiles.f3d) · [Panel cuts](PanelCuts.f3d) · [Print measurements](../Docs/Print.csv)

i started with the measurements in my notebook. the Fusion files have editable solids with no feature timeline. pieces of the same type and colour share a component

## playing surface

i measured everything from the centre of the board with White facing the controls. the square centres run from a1 at (−175, −175) to h8 at (175, 175) in mm. the deck is at Z = 0. my 600 × 600 × 100 mm case includes the feet. the controls, trim, sockets and pieces extend beyond it

![Top](Previews/Top.png)

i put 16 slots on each side at X = ±221 mm. the first slot starts at Y = −180 mm and the last one ends at +180 mm. the centres are 24 mm apart

i want the letters to sit flush so a pawn can slide across them. the display is still a placeholder

## pieces

![Six profiles](Previews/Profiles.png)

i kept each piece within 10 mm of its centre. that leaves 5 mm on either side of the knight between two pawns

if i place one pawn 3 mm closer the gap on that side drops to 2 mm. in the tray there’s 4 mm between bases

i left a pocket 8.3 mm across and 2.25 mm deep in each [piece](Pieces) for an 8 × 2 mm magnet

i want to try a single pawn first to make sure the magnet stays in and the base sits flat. keep loose magnets away from children and pets

for each colour i need 8 pawns, 2 rooks, 2 bishops, 2 knights, a queen and a king. i’ll check the supports around the knight’s nose, the bishop’s slot and the magnet pockets in the slicer

## colour key

i kept the hex codes in the Fusion appearance names. the STL files only store the shape so i’ll add the brass details separately

| Feature | Colour | Hex |
| --- | --- | --- |
| Enclosure | Pine | `#215652` |
| Tray liners and base | Deep teal | `#1E393B` |
| Dark squares | Sage | `#437465` |
| Light squares | Warm cream | `#E9DCC0` |
| White army | Ivory | `#FFF1D5` |
| Black army | Slate blue | `#405673` |
| Bands, dial, lettering | Brass | `#D79E51` |
| Clock digits | Mint | `#66E6CF` |
| Belt path A | Copper | `#B3572F` |
| Belt path B | Brass | `#D79E51` |
| PCB envelopes | Green | `#136754` |

## internal arrangement

![Mechanism](Previews/Mechanism.png)

i left room for two NEMA 17 motors and a 20 × 19 mm electromagnet on the moving bridge. the four 199.5 mm tiles represent 64 sensors, 64 lights and four multiplexers. the Pi 5, ESP32, drivers and power modules are simplified shapes. i still need to fit the KiCad models with their plugs, cables and cooling

in the first model the sensor reached 4.65 mm below the surface and the multiplexer reached 4.9 mm. the magnet pole sat 5.7 mm down so i had 0.8 mm to spare. the gap to the piece magnet was about 5.85 mm

the [new sensor board](../Electronics/README.md) faces up. that changes the clearance to 0.7 mm with the proposed spacer. i still need to check how much the 2 mm deck bends and whether the magnet can pick up and release a pawn

## panel prototypes

i split the [parts](Print) to fit my 300 × 320 × 320 mm printer. from White’s side i label columns A–C from left to right and rows 1–3 from front to back. i use [PanelCuts](PanelCuts.f3d) to identify parts and the assembled model for their positions

- print one of each named Deck, Wall and Floor section if building a full mockup. A2 and C2 on the deck have separate strips flanking the trays.
- repeat Field-substrate four times, Square 32 times in each colour, Half-tray four times and Collar once.
- centre each STL separately on the bed and drop it to Z = 0. the coordinates retain their assembly offsets. the largest section spans 222 mm. flip the open deck surface as needed for a flat first layer.
- prototype one seam first. these are nominal butt cuts. add a support structure, service fasteners, joinery, tolerances and retention for tiles and magnets before manufacturing. the thin substrates cannot support the whole field alone.

## verification and limits

all four F3D archives and the STEP assembly reopened in Fusion. the main archive retained 32 correctly positioned occurrences. the centred static check found zero positive-volume overlaps among 534 selected bodies. it excludes the armies and decorative elements. the rigid travel check compared swept bounding boxes for 44 moving elements against 617 fixed elements and the shell limits across X ±221 and Y ±180 mm. it excludes flexible runs and does not compare moving elements against one another

all 37 meshes fit the build volume and every triangle edge pairs with another edge. this does not verify structural strength, print tolerances or assembly fit

before i print the case i need to check pulley dimensions, bearings, shaft supports, belt tension, stops, cable travel and panel joints. the exploded view shows where parts sit. the model has no driven joints

![Separated layers](Previews/Exploded.png)
