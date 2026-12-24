"""CR-671, the Verifier's probe on PREPARED records: scratch projects under `scratch:` with no CR
worktree (a worktree's path there is too long for Windows). The batch is opened by the CLI; the
PRs, statuses, branches and `handback` events a Driver would have recorded are written by this
script; the commands under test are then the real CLI (and the watcher's own stack read).

    probe2.py <part> <code root> <scratch folder>    part: listing | overdue | checks
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

WT = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-671")
sys.path.insert(0, str(WT / "scenario"))
part, code_root, root = sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
sys.path.insert(0, str(code_root / "skills" / "chantier" / "scripts" / "cli" / "src"))
import run_scenario as r  # noqa: E402

PIN = Path(__file__).with_name("pin.py")
STUDY_PR = "kind: study\npr: yes\n\n## Delivered by the PR\n\n- `probe.py`: the probe"
LINK = "https://github.com/acme/demo/pull/"
r.ARGS = argparse.Namespace(forge="github", verbose=False)
r.SKILL = code_root / "skills" / "chantier"
root.mkdir(parents=True)
(root / "gitconfig").write_text("[user]\n\tname = scenario\n\temail = scenario@example.com\n")
os.environ["GIT_CONFIG_GLOBAL"] = str(root / "gitconfig")


def say(text: str = "") -> None:
    for path, name in ((root, "<scratch>"), (code_root, "<code>"), (Path.home(), "<home>")):
        for form in (str(path), path.as_posix(), str(path).replace("\\", "\\\\")):
            text = text.replace(form, name)
    print(text.replace(Path.home().name, "<user>"), flush=True)


def world(name: str):
    (root / name).mkdir()
    w = r.World(root / name)
    w.build()
    return w


def show(w, *args, at: str | None = None, only: str | None = None) -> str:
    env = {**w.env, **({"PROBE_CLOCK": at} if at else {})}
    p = subprocess.run([sys.executable, str(PIN), *map(str, args)], cwd=w.work, env=env,
                       capture_output=True, text=True, encoding="utf-8")
    say(f"$ chantier {' '.join(map(str, args))}" + (f"   [clock {at}]" if at else ""))
    lines = [x for x in p.stdout.splitlines() if not x.startswith("timing: ")]
    if only:
        lines = [x for x in lines if x.startswith(only)] or [f"(no line starting {only!r})"]
    say("\n".join(lines))
    if p.stderr.strip():
        say(f"stderr: {p.stderr.strip()}")
    say(f"-> exit {p.returncode}")
    return p.stdout


def batch_json(w) -> Path:
    return w.folder() / "batch.json"


def prepare(w, prs: dict[str, dict]) -> None:
    """Write what a Driver would have recorded: for each CR of `prs`, a branch with one commit
    on the one before it, pushed, and its PR number, head, base and status."""
    data = w.batch()
    under = "main"
    for c in data["crs"]:
        if c["id"] not in prs:
            continue
        name = f"b/{c['id'][-3:]}"
        w.sh("git", "checkout", "--quiet", "-b", name, under)
        w.sh("git", "commit", "--quiet", "--allow-empty", "-m", c["id"])
        w.sh("git", "push", "--quiet", "origin", name)
        extra = prs[c["id"]]
        c.update(branch=name, pr=f"{LINK}{extra['n']}", pr_base=under, pr_draft=False,
                 head=w.sh("git", "rev-parse", "HEAD"), status=extra.get("status", "ready"))
        under = name
    w.sh("git", "checkout", "--quiet", "main")
    batch_json(w).write_text(json.dumps(data, indent=2), encoding="utf-8", newline="\n")


def event(w, **fields) -> None:
    path = w.folder() / "events.jsonl"
    with path.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"actor": "probe", **fields}) + "\n")


def events(w) -> list[dict]:
    text = (w.folder() / "events.jsonl").read_text(encoding="utf-8")
    return [json.loads(x) for x in text.splitlines()]


def flags(w, what: str) -> None:
    say(f"record {what}: " + "; ".join(
        f"{c['id']} order={c.get('order')} stacked={bool(c.get('stacked'))}"
        for c in sorted(w.batch()["crs"], key=lambda c: c.get("order") or 0)))


def begin(w, *items) -> list[str]:
    w.start(*map(str, items), "--mode", "stack", "--slots", 3, *r.FROM_AGENTS_MD)
    w.chantier("foreman", "set", "local_probe", "--epoch", 1)
    w.env["CHANTIER_BATCH"] = w.name
    return [c["id"] for c in w.batch()["crs"]]


def listing() -> None:
    w = world("l")
    b_i = r.prepare_cr(w, "Base")[1]
    s_i = r.prepare_cr(w, "Probe", header=STUDY_PR)[1]
    n_i = r.prepare_cr(w, "Nopr", header="kind: study")[1]
    t_i = r.prepare_cr(w, "Top")[1]
    r.depends_on(s_i, b_i.name)
    b, s, n, t = begin(w, b_i, s_i, n_i, t_i)
    prepare(w, {b: {"n": 41}, s: {"n": 42}, t: {"n": 43}})
    for cr in (b, t):
        event(w, t=datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), kind="handback", cr=cr,
              result="ready")
    say(f"B={b} S={s} (study, PR #42) N={n} (study, no PR) T={t}")
    say("\n## stack with no CR, and take stack: the unplaced study with a PR")
    show(w, "stack")
    out = show(w, "take", "stack", "--epoch", 1, only="not in the chain:")
    lease = out.split("lease: stack ", 1)[1].split()[0]
    say("\n## the study below its dependency is still refused")
    show(w, "stack", s, b, t, "--lease", lease)
    flags(w, "after the refusal")
    say("\n## stack naming a study with no PR among others")
    show(w, "stack", b, n, t, "--lease", lease)
    flags(w, "after stack B N T")
    show(w, "stack")
    say("\n## then naming the study with a PR")
    show(w, "stack", b, s, t, "--lease", lease)
    flags(w, "after stack B S T")
    show(w, "stack")
    say("\n## stack naming only a CR with no place")
    show(w, "stack", n, "--lease", lease)
    flags(w, "after stack N")


def overdue() -> None:
    w = world("o")
    items = [r.prepare_cr(w, t)[1] for t in ("Low", "Mid", "Held")]
    b, c, x = begin(w, *items)
    prepare(w, {b: {"n": 41}, c: {"n": 42}, x: {"n": 43}})
    t0 = datetime.now(UTC).replace(microsecond=0)

    def at(minutes: int) -> str:
        return (t0 + timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%SZ")

    for cr in (b, c, x):
        event(w, t=at(0), kind="handback", cr=cr, result="ready")

    def status(minutes: int, label: str) -> None:
        say(f"\n-- T0+{minutes} min: {label}")
        show(w, "status", at=at(minutes), only="stack")
        q = subprocess.run([sys.executable, str(PIN), "--look"], cwd=w.work, capture_output=True,
                           env={**w.env, "PROBE_CLOCK": at(minutes)}, text=True, encoding="utf-8")
        say(f"watcher's read (a fresh watcher): {q.stdout.strip()}{q.stderr.strip()}")

    say(f"B={b} C={c} X={x}, all ready with a PR at T0 = {at(0)}")
    show(w, "order", "hold", x, at=at(1))
    status(29, "no driver has taken")
    status(31, "control: no driver has taken, overdue")
    say("")
    show(w, "take", "stack", "--epoch", 1, at=at(32), only="lease: stack")
    say("take event: " + str([{k: e.get(k) for k in ("t", "kind", "crs")}
                              for e in events(w) if e["kind"] == "take" and not e.get("cr")]))
    show(w, "agents", "set", "stack", "-", "--epoch", 1, at=at(33))
    status(34, "driver cleared without placing")
    status(64, "31 min after the clearing")
    status(100, "much later")
    say("")
    show(w, "order", "unhold", x, at=at(120))
    status(149, "29 min after X was unheld")
    status(151, "31 min after X was unheld")
    say("\n## a note on the joined CR, after it joined")
    show(w, "note", x, "a later note", at=at(160))
    status(161, "41 min after X joined, 1 min after the note")
    status(191, "31 min after the note")
    say("\n## a second take, cleared; then a new ship of a CR it left")
    show(w, "take", "stack", "--epoch", 1, at=at(200), only="lease: stack")
    show(w, "agents", "set", "stack", "-", "--epoch", 1, at=at(201))
    status(260, "cleared, nothing new")
    say(f"\n(event written as `ship` records it: kind=ship cr={c} at T0+300)")
    event(w, t=at(300), kind="ship", cr=c)
    status(329, "29 min after the new ship")
    status(331, "31 min after the new ship")
    say(f"\n## a third take, cleared; then a new ready hand-back")
    show(w, "take", "stack", "--epoch", 1, at=at(400), only="lease: stack")
    show(w, "agents", "set", "stack", "-", "--epoch", 1, at=at(401))
    status(460, "cleared, nothing new")
    event(w, t=at(500), kind="handback", cr=b, result="ready")
    say(f"\n(event written as `handback` records it: kind=handback cr={b} result=ready at T0+500)")
    status(529, "29 min after the new hand-back")
    status(531, "31 min after the new hand-back")


def checks() -> None:
    """The ship refusal's two messages and the release checks, the functions called on records."""
    from chantier.commands.foreign_head import refuse_foreign as _refuse_foreign
    from chantier.commands.driver_checks import check_release_branch
    from chantier.core.errors import ChantierError
    from chantier.core.records import BatchRecord
    from chantier.core.repo import Repo

    w = world("c")
    items = [r.prepare_cr(w, t)[1] for t in ("Low", "Mid", "High")]
    b, c, d = begin(w, *items)
    prepare(w, {b: {"n": 41}, c: {"n": 42}, d: {"n": 43}})
    os.chdir(w.work)
    repo = Repo.find()

    def record(mode="stack", **by_id) -> BatchRecord:
        data = w.batch()
        data["mode"] = mode
        for x in data["crs"]:
            x.update(by_id.get(x["id"], {}))
        return BatchRecord.model_validate(data)

    def refusal(label: str, rec: BatchRecord, cr: str, foreign: list[str]) -> None:
        by = {x.id: x for x in rec.crs}
        say(f"\n-- {label}")
        try:
            _refuse_foreign(rec, [by[i] for i in foreign], by[cr], (by[cr].pr, "main"), by[cr].head)
            say("no refusal")
        except ChantierError as e:
            say(f"refused (exit {e.code if hasattr(e, 'code') else '?'}): {e}")

    placed = {b: {"order": 1, "stacked": True}, c: {"order": 2, "stacked": True},
              d: {"order": 3, "stacked": True}}
    refusal("stacked, the foreign CR below", record(**placed), c, [b])
    refusal("stacked, two foreign CRs below", record(**placed), d, [b, c])
    refusal("stacked, one foreign CR above", record(**placed), c, [b, d])
    refusal("not stacked", record(), c, [b])
    refusal("series batch, stacked flags cleared", record("series"), c, [b])

    say("\n## release checks (check_release_branch): the release waits for B, S (study) and T")
    rel = {"kind": "release", "title": "Release v1.0.0", "order": 3, "after": [b, c],
           "status": "queued", "stacked": False, "pr": None}
    top = {"order": 2, "stacked": True, "after": []}
    study = {"kind": "study", "study_pr": True, "order": 1}
    lost = w.sh("git", "commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "lost")
    for label, fields in (
        ("study placed, its head held by the top branch", {"stacked": True}),
        ("study placed, its head NOT held by the top branch", {"stacked": True, "head": lost}),
        ("study with a PR, not placed", {"stacked": False}),
    ):
        rec = record(**{b: {**study, **fields}, c: top, d: rel})
        say(f"\n-- {label}")
        try:
            check_release_branch(repo, rec, next(x for x in rec.crs if x.id == d))
            say("no refusal")
        except ChantierError as e:
            say(f"refused: {e}")
    os.chdir(root)


{"listing": listing, "overdue": overdue, "checks": checks}[part]()
