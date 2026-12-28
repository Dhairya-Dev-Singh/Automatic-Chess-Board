import argparse
import select
import shutil
import sys
import time
from pathlib import Path

import chess
import chess.engine

from game import Detector, Game, reply
from robot import Bridge, Simulation


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--port", help="Explicit Bridge serial port. Omit for simulation."
    )
    parser.add_argument(
        "--engine",
        default=shutil.which("stockfish")
        or str(Path(__file__).parent / ".venv/bin/stockfish"),
    )
    parser.add_argument("--level", type=int, choices=range(21), default=5)
    parser.add_argument("--games", default="games")
    parser.add_argument(
        "--fifo", help="Use a local named pipe for boot service commands"
    )
    args = parser.parse_args()
    stream = sys.stdin
    if args.fifo:
        import os
        import stat

        if not stat.S_ISFIFO(os.stat(args.fifo).st_mode):
            raise RuntimeError("Expected a named pipe")
        stream = os.fdopen(os.open(args.fifo, os.O_RDWR), "r")

    def read():
        line = stream.readline()
        if not line:
            return "quit"
        return line.strip().lower()

    def confirm(text):
        print(text, "— enter yes to proceed", flush=True)
        if read() != "yes":
            raise RuntimeError("Cancelled")

    with chess.engine.SimpleEngine.popen_uci(args.engine) as engine:
        # Force Stockfish to load its evaluation files before any physical move.
        engine.analyse(chess.Board(), chess.engine.Limit(depth=1))
        robot = Bridge(args.port, confirm) if args.port else Simulation()
        try:
            game = Game(robot, args.games, args.level)
            if args.port:
                confirm(
                    "Set the initial position with empty trays. Check the stop and clear the mechanism"
                )
            robot.verify(game.board.occupied)
            detector = Detector()
            print("White to play. UCI, history, level N, reset or quit.", flush=True)
            while True:
                board = game.board
                detected = []
                if (
                    args.port
                    and not board.is_game_over()
                    and not select.select([stream], [], [], 0.08)[0]
                ):
                    detected = detector.feed(board, robot.scan(), time.monotonic())
                    if not detected:
                        continue
                    if len(detected) == 1:
                        cmd = detected[0].uci()
                    else:
                        print("Choose", *(m.uci() for m in detected), flush=True)
                        cmd = read()
                else:
                    cmd = read()
                if cmd == "quit":
                    return
                if cmd == "history":
                    print(
                        board.root().variation_san(board.move_stack),
                        game.file,
                        flush=True,
                    )
                    continue
                if (
                    cmd.startswith("level ")
                    and cmd[6:].isdigit()
                    and int(cmd[6:]) in range(21)
                ):
                    game.level = int(cmd[6:])
                    continue
                if cmd == "reset":
                    if args.port:
                        confirm("Clear the board area for automatic reverse replay")
                    game.reset()
                    detector = Detector()
                    print("Reset complete", flush=True)
                    continue
                if board.is_game_over():
                    print(board.result(), "reset or quit", flush=True)
                    continue
                manual = bool(detected) or cmd.startswith("played ")
                try:
                    move = board.parse_uci(cmd.removeprefix("played "))
                    if not move or (detected and move not in detected):
                        raise ValueError
                except ValueError:
                    print("Illegal or ambiguous move", flush=True)
                    if detected:
                        detector = Detector()
                    continue
                if not manual:
                    robot.verify(board.occupied)
                print("White", move, flush=True)
                game.play(move, manual=manual)
                if not game.board.is_game_over():
                    move = reply(engine, game.board, game.level)
                    print("Stockfish", move, flush=True)
                    robot.verify(game.board.occupied)
                    game.play(move)
                print(game.board, game.board.result(), game.file, sep="\n", flush=True)
                detector = Detector()
        finally:
            robot.close()


if __name__ == "__main__":
    main()
