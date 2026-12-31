"""C42 and C26 by the real flow at 25d84be: a made-up two-project surface under `scratch`, the CR's
`surface read` and `watch --surface` without and with a Board, then the base's Board on the same
records. Fictional names only; no key is printed. Run with the CR's environment:
`uv run --no-sync --project <worktree> python -B c42_probe.py <scratch folder that does not exist>`.
The surface is removed at the end, once both Boards no longer answer."""

import json
import os
import shutil
import stat
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from chantier.core import waits

HEAD = Path.home() / "Projets/chantier.worktrees/batch-38-CR-708"
BASE = Path.home() / "Projets/chantier"
TOP = Path(sys.argv[1]).resolve()
ROOT = TOP / "v"
T = "2026-12-31T10:00:00Z"
KEYS: list[str] = []
BAD: list[str] = []


def mask(text):
    for key in KEYS:
        text = text.replace(key, "<key>")
    for found, shown in ((TOP.as_posix(), "<S>"), (str(TOP), "<S>"), (Path.home().as_posix(), "~"), (str(Path.home()), "~")):
        text = text.replace(found, shown)
    return text


def say(text=""):
    print(mask(str(text)))


def check(name, good):
    say(f"{'ok  ' if good else 'FAIL'} {name}")
    if not good:
        BAD.append(name)


def env(session):
    held = {k: v for k, v in os.environ.items() if not k.startswith("CHANTIER_") and k not in ("VIRTUAL_ENV", "CLAUDE_CODE_SESSION_ID")}
    return held | {"CLAUDE_CODE_SESSION_ID": session, "T3CODE_THREAD_ID": session, "CHANTIER_HOST": "t3code", "PYTHONDONTWRITEBYTECODE": "1"}


def command(code, *args):
    return ["uv", "run", "--no-sync", "--project", str(code), "chantier", *args]


def run(code, session, *args):
    done = subprocess.run(command(code, *args), cwd=ROOT, env=env(session), capture_output=True, encoding="utf-8", timeout=90)
    say(f"$ [{'head' if code == HEAD else 'base'}] chantier {' '.join(args)}")
    say(done.stdout.rstrip())
    if done.stderr.strip():
        say("stderr: " + done.stderr.rstrip())
    say(f"exit={done.returncode}")
    say()
    return done.stdout


def git(*args, cwd):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=cwd, check=True)


def issue(n):
    return f"https://github.com/acme/orchard/issues/{n}"


def pr(n):
    return f"https://example.com/orchard/pull/{n}"


JIRA = "https://acme.atlassian.net/browse/P-5"
LOCAL = "C:/Users/someone/issue.md"


def folder(n, slug, line, name="01-intent.md"):
    rel = f"4-batch/2-actives/{n:03d}-{slug}"
    made = ROOT / "projects" / "orchard" / "changes" / rel
    made.mkdir(parents=True)
    body = f"# {slug}\n\n" + (f"issue: {line}\n" if line else "")
    (made / name).write_text(body, encoding="utf-8", newline="\n")
    return rel


def cr(n, status, title, line, name="01-intent.md", **more):
    path = folder(n, title.lower().replace(" ", "-"), line, name)
    return {"id": f"CR-{n}", "status": status, "order": n, "title": title, "branch": f"b/cr-{n}", "path": path, **more}


def wait(kind, note):
    return waits.make("w1", kind, "", None, note) | {"since": T}


def ask(n, text):
    return {"id": f"A-{n}", "text": text, "sent": T}


def batch(project, data):
    made = ROOT / "projects" / project / "changes" / "4-batch"
    made.mkdir(parents=True, exist_ok=True)
    (made / "batch.json").write_text(json.dumps(data, indent=2), encoding="utf-8", newline="\n")


def writable(function, path, _):
    os.chmod(path, stat.S_IWRITE)
    function(path)


def build():
    if TOP.exists():
        assert not (ROOT / ".git" / "chantier" / "board.json").exists() or not record().get("board")
        shutil.rmtree(TOP, onexc=writable)
    TOP.mkdir(parents=True)
    ROOT.mkdir()
    git("init", "-q", "-b", "main", cwd=ROOT)
    (ROOT / "chantier.yaml").write_text("events:\n  wake_every: 20s\n", encoding="utf-8")
    for name in ("harbor", "orchard"):
        project = ROOT / "projects" / name
        (project / ".repo").mkdir(parents=True)
        git("init", "-q", "-b", "main", cwd=project / ".repo")
        (project / "checkout.yml").write_text("repo: .repo\n", encoding="utf-8")
    git("add", "chantier.yaml", "projects/harbor/checkout.yml", "projects/orchard/checkout.yml", cwd=ROOT)
    git("commit", "-qm", "init", cwd=ROOT)
    blocked = {"blocked_reason": "needs the API token", "state_at": T}
    crs = [
        cr(1, "blocked", "Import the price list", issue(1), **blocked),
        cr(2, "ready", "Add a login page", issue(2), pr=pr(12), pr_draft=False, pr_base="main"),
        cr(3, "queued", "Sort the search results", issue(3)),
        cr(5, "working", "Choose the order", JIRA, "03-change-spec.md", waits=[wait("answer", "Which order?")]),
        cr(6, "working", "Migrate the store", issue(6), waits=[wait("approval", "may I migrate")]),
        cr(7, "working", "Publish the plugin", issue(7), kind="release", cost_usd=6.0, grant={"budget_usd": 5.0}),
        cr(8, "blocked", "Read a local note", LOCAL, **blocked),
        cr(9, "blocked", "Tidy the logs", "", **blocked),
        cr(10, "ready", "Draw the map", issue(10), pr=pr(40), pr_draft=True, pr_base="main"),
        cr(11, "working", "Count the boats", issue(11)),
        cr(12, "queued", "Name the piers", issue(12)),
        cr(13, "blocked", "Short issue reference", "#13", **blocked),
    ]
    asks = [ask(3, "CR-3: push b/cr-3 refused"), ask(10, "CR-10: push b/cr-10 refused")]
    batch("orchard", {"id": "batch-04", "status": "running", "mode": "parallel", "budget_usd": 80.0, "spent_usd": 31.5,
                      "settings": {"default_branch": "main"}, "crs": crs, "asks": asks})
    batch("harbor", {"id": "batch-07", "status": "paused", "mode": "stack", "budget_usd": 50.0, "spent_usd": 52.4,
                     "settings": {"default_branch": "main"},
                     "crs": [{"id": "CR-4", "status": "merged", "order": 4, "title": "Show the tide table", "branch": "b/cr-4",
                              "pr": "https://example.com/harbor/pull/31", "pr_merged": True}]})
    item = ROOT / "projects" / "orchard" / "changes" / "1-inbox" / "dark-mode"
    item.mkdir(parents=True)
    (item / "01-intent.md").write_text(f"# Dark mode\n\nissue: {issue(20)}\n", encoding="utf-8", newline="\n")
    (item / waits.FILE).write_text(waits.file_text([wait("answer", "Which theme?")]), encoding="utf-8", newline="\n")


def record():
    return json.loads((ROOT / ".git" / "chantier" / "board.json").read_text(encoding="utf-8"))


def call(port, key, op):
    request = urllib.request.Request(
        f"http://127.0.0.1:{port}/api/v1/call/{op}", data=b"{}", method="POST",
        headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        body = json.loads(response.read().decode("utf-8"))
    return body.get("data", body) if isinstance(body, dict) else body


def stop():
    data = record()
    port = data["board"]["port"]
    say(f"stop: POST http://127.0.0.1:{port}/api/v1/call/board.stop (PID {data['board']['pid']}, key <key>)")
    call(port, data["key"], "board.stop")
    for _ in range(60):
        time.sleep(0.5)
        if not record().get("board"):
            break
    try:
        urllib.request.urlopen(f"http://127.0.0.1:{port}", timeout=3)
        answers = True
    except OSError:
        answers = False
    check(f"the board on {port} is gone from board.json and no longer answers", not record().get("board") and not answers)


def start_board(code, session):
    """A Board on 127.0.0.1 and a free port, over the surface, once `board.json` records it."""
    server = subprocess.Popen(command(code, "board", "--host", "127.0.0.1", "--port", "0", "--stop-idle", "--seatless", "--ui", "none"),
                              cwd=ROOT, env=env(session), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(120):
        time.sleep(0.5)
        if (ROOT / ".git" / "chantier" / "board.json").exists() and record().get("board"):
            return server
    raise SystemExit(f"the board did not record itself, exit={server.poll()}")


def board_get():
    data = record()
    KEYS.extend(k for k in (data["key"], data["read_key"]) if k not in KEYS)
    port = data["board"]["port"]
    return call(port, data["key"], "board.get"), call(port, data["read_key"], "board.get")


def lines_of(text, *marks):
    return [x.strip() for x in text.splitlines() if all(m in x for m in marks)]


def expect(label, found, link, alone=True):
    good = bool(found) and all(link in x for x in found)
    check(f"{label}: {len(found)} line(s), each holds {mask(link)}", good)


def judge(read, watch, board):
    """Each CR's link in the lines of `read` and `watch`; `board`: whether a Board runs."""
    def other(n, slug):
        return "&v=batch&b=batch-04" if board else f"/changes/4-batch/2-actives/{n:03d}-{slug}"

    wanted = {
        1: (issue(1), True), 2: (pr(12), True), 3: (issue(3), True), 5: (JIRA, True), 6: (issue(6), True),
        7: (issue(7), True), 8: (other(8, "read-a-local-note"), True), 9: (other(9, "tidy-the-logs"), True),
        10: (pr(40), True), 11: (issue(11), False), 12: (issue(12), False), 13: (other(13, "short-issue-reference"), True),
    }
    for n, (link, told) in wanted.items():
        listed = [x.strip() for x in read.splitlines() if x.startswith("    ") and (f"CR-{n} " in x or f"CR-{n}:" in x or f"release CR-{n}'s" in x)]
        expect(f"surface read, CR-{n}", listed, link)
        if watch is None:
            continue
        said = [x for x in watch.splitlines() if x.startswith("watch: orchard") and (f"CR-{n} " in x or f"CR-{n}:" in x or f"on CR-{n} " in x)]
        if told:
            expect(f"watch, CR-{n}", said, link)
        else:
            check(f"watch, CR-{n}: nothing told of a CR with nothing to tell", not said)
    expect("surface read, inbox item", lines_of(read, "inbox item dark-mode"), issue(20))
    if watch is not None:
        expect("watch, inbox item", lines_of(watch, "inbox item dark-mode"), issue(20))
    check("no line holds a key", not any(k in read + (watch or "") for k in KEYS))


build()
say("== No Board")
read = run(HEAD, "probe-a", "surface", "read")
judge(read, None, False)

say("\n== With the CR's Board")
server = start_board(HEAD, "probe-head-board")
try:
    watch = run(HEAD, "probe-b", "watch", "--surface")
    full, public = board_get()
    read = run(HEAD, "probe-b", "surface", "read")
    judge(read, watch, True)
finally:
    stop()
    say(f"head board process exit={server.wait(timeout=30)}")
head_needs = {p["id"]: p["needs_you"] for p in full["projects"]}
for name, line in ((p["id"], p) for p in public["projects"]):
    say(f"read key, {name}: {len(line['surface_events'])} surface_events, any text: {any('text' in e for e in line['surface_events'])}")
check("read key: no event holds a text", not any("text" in e for p in public["projects"] for e in p["surface_events"]))
check("read key: the local path of an issue line is nowhere in board.get", "someone/issue.md" not in json.dumps(public))
pages = [e.get("forge_page") for p in public["projects"] for e in [*p["needs_you"], *p["surface_events"]] if e.get("forge_page")]
check(f"read key: every forge_page is a web address ({len(pages)})", all(x.startswith("https://") for x in pages))

say("\n== C26: the base's Board on the same records")
server = start_board(BASE, "probe-base")
try:
    base_full, _ = board_get()
    say(f"base board source ends with: {record()['board'].get('source', '').replace(chr(92), '/').split('Projets/')[-1]}")
finally:
    stop()
    say(f"base board process exit={server.wait(timeout=30)}")
base_needs = {p["id"]: p["needs_you"] for p in base_full["projects"]}
for name in base_needs:
    say(f"{name}: base {sorted((n['kind'], n['cr'] or n['item']) for n in base_needs[name])}")
    say(f"{name}: head {sorted((n['kind'], n['cr'] or n['item']) for n in head_needs[name])}")
stripped = {k: [{f: v for f, v in n.items() if f != "forge_page"} for n in v] for k, v in head_needs.items()}
check(f"needs_you equal, entry by entry and in order, forge_page apart ({sum(map(len, base_needs.values()))} entries)", stripped == base_needs)
check("the base's entries have no forge_page", not any("forge_page" in n for v in base_needs.values() for n in v))
check("the base's lines have no surface_events", not any("surface_events" in p for p in base_full["projects"]))
added = {f for p in full["projects"] for f in p} - {f for p in base_full["projects"] for f in p}
say(f"fields of a project's line the head adds: {sorted(added)}")


say(f"\nFAILED checks: {BAD or 'none'}")
if not any("board" in name for name in BAD):
    shutil.rmtree(TOP, onexc=writable)
    say(f"scratch surface removed: {not TOP.exists()}")
