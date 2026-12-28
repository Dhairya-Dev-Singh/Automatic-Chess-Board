import tempfile
import unittest
import contextlib
import io
from unittest.mock import Mock, patch
import chess.engine
import chess.pgn
from game import Game, Detector, xy, route, distances, candidates, reply
from robot import Simulation, Bridge


class Tests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.g = Game(Simulation(), temp.name)
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def play(self, moves):
        for move in moves.split():
            self.g.play(self.g.board.parse_uci(move))

    def rewind(self):
        self.g.reset()
        self.assertEqual(self.g.pieces, {xy(s) for s in chess.Board().piece_map()})
        self.assertEqual(self.g.board, chess.Board())

    def test_detect(self):
        b = chess.Board()
        d = Detector()
        m = b.parse_uci("e2e4")
        self.assertFalse(d.feed(b, b.occupied ^ chess.BB_E2, 0))
        self.assertFalse(d.feed(b, b.occupied, 1))
        after = b.copy()
        after.push(m)
        self.assertFalse(d.feed(b, after.occupied, 2))
        self.assertEqual(d.feed(b, after.occupied, 3), [m])
        after.push_uci("d7d5")
        mask = after.occupied ^ chess.BB_E4
        self.assertFalse(candidates(after, mask, 0))
        self.assertEqual(
            candidates(after, mask, chess.BB_D5), [after.parse_uci("e4d5")]
        )

    def test_castle_pgn(self):
        self.play("e2e4 e7e5 g1f3 b8c6 f1c4 g8f6 e1g1")
        self.assertEqual(len(self.g.history[-1][0]), 2)
        with self.g.file.open() as f:
            self.assertEqual(chess.pgn.read_game(f).end().board(), self.g.board)
        self.rewind()

    def test_capture(self):
        self.play("e2e4 d7d5 e4d5")
        self.assertTrue(any(x == 221 for x, y in self.g.pieces))
        self.rewind()

    def test_ep(self):
        self.play("e2e4 a7a6 e4e5 d7d5 e5d6")
        self.assertNotIn(xy(chess.D5), self.g.pieces)
        self.rewind()

    def test_promotion(self):
        self.play("a2a4 h7h5 a4a5 h5h4 a5a6 h4h3 a6b7 h3g2 b7a8n")
        self.assertEqual(self.g.board.piece_type_at(chess.A8), chess.KNIGHT)
        self.rewind()

    def test_knight(self):
        start = xy(chess.G1)
        obs = self.g.pieces - {start}
        path = route(start, xy(chess.F3), obs, self.g.robot.bounds)
        self.assertGreater(len(path), 2)
        for a, b in zip(path, path[1:]):
            self.assertGreaterEqual(min(distances(a, b, p) for p in obs), 23)
        with self.assertRaises(ValueError):
            route(start, xy(chess.F3), obs | {xy(chess.F3)}, self.g.robot.bounds)
        with self.assertRaises(ValueError):
            route(start, (-221, 180), obs, (-218, -177, 221, 180))

    def test_bridge(self):
        r = Bridge.__new__(Bridge)
        r.io = Mock()
        r.io.readline.side_effect = [b"PONG\n", b"ACK MOVE\n", b"DONE MOVE\n"]
        r.goto((5, 6), 20)
        r.io.readline.side_effect = [b"OK ARM\n", b"FAULT SWITCH_MISSING\n"]
        with self.assertRaises(RuntimeError):
            r.execute([[(0, 0), (50, 0)]])
        r.io.write.assert_called_with(b"!\n")

    def test_verify_failure(self):
        self.g.robot.verify = Mock(side_effect=RuntimeError)
        with self.assertRaises(RuntimeError):
            self.play("e2e4")
        self.assertEqual(self.g.board, chess.Board())

    def test_engine(self):
        import os

        if not os.getenv("STOCKFISH"):
            self.skipTest("Set STOCKFISH to test real engine")
        with chess.engine.SimpleEngine.popen_uci(os.environ["STOCKFISH"]) as engine:
            with self.assertRaises(ValueError):
                self.play("e2e5")
            self.play("e2e4")
            m = reply(engine, self.g.board, 3)
            self.assertIn(m, self.g.board.legal_moves)
            self.g.play(m)
            self.rewind()

    @patch("robot.time.sleep")
    def test_full_bridge_sequence(self, sleep):
        io = Mock()
        io.readline.side_effect = [
            b"OK DISARM\n",
            b"STATE OK ARM=0 HOME=0 BUSY=0 MAG=0 X=0 Y=0 LIM=00 ESTOP=0 CAL=1\n",
            b"CAL 40 40 -221 -180 221 180 1 1\n",
            b"OK ARM\n",
            b"ACK HOME\n",
            b"DONE HOME\n",
            b"ACK MOVE\n",
            b"DONE MOVE\n",
            b"OK ON\n",
            b"ACK MOVE\n",
            b"DONE MOVE\n",
            b"OK OFF\n",
            b"OK ON\n",
            b"ACK MOVE\n",
            b"DONE MOVE\n",
            b"OK OFF\n",
            b"ACK MOVE\n",
            b"DONE MOVE\n",
            b"OK DISARM\n",
            b"ERR UNSTABLE\n",
            b"BOARD FFFF00001000EFFF\n",
        ]
        with patch("robot.serial.Serial", return_value=io):
            self.g.robot = Bridge("test", self.fail)
        self.assertEqual(self.g.robot.bounds, (-218, -177, 221, 180))
        self.play("e2e4")
        sent = [call.args[0] for call in io.write.call_args_list]
        self.assertEqual(sent.count(b"MAG 1\n"), 2)
        self.assertEqual(sent.count(b"MAG 0\n"), 2)
        self.assertEqual(sent[-3:], [b"DISARM\n", b"SCAN\n", b"SCAN\n"])
        self.assertIn(b"MOVE 25.000 -25.000 40\n", sent)
