"""Interference for the evidence of CR-696: keeps opening ports picked by the system.

Each of 5 threads binds 127.0.0.1 port 0, holds it 0.3 s, closes it and takes another, the
threads started 60 ms apart so that at least 4 are held at any time. Prints a count every 10 s.
"""

from __future__ import annotations

import os
import socket
import threading
import time

THREADS = 5
HOLD = 0.3
opened = [0] * THREADS
lowest = [65535] * THREADS
highest = [0] * THREADS


def hold_ports(index: int) -> None:
    time.sleep(index * HOLD / THREADS)
    while True:
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
            opened[index] += 1
            lowest[index] = min(lowest[index], port)
            highest[index] = max(highest[index], port)
            time.sleep(HOLD)


def main() -> None:
    for index in range(THREADS):
        threading.Thread(target=hold_ports, args=(index,), daemon=True).start()
    print(f"interference pid {os.getpid()}: {THREADS} holders, {HOLD} s each", flush=True)
    while True:
        time.sleep(10)
        print(
            f"{time.strftime('%H:%M:%S')} opened {sum(opened)} ports,"
            f" range seen {min(lowest)}-{max(highest)}",
            flush=True,
        )


if __name__ == "__main__":
    main()
