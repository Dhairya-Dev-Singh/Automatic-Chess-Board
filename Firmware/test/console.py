"""Exercise the console over a pseudo-terminal on macOS or Linux. No device needed."""
import os
import pty
import select
import signal
import subprocess
import sys
import time
from pathlib import Path

master, slave = pty.openpty()
script = Path(__file__).resolve().parents[1] / "tools/console.py"
proc = subprocess.Popen([sys.executable, script, os.ttyname(slave)],
                        stdin=subprocess.PIPE, stdout=subprocess.PIPE)
received = bytearray()


def wait_for(msg, timeout=3):
    deadline = time.monotonic() + timeout
    while msg not in received:
        remain = deadline - time.monotonic()
        assert remain > 0 and select.select([master], [], [], remain)[0], received
        received.extend(os.read(master, 1024))


try:
    wait_for(b"PING\nPING\n")
    proc.stdin.write(b"STATUS\n")
    proc.stdin.flush()
    wait_for(b"STATUS\n")
    os.write(master, b"PONG\r\nSTATE OK\r\n")
    time.sleep(0.15)
    proc.send_signal(signal.SIGINT)
    wait_for(b"!\n\nDISARM\n")
    output = proc.communicate(timeout=3)[0]
    assert proc.returncode == 0 and b"STATE OK" in output and b"PONG" not in output
    print("PASS pseudo-terminal heartbeat, command forwarding, response and Ctrl-C stop")
finally:
    if proc.poll() is None:
        proc.kill()
        proc.wait()
    os.close(master)
    os.close(slave)
