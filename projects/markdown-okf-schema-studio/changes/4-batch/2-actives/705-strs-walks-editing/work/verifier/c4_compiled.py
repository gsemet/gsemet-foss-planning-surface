"""Run each walk unbroken, then with one temporary break in the compiled JS of the scratch copy (argv[1]); restore."""
import os, pathlib, re, subprocess, sys

copy = pathlib.Path(sys.argv[1])
E = "editing.test.js"
SWITCH = ".then(() => this.edits.flushPageEdits(session))"
BREAKS = [
    ("001-S1 ticked box writes [ ] back", "a click ticks a task",
     "out/src/core/render/checkboxMarkers.js", 'replacement: checked ? "x" : " ",', 'replacement: " ",'),
    ("004-S2 no flush on document switch", "text typed just before a link",
     "out/src/session/previewManager.js", SWITCH, ".then(() => undefined)"),
    ("009-S1 each autosave its own undo step", "an edit of a CRLF document",
     "out/src/session/features/blockEdits.js", '? "join" : "start"', '? "start" : "start"'),
]
env = dict(os.environ, STUDIO_REQUIRE_CHROMIUM="1")


def walk(pattern):
    cmd = ('fnm exec --using=24 -- node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec '
           f'"--test-name-pattern={pattern}" out/test/walks/{E}')
    run = subprocess.run(cmd, cwd=copy, capture_output=True, shell=True, env=env)
    log = (run.stdout + run.stderr).decode("utf-8", "replace")
    counts = " ".join(re.findall(r"ℹ ((?:tests|pass|fail|skipped) \d+)", log))
    lines = [l.strip() for l in log.splitlines()
             if re.search(r"Error|timed out|!==|Timeout|the |waiting", l) and not l.strip().startswith("at ")]
    return run.returncode, counts, lines, log


for name, pattern, rel, old, new in BREAKS:
    rc, counts, lines, log = walk(pattern)
    print(f"{name}: unbroken: exit {rc}; {counts}", flush=True)
    if rc:
        print(log[-1500:])
    path = copy / rel
    original = path.read_bytes()
    try:
        text = original.decode("utf-8")
        found = text.count(old)
        assert found >= 1, f"{name}: {rel}: not found"
        # The first occurrence of SWITCH is the one of a document switch ("before the switch").
        at = text.index(old)
        path.write_bytes((text[:at] + new + text[at + len(old):]).encode("utf-8"))
        rc, counts, lines, _ = walk(pattern)
        print(f"{name}: broken ({found} match, first one replaced): exit {rc}; {counts}", flush=True)
        for line in lines[:4]:
            print("     ", line[:230])
    finally:
        path.write_bytes(original)
