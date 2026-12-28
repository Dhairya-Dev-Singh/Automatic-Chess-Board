# Gambit on Raspberry Pi 5

White is the player. Black is Stockfish. Python 3.11+ runs the same rules and planner in simulation and on the Bridge. The default is simulation. Nothing sends motion until an explicit serial port is selected and setup is confirmed.

## Set up

From the Pi directory on Raspberry Pi OS, using the account that will run the board:

```sh
sudo apt install stockfish python3-venv
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
STOCKFISH=/usr/games/stockfish .venv/bin/python -m unittest -v
.venv/bin/python main.py --engine /usr/games/stockfish --level 5
```

On the development Mac the local environment contains Stockfish 17.1. Run `.venv/bin/python main.py` here. On a fresh checkout supply an installed Stockfish executable on PATH or via --engine. Keep any external NNUE files with the engine. Neither engine nor weights are committed.

Try e2e4, history, level 8, reset and quit, one line at a time. Coordinate moves use UCI including a promotion suffix, for example a7a8q. Levels 0–20 set Stockfish Skill Level and the search budget. Each verified ply updates an individual PGN in games/. A reset starts a fresh file and keeps the previous game. Standard chess only.

## Physical mode

Commission the [firmware](../Firmware/README.md) first, including the J5 stop contact, independent power disconnect, calibrated movement range, coil timing, cooling and all sensor bits. Do not run automatic movement until these are checked. Use an account with serial access. Close the firmware console.

```sh
ls /dev/serial/by-id/
.venv/bin/python main.py --engine /usr/games/stockfish --port /dev/serial/by-id/DEVICE
```

Replace DEVICE with the actual USB serial link. Start from standard chess placement and empty trays. Read each confirmation before entering yes. The app checks occupancy and cannot check identity. Do not touch the field during robot moves. Use the physical stop for immediate intervention. The command prompt is synchronous.

- Move White by hand. The detector waits for stable occupancy and compares it with legal moves. Lift the captured piece long enough for the empty square to register. Place it in the indicated tray position and confirm. Tray slots are unsensed. For castling move the king first. If a capture transition was missed or a rook move could start castling, enter **played e4d5** or the actual move after finishing it. This records a hand move without dragging it twice.
- Alternatively type a legal UCI move **before** touching a piece. The robot carries out that move, including capture storage. Stockfish replies are always robotic. A physical promotion requires a manual piece exchange. Keep the original pawn for reset.
- Use reset only with the current session's tray inventory intact. It preflights reverse paths then undoes all plies including captures, en passant and castling. After a restart, stop or mismatch restore the initial position and empty trays manually. PGN is a game record, not a recovery mechanism.
- Each robot batch arms and homes with the magnet off, executes the validated paths, parks at the centre intersection, disarms and checks occupancy. A missing acknowledgement or unexpected response aborts. If the controller reports a fault inspect the cause before acknowledging. No automatic motion retries.

## Geometry assumptions

A* considers 25 mm lanes and tray approaches at X = ±198 mm. Every proposed segment must stay at least 23 mm from other modelled centres. Two 20 mm diameter pieces then have 3 mm nominal clearance. The planner uses the [CAD layout](../CAD/DESIGN.md) and rejects coordinates outside the reported switch-plus-pull-off and upper limits. Some tray slots can be unreachable with the firmware example calibration. It assumes centred pieces, accurately located trays and a flat unobstructed field. Off-centre pieces, sliding, the outer frame, cable travel and neighbouring magnetic fields need physical checks.

Long moves split into drags of at most 75 mm with release and reacquisition between them. Test that specific behaviour before playing. The firmware's 4 s coil deadline and the software pauses do not establish thermal limits. A failed drag can leave a piece between squares.

## Start at boot

After manual testing, run as a non-root user from a fixed checkout with a space-free path. The installer enables the service for subsequent boots. Startup opens USB and waits for confirmation. It never resumes an interrupted game automatically.

```sh
./install-service.sh /dev/serial/by-id/DEVICE
sudo systemctl start gambit
journalctl -fu gambit
```

In another terminal under the same account send one line at a time after each prompt, for example `echo yes > /run/gambit/input` or `echo history > /run/gambit/input`. The pipe is private to that user. Use `sudo systemctl disable --now gambit` to disable startup. The service requires Raspberry Pi OS with systemd and has not been run on a physical Pi.
