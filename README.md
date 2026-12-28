# Gambit · Automatic Chess Board

A physical chessboard for playing against a Raspberry Pi 5. The ESP32 controls two stepper motors and an electromagnet under the playing field. Four sensor boards track occupied squares and light up moves.

**Design prototype** · The electronics and mechanism still need a physical fit check and bench testing.

[Raspberry Pi application](Pi/README.md) · [ESP32 firmware](Firmware/README.md) · [Mechanical design](CAD/DESIGN.md) · [KiCad projects](Electronics/README.md) · [Wiring](Electronics/Wiring.svg) · [Journal](JOURNAL.md) · [Plan](JOURNAL-PLAN.md)

![Bridge controller layout rendered from KiCad](Electronics/Bridge/Bridge.png)

## Electronics

Start with the [Bridge schematic](Electronics/Bridge/Bridge.pdf) and [Matrix schematic](Electronics/Matrix/Matrix.pdf). The [square map](Electronics/Squares.csv) links each chess coordinate to its Hall sensor and LED. Check the [power notes](Electronics/README.md#power-and-bring-up) and module dimensions before ordering parts.
