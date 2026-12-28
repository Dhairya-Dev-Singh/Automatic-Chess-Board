"""Chess rules and physical planning. Units are millimetres from the field centre."""

import heapq
import math
import time
from pathlib import Path

import chess
import chess.engine
import chess.pgn


def xy(square):
    return (square % 8 * 50 - 175, square // 8 * 50 - 175)


def distances(a, b, p):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy or 1)
    t = min(1, max(0, t))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def route(start, end, obstacles, bounds):
    """A* on half-square lanes and tray approaches. Check whole segments."""
    left, bottom, right, top = bounds

    def inside(p):
        return left <= p[0] <= right and bottom <= p[1] <= top

    def clear(a, b):
        return all(distances(a, b, p) >= 23 for p in obstacles)

    if (
        not inside(start)
        or not inside(end)
        or not clear(start, start)
        or not clear(end, end)
    ):
        raise ValueError(f"Blocked or outside calibration: {start} -> {end}")
    if clear(start, end):
        return [start, end]
    nodes = {
        (x, y)
        for x in [*range(-175, 176, 25), -198, 198]
        for y in range(-175, 176, 25)
        if inside((x, y))
    }
    for x, y in (start, end):
        nodes.add((x, y))
        if abs(x) > 200:
            nodes.add((198 if x > 0 else -198, y))
    queue = [(0, 0, start)]
    cost, prev = {start: 0}, {}
    while queue:
        _, g, a = heapq.heappop(queue)
        if g > cost[a]:
            continue
        if a == end:
            path = [a]
            while path[-1] != start:
                path.append(prev[path[-1]])
            path.reverse()
            result = [start]
            while result[-1] != end:
                k = path.index(result[-1])
                result.append(
                    next(p for p in reversed(path[k + 1 :]) if clear(result[-1], p))
                )
            return result
        for b in sorted(nodes):
            d = math.dist(a, b)
            if d > 36 or g + d >= cost.get(b, math.inf) or not clear(a, b):
                continue
            cost[b], prev[b] = g + d, a
            heapq.heappush(queue, (g + d + math.dist(b, end), g + d, b))
    raise ValueError(f"No clear path: {start} -> {end}")


def candidates(board, mask, emptied):
    """A capture needs evidence of the victim leaving its square."""
    result = []
    for move in list(board.legal_moves):
        if board.is_capture(move) and not board.is_en_passant(move):
            if not emptied & chess.BB_SQUARES[move.to_square]:
                continue
        board.push(move)
        if board.occupied == mask:
            result.append(move)
        board.pop()
    return result


class Detector:
    def __init__(self):
        self.last = None
        self.emptied = 0

    def feed(self, board, mask, now):
        if mask == board.occupied:
            self.__init__()
            return []
        self.emptied |= board.occupied & ~mask
        if self.last != mask:
            self.last, self.since = mask, now
            return []
        if now - self.since < 0.45:
            return []
        moves = candidates(board, mask, self.emptied)
        # Moving the rook first can resemble an ordinary rook move.
        for m in moves:
            if board.piece_type_at(m.from_square) == chess.ROOK:
                for castle in board.generate_castling_moves():
                    if (m.from_square % 8, m.to_square % 8) == (
                        (7, 5) if board.is_kingside_castling(castle) else (0, 3)
                    ):
                        return []
        return moves


def actions(board, move, pieces, bounds):
    if move not in board.legal_moves:
        raise ValueError("Illegal move")
    result = []
    if board.is_capture(move):
        victim = move.to_square
        if board.is_en_passant(move):
            victim += -8 if board.turn else 8
        source = xy(victim)
        side = -221 if board.color_at(victim) else 221
        slots = [(side, y) for y in range(-180, 181, 24)]
        for slot in sorted(slots, key=lambda p: math.dist(source, p)):
            if slot in pieces:
                continue
            try:
                route(source, slot, pieces - {source}, bounds)
            except ValueError:
                continue
            result.append((source, slot))
            break
        else:
            raise ValueError("No reachable capture slot")
    result.append((xy(move.from_square), xy(move.to_square)))
    if board.is_castling(move):
        rank = move.from_square // 8 * 8
        a, b = (7, 5) if board.is_kingside_castling(move) else (0, 3)
        result.append((xy(rank + a), xy(rank + b)))
    return result


def plan(pieces, moves, bounds):
    state, paths = pieces.copy(), []
    for a, b in moves:
        if a not in state or b in state:
            raise ValueError("Physical inventory mismatch")
        state.remove(a)
        paths.append(route(a, b, state, bounds))
        state.add(b)
    return paths, state


class Game:
    def __init__(self, robot, folder, level=5):
        self.robot = robot
        self.folder = Path(folder)
        self.level = level
        self.new()

    def new(self):
        self.board = chess.Board()
        self.pieces = {xy(s) for s in self.board.piece_map()}
        self.history = []
        self.file = self.folder / f"game-{time.time_ns()}.pgn"

    def save(self):
        game = chess.pgn.Game.from_board(self.board)
        game.headers.update(
            Event="Gambit",
            White="Player",
            Black=f"Stockfish level {self.level}",
            Date=time.strftime("%Y.%m.%d"),
        )
        self.folder.mkdir(parents=True, exist_ok=True)
        tmp = self.file.with_suffix(".tmp")
        tmp.write_text(str(game) + "\n\n", encoding="utf8")
        tmp.replace(self.file)

    def play(self, move, manual=False):
        pairs = actions(self.board, move, self.pieces, self.robot.bounds)
        if manual:
            state = self.pieces.copy()
            for a, b in pairs:
                state.remove(a)
                state.add(b)
            if self.board.is_capture(move):
                self.robot.confirm(
                    f"Place the captured piece at tray centre {pairs[0][1]} mm"
                )
        else:
            paths, state = plan(self.pieces, pairs, self.robot.bounds)
            self.robot.execute(paths)
        if move.promotion:
            self.robot.confirm(
                f"Exchange pawn on {chess.square_name(move.to_square)} "
                f"for {chess.piece_name(move.promotion)}. Keep the pawn for reset"
            )
        after = self.board.copy()
        after.push(move)
        self.robot.verify(after.occupied)
        self.board = after
        self.history.append((pairs, move.promotion))
        self.pieces = state
        self.save()

    def reset(self):
        # Undo in reverse chronological order so all destinations are vacant again.
        state, batches = self.pieces.copy(), []
        for pairs, promotion in reversed(self.history):
            paths, state = plan(
                state, [(b, a) for a, b in reversed(pairs)], self.robot.bounds
            )
            batches.append((paths, promotion, pairs[-1][1]))
        self.robot.verify(self.board.occupied)
        board = self.board.copy()
        for paths, promotion, square in batches:
            if promotion:
                self.robot.confirm(
                    f"Restore the original pawn at {square} before continuing"
                )
            self.robot.execute(paths)
            board.pop()
            self.robot.verify(board.occupied)
        self.new()


def reply(engine, board, level):
    if not 0 <= level <= 20:
        raise ValueError("Skill level must be 0–20")
    engine.configure({"Skill Level": level})
    return engine.play(board, chess.engine.Limit(time=0.15 + level * 0.035)).move
