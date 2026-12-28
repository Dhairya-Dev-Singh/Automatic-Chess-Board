# Gambit • Automatic chess board

![Gambit assembled](Previews/Gambit.png)

**Start with [Gambit.f3d](Gambit.f3d)** in Fusion. The ten browser groups separate the case, playing surface, lettering, controls, two armies, guides, belt drive, sensors and electronics. Hide groups 02–06 and 09 to inspect the drive. The other views are separate files, so opening them leaves the assembled positions intact.

[STEP assembly](Gambit.step) · [Exploded Fusion model](Exploded.f3d) · [Six piece profiles](Profiles.f3d) · [Panel cuts](PanelCuts.f3d) · [Print measurements](Mesh-check.csv)

This direct-modelled study was generated with the Fusion API by Codex from Dhairya’s notebook sketches and hardware choices. The [generator](Source/Gambit/Gambit.py) contains the construction dimensions in millimetres and colour definitions. Add the Source/Gambit folder to Fusion’s Scripts and Add-Ins dialog to rebuild in a fresh document. The native files contain editable solids without a feature timeline. Repeated pieces share their component within each army.

## Playing surface

The origin is at the centre of the grid. White sits on the control side with a1 at (−175, −175) and h8 at (175, 175). The deck is at Z = 0. The nominal 600 × 600 × 100 mm enclosure includes the feet in its height. Sockets, trims, controls and pieces project beyond those dimensions.

![Top](Previews/Top.png)

A single row of 16 positions at 24 mm pitch runs down each side. The trays sit at X = ±221 mm, from Y = −180 to +180 mm. The narrower layout keeps both lanes inside the proposed carriage travel. The dial, two push buttons, clock display and speaker grille follow the dimensioned front layout. The display, coordinate letters and lines represent surface graphics. Use flush markings on the physical playing area.

## Pieces

![Six profiles](Previews/Profiles.png)

The widest radius of each mesh is 10 mm. With ideal centring, the gap on either side of a piece travelling between two occupied squares is 5 mm. A pawn shifted 3 mm towards that path reduces the nearer gap to 2 mm. The 24 mm spacing inside each tray leaves only 4 mm between adjacent bases.

Each [piece STL](Pieces) contains the plastic body with an open underside pocket, 8.3 mm in diameter and 2.25 mm deep. The archive shows a separate 8 × 2 mm magnet as a provisional fit. Measure real magnets before printing a full set. Test a single base for retention, drag and adhesion before committing to the rest. Keep small magnets inaccessible to children and pets.

Print per side — 8 pawns, 2 rooks, 2 bishops, 2 knights, 1 queen and 1 king. The knight has an overhanging muzzle and the bishop has an angled slot. Check supports and the first layer around the recess in the slicer.

## Colour key

Fusion appearance names include the hex codes. STL contains geometry only. Use the native design for colours and apply the gold accents separately.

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

Two NEMA 17 envelopes drive stacked belt paths. The X bridge carries a 20 × 19 mm electromagnet envelope and holder. Four 199.5 mm sensor tiles indicate 64 Hall sensors, 64 LED positions and four multiplexers. The lower layout includes Pi 5, 38-pin ESP32, TMC2209 and power module envelopes. These are space reservations. Verify component drawings, connectors, cooling and actual KiCad exports before ordering. No functioning PCB or harness is implied.

The plastic playing stack is 2 mm. The underside of a sensor package reaches Z = −4.65 mm and the multiplexer reaches −4.9 mm. The pole reaches −5.7 mm. That leaves only 0.8 mm nominal clearance at the multiplexer and about 5.85 mm to the nearest face of a piece magnet. Check deflection, magnetic pickup, clean release and Hall interference on a small sample.

## Panel prototypes

The [Print](Print) folder is a set of fit-check parts for a 300 × 320 × 320 mm printer. The [panel archive](PanelCuts.f3d) separates the sections for identification. Columns A–C run from left to right and rows 1–3 run from front to rear as seen by White. Spread offsets in that file are for viewing. Use the assembled file for final coordinates.

- Print one of each named Deck, Wall and Floor section if building a full mockup. A2 and C2 on the deck have separate strips flanking the trays.
- Repeat Field-substrate four times, Square 32 times in each colour, Half-tray four times and Collar once.
- Centre each STL separately on the bed and drop it to Z = 0. The coordinates retain their assembly offsets. The largest section spans 222 mm. Flip the open deck surface as needed for a flat first layer.
- Prototype one seam first. These are nominal butt cuts. Add a support structure, service fasteners, joinery, tolerances and retention for tiles and magnets before manufacturing. The thin substrates cannot support the whole field alone.

## Verification and limits

All four F3D archives and the STEP assembly reopened in Fusion. The main archive retained 32 correctly positioned occurrences. The centred static check found zero positive-volume overlaps among 534 selected bodies. It excludes the armies and decorative elements. The rigid travel check compared swept bounding boxes for 44 moving elements against 617 fixed elements and the shell limits across X ±221 and Y ±180 mm. It excludes flexible runs and does not compare moving elements against one another.

Run `python3 CAD/Source/verify.py` from the repository root to refresh the mesh report. All 37 meshes fit the build volume and every triangle edge pairs with another edge. This does not verify structural strength, print tolerances or assembly fit.

Before fabrication, confirm drive pulley tooth counts and pitch diameters, shaft supports, bearing fits, belt tensioning, end stops, moving cable loops and joining details. The model has no driven joints. Use the exploded view only for layout inspection.

![Separated layers](Previews/Exploded.png)
