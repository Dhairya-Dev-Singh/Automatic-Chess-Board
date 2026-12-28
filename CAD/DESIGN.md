# Gambit • Automatic chess board

![Gambit assembled](Previews/Gambit.png)

I use [Gambit.f3d](Gambit.f3d) for the whole board. To see the belts and rails I hide groups 02–06 and 09 in Fusion.

[STEP assembly](Gambit.step) · [Exploded Fusion model](Exploded.f3d) · [Six piece profiles](Profiles.f3d) · [Panel cuts](PanelCuts.f3d) · [Print measurements](../Docs/Print.csv)

I used Codex and the Fusion API to turn my sketches into editable solids. There’s no feature timeline. Pieces of the same type and colour share one component.

## Playing surface

I measured everything from the centre of the board with White facing the controls. The square centres run from a1 at (−175, −175) to h8 at (175, 175) in mm. The deck is at Z = 0. My 600 × 600 × 100 mm case includes the feet. The controls, trim, sockets and pieces extend beyond it.

![Top](Previews/Top.png)

I left 16 slots on each side at X = ±221 mm. Their centres run from Y = −180 to +180 mm in 24 mm steps. The display and lettering are placeholders. I want the markings flush so pieces can slide over them.

## Pieces

![Six profiles](Previews/Profiles.png)

I allowed a 10 mm radius for each piece. That leaves 5 mm on either side of a knight sliding between centred pawns. If a pawn sits 3 mm closer I only have 2 mm left. In the tray the bases sit 4 mm apart.

I left an 8.3 mm wide pocket 2.25 mm deep in each [piece](Pieces) for an 8 × 2 mm magnet. Before printing a full set I need to check the magnet stays secure and the base slides flat. Keep loose magnets away from children and pets.

For each colour I need 8 pawns, 2 rooks, 2 bishops, 2 knights, a queen and a king. I’ll check the supports around the knight’s nose, the bishop’s slot and the magnet pockets in the slicer.

## Colour key

I kept the hex codes in the Fusion appearance names. The STL files only store the shape so I’ll add the brass details separately.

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

## Internal arrangement

![Mechanism](Previews/Mechanism.png)

I left room for two NEMA 17 motors and a 20 × 19 mm electromagnet on the moving bridge. The four 199.5 mm tiles represent 64 sensors, 64 lights and four multiplexers. The Pi 5, ESP32, drivers and power modules are simplified shapes. I still need to fit the KiCad models with their plugs, cables and cooling.

My first layout put the sensor and multiplexer bottoms at Z = −4.65 and −4.9 mm under a 2 mm deck. With the pole at −5.7 mm I had 0.8 mm below the multiplexer and about 5.85 mm to the piece magnet. The [new PCB layout](../Electronics/README.md) faces upwards. I need to check sag, pickup, release and sensor readings on a sample.

## Panel prototypes

I split the [parts](Print) to fit my 300 × 320 × 320 mm printer. From White’s side I label columns A–C from left to right and rows 1–3 from front to back. I use [PanelCuts](PanelCuts.f3d) to identify parts and the assembled model for their positions.

- Print one of each named Deck, Wall and Floor section if building a full mockup. A2 and C2 on the deck have separate strips flanking the trays.
- Repeat Field-substrate four times, Square 32 times in each colour, Half-tray four times and Collar once.
- Centre each STL separately on the bed and drop it to Z = 0. The coordinates retain their assembly offsets. The largest section spans 222 mm. Flip the open deck surface as needed for a flat first layer.
- Prototype one seam first. These are nominal butt cuts. Add a support structure, service fasteners, joinery, tolerances and retention for tiles and magnets before manufacturing. The thin substrates cannot support the whole field alone.

## Verification and limits

All four F3D archives and the STEP assembly reopened in Fusion. The main archive retained 32 correctly positioned occurrences. The centred static check found zero positive-volume overlaps among 534 selected bodies. It excludes the armies and decorative elements. The rigid travel check compared swept bounding boxes for 44 moving elements against 617 fixed elements and the shell limits across X ±221 and Y ±180 mm. It excludes flexible runs and does not compare moving elements against one another.

All 37 meshes fit the build volume and every triangle edge pairs with another edge. This does not verify structural strength, print tolerances or assembly fit.

Before I print the case I need to check pulley dimensions, bearings, shaft supports, belt tension, stops, cable travel and panel joints. The exploded view shows where parts sit. The model has no driven joints.

![Separated layers](Previews/Exploded.png)
