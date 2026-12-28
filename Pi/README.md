# Gambit on Raspberry Pi 5

I play White against Stockfish. The app uses Python 3.11 or later and starts in simulation. To move real pieces I have to select a serial port and confirm setup.

## Set up

On Raspberry Pi OS I run these commands from the Pi folder under the account I’ll use for the board.

```sh
sudo apt install stockfish python3-venv
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
STOCKFISH=/usr/games/stockfish .venv/bin/python -m unittest -v
.venv/bin/python main.py --engine /usr/games/stockfish --level 5
```

The saved desktop run used Stockfish 17.1. On a fresh install I need the engine on PATH or its location in `--engine`. I keep external NNUE files with the engine. Neither is included here.

I enter moves one at a time like `e2e4` or `a7a8q` for a queen promotion. I can choose a level from 0 to 20 with commands like `level 8` and see the moves with `history`. Each verified move updates the PGN in `games/`. With `reset` I start a new file and keep the old one. I use `quit` to exit. The app supports standard chess.

## Physical mode

Before I enable motion I need to check the [firmware](../Firmware/README.md), J5 stop loop, independent power disconnect, travel, coil timing, cooling and all 64 sensors. I need serial access and the firmware console must be closed.

```sh
ls /dev/serial/by-id/
.venv/bin/python main.py --engine /usr/games/stockfish --port /dev/serial/by-id/DEVICE
```

I replace DEVICE with the actual USB link and start with the pieces in their usual places and both trays empty. I check each prompt before entering `yes`. The sensors only tell me which squares are occupied. I keep my hands clear during moves and use the physical stop in an emergency because the terminal can be busy.

- When I capture by hand I pause with the square empty so the sensor can register it. I put the captured piece in the indicated slot and confirm because the trays have no sensors. I move the king first when castling. If the app misses a capture or can’t tell which move I made I enter the actual move with `played e4d5` for example. That records it without moving the piece again.
- If I want the board to make my move I type it before touching the pieces. The board handles the capture and Stockfish reply. I swap a promoted pawn by hand and save it for reset.
- I only use `reset` while the app still knows where every captured piece is. It checks the return paths before undoing moves including en passant and castling. After a restart, stop or mismatch I set up the pieces and empty the trays myself. The PGN can’t restore the physical board.
- Before each batch the controller arms and homes with the magnet off. After the moves it parks at the centre, disarms and checks occupancy. If a reply is missing or unexpected the app stops without retrying. I need to find the cause before clearing a fault.

## Geometry assumptions

I allowed 25 mm lanes and tray approaches at X = ±198 mm in the [layout](../CAD/DESIGN.md). The A* planner keeps each path at least 23 mm from other piece centres. With 20 mm pieces I get 3 mm clearance if everything is centred. The planner rejects moves outside the travel limits including the switch pull-off. The example settings leave some slots out of reach. I still need to check the frame, cable, sliding and magnetic interference.

For long moves the magnet releases and picks up the piece again every 75 mm or less. I need to check for slipping and heat buildup. The 4 second cutoff alone doesn’t guarantee a safe coil temperature.

## Start at boot

I’ll only enable startup after checking manual operation. The installer needs a non-root account and a fixed project path without spaces. At boot the service opens USB and waits for confirmation. It won’t resume an interrupted game.

```sh
./install-service.sh /dev/serial/by-id/DEVICE
sudo systemctl start gambit
journalctl -fu gambit
```

I use a second terminal under the same account and send one command after each prompt with `echo history > /run/gambit/input` for example. To disable startup I run `sudo systemctl disable --now gambit`. This needs systemd on Raspberry Pi OS. I haven’t run the service on a physical Pi.
