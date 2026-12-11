"""Open connections to a scratch board and drop them with a TCP reset while it answers, as a
closed browser or a killed client does.   reset.py <surface> [count]"""

import socket
import struct
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

surface = Path(sys.argv[1]).resolve()
port = common.record(surface)["server"]["port"]
count = int(sys.argv[2]) if len(sys.argv) > 2 else 100
paths = (b"", b"board.js", b"markdown-editor.js", b"i18n.js")
for n in range(count):
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 2048)  # the board's answer stays pending
    s.settimeout(10)
    s.connect(("127.0.0.1", port))
    request = b"GET /%s HTTP/1.1\r\nHost: 127.0.0.1\r\n\r\n" % paths[n % len(paths)]
    s.sendall(request * (1 + n % 60))
    time.sleep(0.02 * (n % 5))
    if n % 3 == 0:
        s.shutdown(socket.SHUT_WR)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("HH", 1, 0))
    s.close()
print(f"{count} connections to 127.0.0.1:{port} reset")
