"""Second verification of CR-557, F2: the log script on CRLF, LF and mixed copies. Usage: python -I crlf.py <worktree> <scratch dir>"""

import pathlib
import subprocess
import sys

W, S = map(pathlib.Path, sys.argv[1:])
script = W / "scripts" / "requirements_log.py"
shipped = (W / "requirements/tiers/log.md").read_bytes().replace(b"\r\n", b"\n")
S.mkdir(parents=True, exist_ok=True)
log = S / "log.md"
fault = shipped.replace(b"\n\n### ", b"\n### ", 1)


def run(label, data):
    log.write_bytes(data)
    for args in (["--check"], [], ["--check"]):
        before = log.read_bytes()
        p = subprocess.run([sys.executable, str(script), *args, str(log)], capture_output=True, text=True)
        after = log.read_bytes()
        crlf = after.count(b"\r\n")
        print(f"{label} {args or ['write']}: exit {p.returncode} | {(p.stdout + p.stderr).strip()} | "
              f"written {before != after} | CRLF {crlf} bare LF {after.count(10.to_bytes(1)) - crlf} | "
              f"same text as shipped {after.replace(b'\r\n', b'\n') == shipped}")


run("good-lf", shipped)
run("good-crlf", shipped.replace(b"\n", b"\r\n"))
run("fault-lf", fault)
run("fault-crlf", fault.replace(b"\n", b"\r\n"))
run("fault-mixed", fault.replace(b"\n", b"\r\n", 2000))
