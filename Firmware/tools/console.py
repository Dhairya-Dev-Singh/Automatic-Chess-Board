"""USB bench console. Each line is forwarded once. Never auto-arm or auto-home."""
import argparse
import select
import sys
import time

import serial


def console(port):
    next_ping = 0
    data = bytearray()
    print("Type STATUS or another line. Ctrl-C sends STOP. EOF disarms.")
    try:
        while True:
            if time.monotonic() >= next_ping:
                port.write(b"PING\n")
                next_ping = time.monotonic() + 0.35
            if select.select([sys.stdin], [], [], 0.03)[0]:
                cmd = sys.stdin.readline()
                if not cmd:
                    return
                port.write(cmd.strip().encode("ascii") + b"\n")
            data.extend(port.read(port.in_waiting))
            while b"\n" in data:
                line, _, data = data.partition(b"\n")
                if line.strip() != b"PONG":
                    print(line.decode("ascii", errors="replace").strip(), flush=True)
    except KeyboardInterrupt:
        port.write(b"!\n")
    finally:
        port.write(b"\nDISARM\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", help="ESP32 USB serial device on macOS or Linux")
    args = parser.parse_args()
    with serial.Serial(args.port, 115200, timeout=0, write_timeout=0.25) as device:
        console(device)
