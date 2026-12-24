"""CR-671, the Verifier's probe: the real CLI on scratch projects of its own, the scenario's fake
forge. Run with the CR worktree's .venv python:

    probe.py <part> <code root> <scratch folder>

<part>: chain (claims 1, 2), ship (claim 3), overdue (claim 4), case (the new scenario case
`study_stack` alone). <code root>: the checkout whose CLI and cards are run (head or base); the
harness is always the head's scenario. The scratch folder must not exist yet."""

import argparse
import json
import os
import subprocess
import sys
from datetime import timedelta
from pathlib import Path

WT = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-671")
sys.path.insert(0, str(WT / "scenario"))
import run_scenario as r  # noqa: E402

PIN = Path(__file__).with_name("pin.py")
STUDY_PR = "kind: study\npr: yes\n\n## Delivered by the PR\n\n- `probe.py`: the probe"
part, code_root, root = sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
r.ARGS = argparse.Namespace(forge="github", verbose=part == "case")
r.SKILL = code_root / "skills" / "chantier"
root.mkdir(parents=True)
(root / "gitconfig").write_text("[user]\n\tname = scenario\n\temail = scenario@example.com\n")
os.environ["GIT_CONFIG_GLOBAL"] = str(root / "gitconfig")


def clean(text: str) -> str:
    """No scratch path, no home folder in what is kept."""
    for path, name in ((root, "<scratch>"), (code_root, "<code>"), (Path.home(), "<home>")):
        for form in (str(path), path.as_posix(), str(path).replace("\\", "\\\\")):
            text = text.replace(form, name)
    return text.replace(Path.home().name, "<user>")


def say(text: str = "") -> None:
    print(clean(text), flush=True)


def world(name: str) -> "r.World":
    (root / name).mkdir()
    w = r.World(root / name)
    w.build()
    r.OPENED.clear()
    return w


def show(w, *args, at: str | None = None, env: dict | None = None) -> tuple[int, str]:
    """One CLI call, printed as made: its exit code, stdout and stderr."""
    more = {**(env or {}), **({"PROBE_CLOCK": at} if at else {})}
    argv = [sys.executable, str(PIN), *map(str, args)]
    p = subprocess.run(argv, cwd=w.work, env={**w.env, **more}, capture_output=True, text=True,
                       encoding="utf-8")
    say(f"$ chantier {' '.join(map(str, args))}" + (f"   [clock {at}]" if at else ""))
    say("\n".join(x for x in p.stdout.splitlines() if not x.startswith("timing: ")))
    if p.stderr.strip():
        say(f"stderr: {p.stderr.strip()}")
    say(f"-> exit {p.returncode}")
    return p.returncode, p.stdout + p.stderr


def record(w, what: str = "") -> None:
    say(f"record {what}: " + "; ".join(
        f"{c['id']} kind={c.get('kind') or 'change'} order={c.get('order')} "
        f"stacked={bool(c.get('stacked'))} pr={'#' + c['pr'].rsplit('/', 1)[1] if c.get('pr') else '-'}"
        for c in sorted(w.batch()["crs"], key=lambda c: c.get("order") or 0)))


def begin(w, *items, slots: int = 3):
    w.start(*map(str, items), "--mode", "stack", "--slots", slots, *r.FROM_AGENTS_MD)
    w.chantier("foreman", "set", "local_probe", "--epoch", 1)
    w.env["CHANTIER_BATCH"] = w.name
    return r.Foreman(w, epoch=1), [c["id"] for c in w.batch()["crs"]]


def report(w, cr: str, name: str) -> None:
    (w.at(w.cr(cr)["path"]) / name).write_text("# Report\n\nIt runs.\n")


def on_path(w) -> dict:
    key = next(k for k in w.env if k.upper() == "PATH")
    return {key: f"{w.fake.parent}{os.pathsep}{w.env[key]}"}


def chain() -> None:
    w = world("a")
    b_i = r.prepare_cr(w, "Base")[1]
    s_i = r.prepare_cr(w, "Study probe", header=STUDY_PR)[1]
    t_i = r.prepare_cr(w, "Top")[1]
    p_i = r.prepare_cr(w, "Pruning pass", header="kind: pruning")[1]
    n_i = r.prepare_cr(w, "Study without PR", header="kind: study")[1]
    r.depends_on(s_i, b_i.name)
    f, (b, s, t, p, n) = begin(w, b_i, s_i, t_i, p_i, n_i)
    br = lambda cr: w.cr(cr)["branch"]  # noqa: E731
    say(f"B={b} S={s} (study, pr) T={t} P={p} (pruning) N={n} (study, no PR)")
    f.take(b)
    r.driver_round(w, b, "base.py", "BASE = 1\n")
    w.ready(b, w.cr(b)["pr"])
    f.take(s)
    r.driver_round(w, s, "probe.py", "PROBE = 1\n", base=br(b))
    report(w, s, "04-study-report.md")
    w.ready(s, w.cr(s)["pr"])
    f.take(t)
    r.driver_round(w, t, "top.py", "TOP = 1\n", base=br(b))
    w.ready(t, w.cr(t)["pr"])
    f.take(p)
    r.driver_round(w, p, "prune.py", "PRUNE = 1\n", base="main")
    report(w, p, "04-pruning-report.md")
    w.ready(p, w.cr(p)["pr"])
    say(f"branches: B={br(b)} S={br(s)} T={br(t)}")
    say(f"S reads before placing: {r.drawn(w, s)[1].get('readiness')}")
    say("\n## take stack, and stack with no CR, before any placing")
    _, out = show(w, "take", "stack", "--epoch", 1)
    lease = out.split("lease: stack ", 1)[1].split()[0]
    show(w, "stack")
    record(w, "before")
    say("\n## stack with the study below its dependency")
    show(w, "stack", s, b, t, "--lease", lease)
    record(w, "after the refusal")
    say("\n## stack B N S T")
    show(w, "stack", b, n, s, t, "--lease", lease)
    record(w, "after stack B N S T")
    show(w, "stack")
    r.restack(w, t, s)
    say(f"(T rebased onto S's branch, its PR based on it, shipped)")
    show(w, "push", s, "--unit", "stack", "--lease", lease)
    w.gh(heads={w.cr(c)["pr"].rsplit("/", 1)[1]: br(c) for c in (b, s, t, p)})
    before = len(r.forge_calls(w))
    show(w, "forge-stack", "create", env=on_path(w))
    say("forge calls that wrote a stack: " + str(
        [x for x in r.forge_calls(w)[before:] if "POST" in x and any("stacks" in y for y in x)]))
    show(w, "stack", "--out-of-draft", b, s, t, "--lease", lease)
    show(w, "forge-stack", "show", env=on_path(w))
    say(f"S reads once placed: {r.drawn(w, s)[1].get('readiness')}")
    say("\n## the pruning CR placed on top")
    show(w, "stack", b, s, t, p, "--lease", lease)
    record(w, "after stack B S T P")
    show(w, "stack")
    say("\n## stack naming only a CR with no place")
    show(w, "stack", n, "--lease", lease)
    record(w, "after stack N")


def ship() -> None:
    w = world("b")
    items = [r.prepare_cr(w, t)[1] for t in ("Low", "Middle", "High")]
    f, (b, c, d) = begin(w, *items)
    br = lambda cr: w.cr(cr)["branch"]  # noqa: E731
    link = lambda cr: w.cr(cr)["pr"]  # noqa: E731
    state = lambda cr: (w.cr(cr)["head"][:7], w.cr(cr).get("pr_base"), w.cr(cr).get("pr_draft"))  # noqa: E731
    for cr in (b, c, d):  # all taken before any is ready: each starts on the default branch
        f.take(cr)
    for cr, name in ((b, "low.py"), (c, "middle.py"), (d, "high.py")):
        r.driver_round(w, cr, name, "X = 1\n", base="main")
        w.ready(cr, link(cr))
    say(f"B={b} C={c} D={d}, each PR on main, out of draft")

    say("\n## C carries B's commit, C not placed by any stack: the other message")
    r.rebase_onto(w, c, b)
    was = state(c)
    show(w, "ship", c, link(c))
    say(f"C's recorded (head, pr_base, pr_draft): {was} then {state(c)}")
    _, out = show(w, "take", "stack", "--epoch", 1)
    lease = out.split("lease: stack ", 1)[1].split()[0]

    say("\n## C placed BELOW B, its head carrying B's commit: the foreign CR is not below it")
    show(w, "stack", c, b, d, "--lease", lease)
    show(w, "ship", c, link(c))

    say("\n## C placed above B: the stack's way out (no stack stands)")
    show(w, "stack", b, c, d, "--lease", lease)
    was, events = state(c), len(events_of(w))
    show(w, "ship", c, link(c))
    say(f"C's recorded (head, pr_base, pr_draft): {was} then {state(c)}; events added: "
        f"{len(events_of(w)) - events}")
    say("-- follow it: PR to draft on the forge, stack --draft, ship, forge-stack create")
    r.forge_draft(w, link(c), True)
    show(w, "stack", "--draft", c, "--lease", lease)
    show(w, "ship", c, link(c))
    w.gh(heads={link(x).rsplit("/", 1)[1]: br(x) for x in (b, c)})
    show(w, "forge-stack", "create", env=on_path(w))
    bases = json.loads(w.gh_state.read_text()).get("bases", {})
    say(f"C's base on the forge: {bases.get(link(c).rsplit('/', 1)[1])}; B's branch: {br(b)}")

    say("\n## D placed above C while a stack stands: the way out by forge-stack rebuild")
    r.rebase_onto(w, d, c)
    show(w, "ship", d, link(d))
    r.forge_draft(w, link(d), True)
    show(w, "stack", "--draft", d, "--lease", lease)
    show(w, "ship", d, link(d))
    w.gh(heads={link(x).rsplit("/", 1)[1]: br(x) for x in (b, c, d)})
    show(w, "forge-stack", "rebuild", "--lease", lease, env=on_path(w))
    bases = json.loads(w.gh_state.read_text()).get("bases", {})
    say(f"D's base on the forge: {bases.get(link(d).rsplit('/', 1)[1])}; C's branch: {br(c)}")


def events_of(w) -> list[dict]:
    found = sorted(w.folder().rglob("events*.jsonl"))
    return [json.loads(x) for p in found for x in p.read_text(encoding="utf-8").splitlines()]


def overdue() -> None:
    w = world("c")
    items = [r.prepare_cr(w, t)[1] for t in ("Low", "Middle", "Held")]
    f, (b, c, x) = begin(w, *items)
    br = lambda cr: w.cr(cr)["branch"]  # noqa: E731
    f.take(b)
    r.driver_round(w, b, "low.py", "X = 1\n")
    w.ready(b, w.cr(b)["pr"])
    f.take(c)
    r.driver_round(w, c, "middle.py", "X = 1\n", base=br(b))
    w.ready(c, w.cr(c)["pr"])
    f.take(x)
    r.driver_round(w, x, "held.py", "X = 1\n", base=br(c))
    w.ready(x, w.cr(x)["pr"])
    say(f"B={b} C={c} X={x}, all ready with a PR")
    show(w, "order", "hold", x)
    t0 = r.datetime.now(r.timezone.utc).replace(microsecond=0)

    def at(minutes: int) -> str:
        return (t0 + timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%SZ")

    def status(minutes: int, label: str, look: bool = True) -> None:
        say(f"\n-- status at T0+{minutes} min ({at(minutes)}): {label}")
        p = subprocess.run([sys.executable, str(PIN), "status"], cwd=w.work, capture_output=True,
                           env={**w.env, "PROBE_CLOCK": at(minutes)}, text=True, encoding="utf-8")
        lines = [ln for ln in p.stdout.splitlines() if ln.startswith("stack")]
        say("\n".join(lines) or "(no stack line)")
        if p.returncode or p.stderr.strip():
            say(f"exit {p.returncode} {p.stderr.strip()}")
        if look:
            q = subprocess.run([sys.executable, str(PIN), "--look"], cwd=w.work,
                               capture_output=True, env={**w.env, "PROBE_CLOCK": at(minutes)},
                               text=True, encoding="utf-8")
            say(f"watcher read: {q.stdout.strip()}{q.stderr.strip()}")

    say(f"T0 = {at(0)}")
    status(29, "no driver has taken: not overdue yet")
    status(31, "control: no driver has taken: overdue")
    say("")
    show(w, "take", "stack", "--epoch", 1, at=at(32))
    say("take event: " + str([{k: e.get(k) for k in ("t", "kind", "cr", "crs")}
                              for e in events_of(w) if e["kind"] == "take" and not e.get("cr")]))
    show(w, "agents", "set", "stack", "-", "--epoch", 1, at=at(33))
    status(34, "driver cleared without placing")
    status(64, "31 min after the clearing")
    status(100, "much later, fresh watcher")
    say("")
    show(w, "order", "unhold", x, at=at(120))
    status(149, "29 min after X was unheld")
    status(151, "31 min after X was unheld: overdue again")
    say("\n## a note on the joined CR after it joined")
    show(w, "note", x, "a later note", at=at(160))
    status(161, "41 min after X joined, 1 min after the note")
    status(191, "31 min after the note")

    say("\n## a second take, cleared, then a new ship of a CR it left")
    show(w, "take", "stack", "--epoch", 1, at=at(200))
    show(w, "agents", "set", "stack", "-", "--epoch", 1, at=at(201))
    status(260, "cleared, nothing new")
    say("")
    show(w, "ship", c, w.cr(c)["pr"], at=at(300))
    status(329, "29 min after the new ship")
    status(331, "31 min after the new ship")


def case() -> None:
    w = world("k")
    r.study_stack(w)
    say("\n".join(x for x in r.LOG if x.startswith("- [")) if not r.ARGS.verbose else "")
    say(f"checks: {r.CHECKS['pass']} pass, {r.CHECKS['fail']} fail")
    for label in r.FAILED:
        say(f"failed: {label}")


if part == "case":
    note = r.note
    r.note = lambda line: (r.LOG.append(line), say(line) if line.startswith(("- [", "##")) else None)
{"chain": chain, "ship": ship, "overdue": overdue, "case": case}[part]()
