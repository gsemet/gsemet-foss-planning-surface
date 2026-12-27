"""C12/C4/C5 at the byte level: line endings and byte order mark of the files that stay."""

import difflib

from probe_common import SCRATCH, check, copy, run, save, say

BASE = SCRATCH / "demo" / "baseline"
TIERS = "requirements/tiers"


def files(project):
    found = [project / "requirements/config.yml", project / TIERS / "log.md"]
    return found + sorted((project / TIERS).rglob("*RS-*.md"))


def shape(data):
    return (data.startswith(b"\xef\xbb\xbf"), data.count(b"\r\n"), data.count(b"\n") - data.count(b"\r\n"))


say("each case rewrites every prepared file with one line ending; the BOM goes on config.yml and log.md, "
    "since a requirement file with a BOM is refused by every command")

for label, eol, bom in [("lf", b"\n", b""), ("crlf", b"\r\n", b""), ("crlf-bom", b"\r\n", b"\xef\xbb\xbf")]:
    say(f"\n== {label}")
    project = copy(BASE, f"demo/bytes-{label}")
    for path in files(project):
        data = path.read_bytes().removeprefix(b"\xef\xbb\xbf").replace(b"\r\n", b"\n")
        mark = bom if path.name in ("config.yml", "log.md") else b""
        path.write_bytes(mark + data.replace(b"\n", eol))
    before = {p: p.read_bytes() for p in files(project)}
    result = run(project, "purge", "--path", "requirements", "--yes")
    check(f"{label}: purge exit 0", result.returncode == 0)
    for path, old in before.items():
        if not path.exists():
            continue
        new = path.read_bytes()
        if new == old:
            continue
        name = path.relative_to(project).as_posix()
        had, has = shape(old), shape(new)
        removed, added = [], []
        matcher = difflib.SequenceMatcher(a=old.splitlines(True), b=new.splitlines(True), autojunk=False)
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag != "equal":
                removed += old.splitlines(True)[i1:i2]
                added += new.splitlines(True)[j1:j2]
        say(f"{name}: (bom, crlf, lf) {had} -> {has}; lines removed {len(removed)}, added {len(added)}")
        for line in removed:
            say(f"    - {line!r}")
        for line in added:
            say(f"    + {line!r}")
        check(f"{label}: {name} keeps its byte order mark", had[0] == has[0])
        check(f"{label}: {name} keeps its line endings", (had[2] == 0) == (has[2] == 0) and (had[1] == 0) == (has[1] == 0))
save("bytes.log")
