"""The second known gap: a listener on all interfaces on the helper's spare port.

Usage: python -I probe_wildcard.py <cli src folder>
"""

import random
import socket
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])

from chantier.board import binding  # noqa: E402

while True:
    port = random.randrange(20000, 30000)
    other = socket.socket()
    try:
        other.bind(("0.0.0.0", port))
        other.listen(5)
        break
    except OSError:
        other.close()

spare = socket.socket()
try:
    spare.bind(("127.0.0.1", port))
    print("the helper's spare bind succeeds (the listener is not detected):", True)
except OSError as e:
    print("the helper's spare bind fails:", e)
spare.close()
print("the board counts the port as held:", binding._held_elsewhere("127.0.0.1", port))
other.close()
