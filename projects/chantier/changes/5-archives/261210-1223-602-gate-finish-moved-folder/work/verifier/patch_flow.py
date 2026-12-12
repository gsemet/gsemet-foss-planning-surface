"""Writes flow2.py: flow.py plus runs whose log folder is moved before the gate's last note."""

from pathlib import Path

here = Path(__file__).parent
text = (here / "flow.py").read_text("utf-8")

commands = '''    f"    late_ok: '\\"{py}\\" \\"{late_ok.as_posix()}\\"'\\n"
    f"    late_bad: '\\"{py}\\" \\"{late_bad.as_posix()}\\"'\\n"
    f"    slow: '''
text = text.replace("""    f"    slow: """, commands, 1)
text = text.replace(
    "py = Path(sys.executable).as_posix()\n",
    '''py = Path(sys.executable).as_posix()
late_ok, late_bad = home / "late_ok.py", home / "late_bad.py"
body = "print('suite running', flush=True)\\nimport time\\ntime.sleep(3)\\n"
late_ok.write_text(body)
late_bad.write_text(body + "raise SystemExit(3)\\n")
''',
)
moved_runs = '''
def move_under(name: str, stop: bool) -> None:
    """Run `gate`, and rename its log folder as soon as the system lets go of the log."""
    say(f"\\n## log folder moved before the last note: {name}{' then --stop' if stop else ''}")
    before = set(logs())
    p = subprocess.Popen(
        [sys.executable, "-m", "chantier", "gate", cid, name],
        cwd=work, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True, encoding="utf-8",
    )
    deadline = time.monotonic() + 30
    new: set[Path] = set()
    while time.monotonic() < deadline:
        new = set(logs()) - before
        if new and "\\nsuite running" in next(iter(new)).read_text("utf-8"):
            break
        time.sleep(0.05)
    (log,) = new
    time.sleep(0.5)
    stopper = None
    if stop:
        stopper = subprocess.Popen(
            [sys.executable, "-m", "chantier", "gate", cid, "--stop"],
            cwd=work, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8",
        )
    dest = log.parent.with_name(f"moved-{name}{'-stop' if stop else ''}")
    refused = 0
    while True:
        try:
            log.parent.rename(dest)
            break
        except PermissionError:
            refused += 1
            if time.monotonic() > deadline:
                raise
    if stopper:
        o, e = stopper.communicate(timeout=60)
        say(f"gate --stop [exit {stopper.returncode}]\\n{o}{e}")
    out, err = p.communicate(timeout=60)
    say(f"$ chantier gate {cid} {name}\\n[exit {p.returncode}]\\n--- stdout\\n{out}--- stderr\\n{err}")
    say(f"renames refused while the suite held the log: {refused > 0}")
    say("Traceback in stderr: " + str("Traceback" in err))
    global seen
    say("gate events added: " + json.dumps(gate_events()[seen:]))
    seen = len(gate_events())
    kept = (dest / log.name).read_text("utf-8")
    say("moved log holds a result: line: " + str("result:" in kept))
    say("moved log:\\n" + kept)
    time.sleep(1.1)


move_under("late_ok", False)
move_under("late_bad", False)
move_under("late_ok", True)

say("\\n## cancel while the gate runs")
'''
text = text.replace('\nsay("\\n## cancel while the gate runs")\n', moved_runs, 1)
(here / "flow2.py").write_text(text, encoding="utf-8")
