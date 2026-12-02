"""Verifier's hand run of setup.py: every campaign, with and without --host t3code, on a local
sandbox (the dry run's environment: a bare origin, the fake gh), in a folder under the CR's scratch.

    python setup_by_hand.py <kit folder> <out folder> <label>

Writes <out>/<label>/<case>.txt (exit, stdout, stderr, run record, settings), paths normalised.
"""
import json
import shutil
import sys
from pathlib import Path

kit, out, label = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
sys.path.insert(0, str(kit))
import dry_run  # noqa: E402
import sandbox  # noqa: E402
import setup  # noqa: E402

tmp = out / label
if tmp.exists():
    shutil.rmtree(tmp)
tmp.mkdir(parents=True)
results = out / f"{label}-results"
if results.exists():
    shutil.rmtree(results)
results.mkdir()
root = str(setup.ROOT)


def norm(text: str) -> str:
    for old, new in ((str(tmp), "<TMP>"), (tmp.as_posix(), "<TMP>"), (root, "<ROOT>"),
                     (Path(root).as_posix(), "<ROOT>")):
        text = text.replace(old, new)
    text = text.replace(json.dumps(str(tmp))[1:-1], "<TMP>").replace(json.dumps(root)[1:-1], "<ROOT>")
    return text


cases = []
for campaign in ("full", "real-foreman", "real-direct", "ticket-summary", "copilot"):
    cases.append((campaign, None))
    cases.append((campaign, "t3code"))
cases += [("claude-planted", None), ("claude-planted", "t3code")]
with dry_run.dry_environment(tmp):
    world = dry_run.World(tmp, "w", dry_run.Run(tmp).base())
    for campaign, host in cases:
        name = campaign + ("--t3code" if host else "")
        ws = world.root / f"ws-{name}"
        argv = [campaign, str(ws)] + (["--host", host] if host else [])
        if campaign == "claude-planted":
            argv = [campaign, str(ws)] + (["--host", host] if host else [])
        if label == "base" and host:
            continue  # the base knows no --host
        code, so, se = dry_run.captured(setup.start, argv)
        rec = ws.with_name(ws.name + ".run.json")
        settings = ws / ".claude" / "settings.local.json"
        text = (f"argv: {argv[0]} <ws> {' '.join(argv[2:])}\nexit: {code}\n--- stdout\n{so}--- stderr\n{se}"
                f"--- run.json\n{rec.read_text(encoding='utf-8') if rec.exists() else '(none)'}\n"
                f"--- settings.local.json\n{settings.read_text(encoding='utf-8') if settings.exists() else '(none)'}\n"
                f"--- workspace exists: {ws.exists()}\n")
        (results / f"{name}.txt").write_text(norm(text), encoding="utf-8")
        print(name, code)
