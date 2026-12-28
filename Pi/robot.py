"""Synchronous Bridge protocol. A failed operation never retries motion."""

import math
import time

import serial


class Simulation:
    bounds = (-221, -180, 221, 180)

    def execute(self, paths):
        for path in paths:
            print("DRAG", path)

    def verify(self, mask):
        pass

    def confirm(self, text):
        print("SIM", text)

    def close(self):
        pass


class Bridge:
    def __init__(self, port, confirm):
        self.confirm = confirm
        self.io = serial.Serial(
            port, 115200, timeout=0.08, write_timeout=0.2, exclusive=True
        )
        try:
            time.sleep(2)
            self.io.reset_input_buffer()
            self.request("DISARM", "OK DISARM")
            status = self.request("STATUS", "STATE ")
            if "ESTOP=0" not in status or "CAL=1" not in status:
                raise RuntimeError(status)
            if not status.startswith("STATE OK "):
                self.confirm("Inspect and acknowledge controller fault " + status)
                self.request("RESET", "OK RESET")
            fields = self.request("CAL", "CAL ").split()
            x, y, r, t = map(float, fields[3:7])
            self.bounds = (x + 3, y + 3, r, t)
        except BaseException:
            self.close()
            raise

    def request(self, cmd, prefix, timeout=2):
        self.io.write((cmd + "\n").encode())
        start = time.monotonic()
        ping = start + 0.32
        buf = bytearray()
        while time.monotonic() - start < timeout:
            if time.monotonic() >= ping:
                self.io.write(b"PING\n")
                ping = time.monotonic() + 0.32
            buf.extend(self.io.readline())
            if not buf.endswith(b"\n"):
                continue
            line = buf.decode().strip()
            buf.clear()
            if line == "PONG":
                continue
            if line.startswith(prefix):
                return line
            if line == "ACK " + cmd.split()[0]:
                continue
            raise RuntimeError(f"{cmd}: {line}")
        raise TimeoutError(cmd)

    def scan(self):
        for _ in range(20):
            result = self.request("SCAN", "")
            if result.startswith("BOARD "):
                return int(result.split()[1], 16)
            if result != "ERR UNSTABLE":
                raise RuntimeError(result)
            time.sleep(0.04)
        raise TimeoutError("Hall scan unstable")

    def verify(self, mask):
        time.sleep(0.22)
        actual = self.scan()
        if actual != mask:
            raise RuntimeError(f"Check board. Expected {mask:016X}, got {actual:016X}")

    def goto(self, point, speed):
        self.request(f"MOVE {point[0]:.3f} {point[1]:.3f} {speed}", "DONE MOVE", 45)

    def execute(self, paths):
        try:
            self.request("ARM", "OK ARM")
            self.request("HOME", "DONE HOME", 125)
            for path in paths:
                self.goto(path[0], 40)
                for a, b in zip(path, path[1:]):
                    # Bound drag duration for the independent 4 s firmware cutoff.
                    n = max(1, math.ceil(math.dist(a, b) / 75))
                    for i in range(1, n + 1):
                        dst = tuple(u + (v - u) * i / n for u, v in zip(a, b))
                        self.request("MAG 1", "OK ON")
                        time.sleep(0.10)
                        self.goto(dst, 40)
                        self.request("MAG 0", "OK OFF")
                        time.sleep(0.35)
            self.goto((0, 0), 40)
            self.request("DISARM", "OK DISARM")
        except BaseException:
            self.io.write(b"!\n")
            raise

    def close(self):
        try:
            self.io.write(b"\nDISARM\n")
        finally:
            self.io.close()
