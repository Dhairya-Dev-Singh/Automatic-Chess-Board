# gambit on raspberry pi 5

i play white and stockfish plays black. i can run the app with Python 3.11 or later. it starts in simulation until i select a serial port and confirm setup

## set up

on Raspberry Pi OS i run these commands from the Pi folder under the account i’ll use for the board

```sh
sudo apt install stockfish python3-venv
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
STOCKFISH=/usr/games/stockfish .venv/bin/python -m unittest -v
.venv/bin/python main.py --engine /usr/games/stockfish --level 5
```

the saved desktop run used Stockfish 17.1. on a fresh install i need the engine on PATH or its location in `--engine`. i keep external NNUE files with the engine. neither is included here

i enter moves one at a time like `e2e4` or `a7a8q` for a queen promotion. i can choose a level from 0 to 20 with commands like `level 8` and see the moves with `history`. each verified move updates the PGN in `games/`. with `reset` i start a new file and keep the old one. i use `quit` to exit. the app supports standard chess

## physical mode

before i enable motion i need to check the [firmware](../Firmware/README.md), J5 stop loop, independent power disconnect, travel, coil timing, cooling and all 64 sensors. i need serial access and the firmware console must be closed

```sh
ls /dev/serial/by-id/
.venv/bin/python main.py --engine /usr/games/stockfish --port /dev/serial/by-id/DEVICE
```

i replace DEVICE with the actual USB link and start with the pieces in their usual places and both trays empty. i check each prompt before entering `yes`. the sensors only tell me which squares are occupied. i keep my hands clear during moves and use the physical stop in an emergency because the terminal can be busy

- when i capture by hand i pause with the square empty so the sensor can register it. i put the captured piece in the indicated slot and confirm because the trays have no sensors. i move the king first when castling. if the app misses a capture or can’t tell which move i made i enter the actual move with `played e4d5` for example. that records it without moving the piece again.
- if i want the board to make my move i type it before touching the pieces. the board handles the capture and Stockfish reply. i swap a promoted pawn by hand and save it for reset.
- i only use `reset` while the app still knows where every captured piece is. it checks the return paths before undoing moves including en passant and castling. after a restart, stop or mismatch i set up the pieces and empty the trays myself. the PGN can’t restore the physical board.
- before each batch the controller arms and homes with the magnet off. after the moves it parks at the centre, disarms and checks occupancy. if a reply is missing or unexpected the app stops without retrying. i need to find the cause before clearing a fault.

## geometry assumptions

i used the [board dimensions](../CAD/DESIGN.md) to place the paths 25 mm apart. the paths beside the trays run along X = ±198 mm

the A* planner keeps the centre of a moving piece at least 23 mm from the others. that leaves 3 mm between two 20 mm pieces. i still need to check how far a piece can slip and whether the cable clears the frame

the planner checks the limits after the carriage moves away from the switches. with the example settings i can’t reach the left tray or the bottom slot on the right

for long moves the magnet lets go and picks the piece up again after at most 75 mm. i still need to check if the piece slips when that happens. the 4 second cutoff alone doesn’t tell me how hot the coil gets

## start at boot

i’ll only enable startup after checking manual operation. the installer needs a non-root account and a fixed project path without spaces. at boot the service opens USB and waits for confirmation. it won’t resume an interrupted game

```sh
./install-service.sh /dev/serial/by-id/DEVICE
sudo systemctl start gambit
journalctl -fu gambit
```

i use a second terminal under the same account and send one command after each prompt with `echo history > /run/gambit/input` for example. to disable startup i run `sudo systemctl disable --now gambit`. this needs systemd on Raspberry Pi OS. i haven’t run the service on a physical Pi
