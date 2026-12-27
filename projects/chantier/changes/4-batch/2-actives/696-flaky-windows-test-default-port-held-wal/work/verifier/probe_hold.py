"""The head's `_hold`, taken from its source and run alone against real sockets.

usage: python probe_hold.py <test file of the head>
"""

from __future__ import annotations

import ast
import random
import socket
import sys
from pathlib import Path


def load(path: str) -> str:
    text = Path(path).read_text(encoding="utf-8")
    for node in ast.parse(text).body:
        if getattr(node, "name", None) == "_hold":
            return ast.get_source_segment(text, node)
    raise SystemExit("no _hold")


class Draws:
    """`random` whose first draws are chosen; records every range asked for."""

    def __init__(self, first: list[int]) -> None:
        self.first, self.asked = list(first), []

    def randrange(self, low: int, high: int) -> int:
        self.asked.append((low, high))
        return self.first.pop(0) if self.first else random.randrange(low, high)


def run(source: str, count: int, draws: list[int]) -> tuple[int, int, Draws, bool, str]:
    fake = Draws(draws)
    scope = {"socket": socket, "random": fake}
    exec("from __future__ import annotations\n" + source, scope)
    held, base = scope["_hold"](count)
    listening = all(s.getsockopt(socket.SOL_SOCKET, socket.SO_ACCEPTCONN) for s in held)
    ports = ",".join(str(s.getsockname()[1] - base) for s in held)
    with socket.socket() as spare:
        spare.bind(("127.0.0.1", base + count))
        free = True
    for each in held:
        each.close()
    return base, len(held), fake, listening and free, ports


def main() -> None:
    source = load(sys.argv[1])
    for count, offset, what in (
        (1, 0, "first port taken"),
        (1, 1, "spare taken"),
        (2, 1, "second held port taken"),
    ):
        with socket.socket() as blocker:
            blocker.bind(("127.0.0.1", 24000))
            blocker.listen(1)
            drawn = 24000 - offset
            base, size, fake, good, ports = run(source, count, [drawn])
        print(
            f"count={count} {what}: draw 1 = {drawn}, result base {base}, {size} held"
            f" (offsets {ports}), draws {len(fake.asked)}, listening and spare free: {good}"
        )
        # the refused attempt must have closed every socket it bound
        with socket.socket() as again:
            if drawn != 24000:
                again.bind(("127.0.0.1", drawn))
                print(f"    port {drawn} bindable again after the refused attempt")
    for count in (1, 2):
        asked = run(source, count, [])[2].asked[0]
        print(f"count={count}: randrange{asked}, highest spare {asked[1] - 1 + count}")
    bases = {run(source, 1, [])[0] for _ in range(200)}
    print(f"200 calls: {len(bases)} different starts, {min(bases)}-{max(bases)}")


if __name__ == "__main__":
    main()
