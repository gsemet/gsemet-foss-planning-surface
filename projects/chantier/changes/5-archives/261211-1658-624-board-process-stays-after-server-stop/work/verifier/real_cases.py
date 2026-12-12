# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier (CR-624): one kind of client at a time on the real `chantier serve`, then
`server.stop`: how long until the process exits. argv: the head worktree, twice."""

import sys
from pathlib import Path

source = (Path(__file__).with_name("real_stop.py")).read_text(encoding="utf-8")
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], "stop"]
exec(compile(source.split("\nlib.surface()\n")[0], "real_stop.py", "exec"))  # its helpers only


def long_polls(board, answers):
    """16 long-polls held at the current rev; each one's answer time and status."""
    def body(rev):
        return json.dumps({"subs": [{"key": "b", "topic": "board", "args": {}, "rev": rev}]}).encode()

    def read(sock):
        data = b""
        while chunk := sock.recv(65536):
            data += chunk
        return data

    first = read(board.request("POST /api/v1/poll HTTP/1.1\r\nConnection: close", body(None)))
    rev = re.search(rb'"rev":\s*"([^"]+)"', first)[1].decode()
    socks = [board.request("POST /api/v1/poll HTTP/1.1\r\nConnection: close", body(rev)) for _ in range(16)]

    def wait(sock):
        data = read(sock)
        got = json.loads(data.split(b"\r\n\r\n", 1)[1])
        answers.append((time.monotonic(), f"{data.split()[1].decode()} events={len(got.get('events', got.get('data', {}).get('events', [])))}"))

    for sock in socks:
        threading.Thread(target=wait, args=(sock,), daemon=True).start()
    return socks


def deaf(board, answers):
    sock = websocket(board, rcvbuf=4096)
    for n in range(600):
        sock.sendall(frame({"t": "call", "id": f"c{n}", "op": "board.get", "args": {}}))
    return [sock]


def stalled_post(board, answers):
    sock = socket.create_connection(("127.0.0.1", board.port))
    sock.sendall(
        f"POST /api/v1/call/backlog.new HTTP/1.1\r\nHost: x\r\nX-Chantier-Board-Key: {board.key}\r\n"
        "Content-Length: 500\r\n\r\n{".encode()
    )
    return [sock]


def no_hello(board, answers):
    return [websocket(board, hello=False)]


def idle_welcomed(board, answers):
    return [websocket(board) for _ in range(5)]


CASES = {
    "no client": lambda board, answers: [],
    "5 idle WebSockets": idle_welcomed,
    "a WebSocket with no hello": no_hello,
    "16 held long-polls": long_polls,
    "a deaf WebSocket, 600 answers queued": deaf,
    "a POST whose body never ends": stalled_post,
}

lib.surface()
for name, connect in CASES.items():
    answers = []
    board = Board()
    kept = connect(board, answers)
    time.sleep(8 if "deaf" in name else 2)
    start = time.monotonic()
    status, _ = board.call("server.stop", {})
    try:
        code = board.proc.wait(timeout=45)
        end = f"exit {code} after {time.monotonic() - start:.2f} s"
    except subprocess.TimeoutExpired:
        end = "STILL RUNNING after 45 s (own tree ended)"
        subprocess.run(["taskkill", "/PID", str(board.proc.pid), "/T", "/F"], capture_output=True)
        board.proc.wait(timeout=30)
    time.sleep(0.5)
    cancelled = [line.strip() for _, line in board.out if line.startswith("Cancel ")]
    polled = f"; {len(answers)} long-polls answered {sorted({a for _, a in answers})} within {max(t for t, _ in answers) - start:.2f} s" if answers else ""
    say(f"{name}: server.stop {status}; {end}{polled}; uvicorn: {cancelled}")
    for sock in kept:
        sock.close()
