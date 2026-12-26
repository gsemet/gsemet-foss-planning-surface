"""Verifier probe for CR-684: a real Board server, real second clones (Mac, PC), made-up T3 Code
stores and Claude transcripts. One script, run against the head's CLI (`h`) and the base's (`b`)."""

from __future__ import annotations

import json
import os
import re
import sqlite3
import sys
import types
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HEAD = Path.home() / "Projets" / "chantier.worktrees" / "batch-37-CR-684"
WORK = Path(__file__).resolve().parent.parent
SIDE = sys.argv[1]
SRC_ROOT = HEAD if SIDE == "h" else WORK / "scratch" / "base"
ROOT = WORK / "scratch" / SIDE
sys.path.insert(0, str(HEAD / "scenario"))
sys.path.insert(0, str(SRC_ROOT / "skills" / "chantier" / "scripts" / "cli" / "src"))

import run_scenario as rs  # noqa: E402

rs.SKILL = SRC_ROOT / "skills" / "chantier"
rs.ARGS = types.SimpleNamespace(forge="github", verbose=False, keep=False)

MARK_TEXT = "MARKSENTENCE the made-up secret sentence"
MARK_PATH = "C:/made-up/MARKPATH/place.py"
MARK_TITLE = "MARKTITLE made-up task title"
MARKS = ("MARKSENTENCE", "MARKPATH", "MARKTITLE")


def clean(text: str) -> str:
    """No home folder and no board key in what is kept."""
    text = re.sub(r"\?k=[^\s\"']+", "?k=<key>", text)
    for form in (str(ROOT), ROOT.as_posix(), str(ROOT).replace("\\", "\\\\")):
        text = text.replace(form, "<world>")
    slugged = "".join(ch if ch.isalnum() else "-" for ch in str(ROOT))
    text = text.replace(slugged, "<world-slug>")
    home = Path.home()
    for form in (str(home), home.as_posix(), str(home).replace("\\", "\\\\")):
        text = text.replace(form, "~")
    return text


def say(*parts: object) -> None:
    print(clean(" ".join(str(p) for p in parts)), flush=True)


def title(text: str) -> None:
    say(f"\n=== {text}")


def slug(folder: Path) -> str:
    return "".join(ch if ch.isalnum() else "-" for ch in str(folder.resolve()))


def call(mid: str, model: str = "claude-sonnet-5-5", out: int = 300, read: int = 20_000) -> str:
    content = [
        {"type": "text", "text": MARK_TEXT},
        {"type": "tool_use", "id": "t", "name": "Write",
         "input": {"file_path": MARK_PATH, "content": MARK_TEXT}},
    ]
    usage = {"input_tokens": 10, "output_tokens": out, "cache_read_input_tokens": read,
             "cache_creation": {"ephemeral_1h_input_tokens": 2_000}}
    return json.dumps({
        "type": "assistant",
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "message": {"id": mid, "stop_reason": "end_turn", "model": model, "content": content,
                    "usage": usage},
    }) + "\n"


def transcript(projects: Path, repo: Path, session: str, calls: list[dict], add=False) -> None:
    path = projects / slug(repo) / f"{session}.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    head = "" if add else (
        json.dumps({"type": "ai-title", "aiTitle": MARK_TITLE}) + "\n"
        + json.dumps({"type": "user", "message": {"content": f"{MARK_TEXT} {MARK_PATH}"}}) + "\n"
    )
    with path.open("a" if add else "w", encoding="utf-8") as f:
        f.write(head + "".join(call(f"{session}-{c.pop('id')}", **c) for c in calls))


def store(folder: Path, threads: list[tuple], tasks: list[tuple]) -> None:
    from chantier.costs.t3code import STORE_FILE, TASK_COLUMNS, TASKS, THREAD_COLUMNS, THREADS

    folder.mkdir(parents=True, exist_ok=True)
    path = folder / STORE_FILE
    path.unlink(missing_ok=True)
    db = sqlite3.connect(path)
    db.execute(f"CREATE TABLE {THREADS} ({', '.join(THREAD_COLUMNS)})")
    db.execute(f"CREATE TABLE {TASKS} ({', '.join(TASK_COLUMNS)})")
    for thread, provider, native in threads:
        db.execute(f"INSERT INTO {THREADS} VALUES (?, ?, ?)",
                   (thread, provider, json.dumps({"nativeThreadRef": {"nativeId": native}})))
    for agent, parent, child in tasks:
        db.execute(f"INSERT INTO {TASKS} VALUES (?, ?, ?, ?, ?, ?)",
                   (agent, parent, child, "app_owned", "2999-01-01T00:00:00Z",
                    json.dumps({"title": MARK_TITLE})))
    db.commit()
    db.close()


def driver_calls(tag: str) -> list[dict]:
    """A Driver's own calls: three small ones and one long-context one."""
    return [{"id": f"{tag}{i}"} for i in range(3)] + [{"id": f"{tag}L", "read": 180_000}]


def worker_calls(tag: str) -> list[dict]:
    return [{"id": f"{tag}{i}", "out": 500} for i in range(2)]


def subagent(projects: Path, repo: Path, session: str) -> None:
    transcript(projects, repo, f"{session}/subagents/agent-sub-{session}",
               [{"id": "s0", "model": "claude-haiku-5-5", "out": 700}])
    meta = projects / slug(repo) / session / "subagents" / f"agent-sub-{session}.meta.json"
    meta.write_text(json.dumps({"agentType": "general-purpose", "description": MARK_TEXT}),
                    encoding="utf-8")


SPY = '''"""Appends each request body a client machine sends to a log (the key is a separate
argument, never logged)."""
import json, os
log = os.environ.get("VERIFY_SPY_LOG")
if log:
    from chantier.clients import remote
    original = remote.post
    def post(url, key, op, body, t):
        with open(log, "a", encoding="utf-8") as f:
            f.write(json.dumps({"op": op, "body": body}) + "\\n")
        return original(url, key, op, body, t)
    remote.post = post
'''


def main() -> None:
    ROOT.mkdir(parents=True)
    config = ROOT / "gitconfig"
    config.write_text("[user]\n\tname = verifier\n\temail = verifier@example.com\n"
                      "[core]\n\tlongpaths = true\n", encoding="utf-8")
    os.environ["GIT_CONFIG_GLOBAL"] = str(config)
    sw = rs.SurfaceWorld(ROOT)
    sw.env["CHANTIER_HOST"] = "t3code"
    sw.env["CHANTIER_T3CODE_DATA"] = str(ROOT / "mt3")
    sw.build()
    import subprocess

    say("side", SIDE, "| CLI from", subprocess.run(
        [sys.executable, "-c", "import chantier;print(chantier.__file__)"],
        env=sw.env, capture_output=True, text=True, cwd=ROOT).stdout.strip())
    say("source head", sw.sh("git", "-C", str(SRC_ROOT), "rev-parse", "HEAD"))

    def run(who: str, result, show=None) -> tuple[int, list[str]]:
        code, out = result
        shown = out if show is None else [x for x in out if re.search(show, x)]
        say(f"  -> exit {code}")
        for line in shown:
            say("    |", line)
        if sw.last_stderr:
            say("    ! stderr:", sw.last_stderr[:700])
        return code, out

    def m(*args, show=None, quiet=False):
        result = sw.chantier(*args, expect=None, lease=False, named=False)
        if quiet:
            if result[0]:
                say(f"[main] $ chantier {' '.join(map(str, args))}")
                return run("main", result)
            return result
        say(f"[main] $ chantier {' '.join(map(str, args))}")
        return run("main", result, show)

    projects = ROOT / "claude-projects"

    def machine(name: str) -> dict:
        low = name.lower()
        clone = ROOT / low / "my-copy"
        sw.sh("git", "clone", "--quiet", str(ROOT / "origin.git"), str(clone), cwd=ROOT)
        spy = ROOT / low / "spy"
        spy.mkdir(parents=True)
        (spy / "sitecustomize.py").write_text(SPY, encoding="utf-8")
        env = {
            "CHANTIER_CONFIG_HOME": str(ROOT / low / "config"),
            "CLAUDE_CODE_SESSION_ID": f"uuid-{low}",
            "CHANTIER_T3CODE_DATA": str(ROOT / low / "t3"),
            "CHANTIER_CLAUDE_PROJECTS": str(ROOT / low / "projects"),
            "VERIFY_SPY_LOG": str(ROOT / low / "requests.jsonl"),
            "PYTHONPATH": os.pathsep.join([str(spy), sw.env["PYTHONPATH"]]),
        }
        return {"name": name, "clone": clone, "env": env, "t3": ROOT / low / "t3",
                "projects": ROOT / low / "projects"}

    def on(box: dict, *args, thread: str | None = None, show=None, quiet=False):
        env = {**box["env"], **({"T3CODE_THREAD_ID": thread} if thread else {})}
        result = rs.World.chantier(sw, *args, cwd=box["clone"], env=env, expect=None,
                                   lease=False, named=False)
        if quiet and not result[0]:
            return result
        t = f" (T3CODE_THREAD_ID={thread})" if thread else " (no T3 thread)"
        say(f"[{box['name']}]{t} $ chantier {' '.join(map(str, args))}")
        return run(box["name"], result, show)

    names = ["Held here", "On the Mac", "Moved", "Never sends", "Store gone", "Store junk",
             "Store locked", "Other provider", "Past maximum", "Queued"]
    sw.chantier("init")
    sw.sync_gates()
    items = [sw.prepare(n) for n in names]
    m("open", *items, "--mode", "parallel", "--slots", 12, "--budget", 100, *rs.FROM_AGENTS_MD,
      show=r"^batch|budget")
    crs = [c["id"] for c in sw.batch()["crs"]]
    H, M, X, N, GONE, JUNK, LOCK, CODEX, BIG, QUEUED = crs
    say("CRs:", ", ".join(f"{i}={n}" for i, n in zip(crs, names)))
    m("foreman", "set", "thread-steer", "--epoch", 1)
    m("foreman", "transcript", "thread-steer", "--epoch", 1)
    say("batch host:", sw.batch().get("host"))

    # the main machine's own store: the steering thread, and H's Driver with its two workers
    store(ROOT / "mt3",
          [("thread-steer", "claudeAgent", "uuid-steer"), ("thread-mac", "claudeAgent", "uuid-not-here"),
           ("thread-loc", "claudeAgent", "uuid-loc"),
           ("thread-locw", "claudeAgent", "uuid-locw")],
          [("task-loc", "thread-steer", "thread-loc"), ("task-locw", "thread-loc", "thread-locw"),
           ("task-mac", "thread-steer", "thread-mac")])
    transcript(projects, sw.work, "uuid-steer", [{"id": "0"}])
    transcript(projects, sw.work, "uuid-chief", [{"id": "0"}])
    transcript(projects, sw.work, "uuid-loc", driver_calls("a"))
    transcript(projects, sw.work, "uuid-locw", worker_calls("a"))
    subagent(projects, sw.work, "uuid-loc")

    board = rs.BoardProc(sw, "board", "--project", "demo", "--host", "127.0.0.1", "--port", 0,
                         "--stop-idle", cwd=sw.surface)
    link = None
    try:
        link = rs.Link(board.line())
        if not link.ok:
            say("board did not start", board.p.stderr.read())
            return
        say(f"board on 127.0.0.1:{link.port}, PID {board.p.pid} (stopped at the end)")
        private = f"http://127.0.0.1:{link.port}/?k={link.key}"
        mac, pc = machine("Mac"), machine("PC")
        for box in (mac, pc):
            code, _ = rs.World.chantier(sw, "login", private, "--environment", box["name"],
                                        "--project", "demo", cwd=box["clone"], env=box["env"],
                                        expect=None, lease=False, named=False)
            say(f"[{box['name']}] login -> exit {code}")

        def take(cr, box=None, *extra):
            args = ["take", cr, "--epoch", 1]
            if box:
                args += ["--environment", box["name"]]
            m(*args, *extra, quiet=True)
            sw.starts.pop(cr, None)

        def lease(cr):
            return ("--lease", sw.leases.get(cr, 0))

        def tree(cr, box):
            path = Path(sw.cr(cr)["places"][box["name"]]["worktree"])
            if not path.is_dir():
                sw.sh("git", "worktree", "add", "--quiet", "-b", sw.cr(cr)["branch"], str(path),
                      "origin/main", cwd=box["clone"])
            return path

        take(H)
        m("agents", "set", H, "task-loc", "--epoch", 1, quiet=True)
        for cr, agent in ((M, "task-mac"), (GONE, "task-g"), (JUNK, "task-j"), (LOCK, "task-l"),
                          (CODEX, "task-c"), (BIG, "task-b")):
            take(cr, mac)
            m("agents", "set", cr, agent, "--epoch", 1, quiet=True)
        take(X, pc)
        take(N, pc)

        def cost(*crs_, label=""):
            say(f"--- cost and status of {', '.join(crs_)} {label}")
            pick = "^(" + "|".join(crs_) + r")\b"
            m("cost", "--by", "cr", show=pick)
            m("status", "--refresh", quiet=True)
            m("status", show=pick)

        title("BEFORE any figures: CRs held on another machine")
        cost(H, M, N)

        # the Mac's store: the Driver's thread, one task worker, one Claude subagent. It holds no
        # task row for the Driver's own thread (delegated from the main machine).
        store(mac["t3"],
              [("thread-mac", "claudeAgent", "uuid-mac"), ("thread-macw", "claudeAgent", "uuid-macw")],
              [("task-macw", "thread-mac", "thread-macw")])
        transcript(mac["projects"], mac["clone"], "uuid-mac", driver_calls("a"))
        transcript(mac["projects"], mac["clone"], "uuid-macw", worker_calls("a"))
        subagent(mac["projects"], mac["clone"], "uuid-mac")
        mtree = tree(M, mac)

        title("C7 without a size: round typed on the Mac outside a T3 thread")
        on(mac, "round", M, *lease(M), show=r"round|context")
        cost(M)

        title("C1/C7: the Driver's thread sends (note, then round)")
        on(mac, "note", M, "coder started", *lease(M), thread="thread-mac", show=r"ok|context")
        on(mac, "round", M, *lease(M), thread="thread-mac", show=r"round|context")
        cost(H, M, label="(H = same calls read on the main machine)")
        m("cost", show=r".")
        m("cost", "--explain", show=r"^Driver|^CR-102|Orchestr")

        def held_figures():
            for x in sw.batch().get("driver_figures", []):
                f = json.loads(x["figures"])
                say(f"    batch.json driver_figures: machine={x['machine']} thread={x['thread']} "
                    f"cr={x['cr']} received={x['received']} agents="
                    f"{[(a['agent'], len(a['calls'])) for a in f['agents']]}")

        title("C3: the same thread sent twice counts once (gate end sends again)")
        held_figures()
        (mtree / "m.py").write_text("x = 1\n")
        sw.sh("git", "add", "--", "m.py", cwd=mtree)
        sw.sh("git", "commit", "--quiet", "-m", "feat: m", "-m", rs.TRAILER, cwd=mtree)
        on(mac, "gate", M, rs.GATE_NAME, *lease(M), thread="thread-mac", show=r"gate|pass|fail")
        held_figures()
        cost(H, M, label="(after the second send, same calls)")
        say("-- the worker does two more calls on both machines; `gate` sends the later figures")
        transcript(mac["projects"], mac["clone"], "uuid-macw",
                   [{"id": "b0", "out": 500}, {"id": "b1", "out": 500}], add=True)
        transcript(projects, sw.work, "uuid-locw",
                   [{"id": "b0", "out": 500}, {"id": "b1", "out": 500}], add=True)
        on(mac, "gate", M, rs.GATE_NAME, *lease(M), thread="thread-mac", show=r"gate|pass|fail")
        held_figures()
        cost(H, M, label="(later figures)")

        title("C4: push, ship, verdict, handback ready from the Mac; line during and after")
        files = Path(sw.cr(M)["places"]["Mac"]["files"])
        (files / "work").mkdir(parents=True, exist_ok=True)
        body = files / "work" / "pr-body.md"
        body.write_text(rs.BODY.format(title="On the Mac", cr=M))
        on(mac, "push", M, *lease(M), thread="thread-mac")
        _, printed, _ = sw.forge("pr", "create", "--base", "main", "--head", sw.cr(M)["branch"],
                                 "--title", "On the Mac", "--body-file", str(body))
        pr = printed.splitlines()[-1]
        on(mac, "ship", M, pr, *lease(M), thread="thread-mac", show=r"ship|context|PR|#")
        head = sw.sh("git", "rev-parse", "HEAD", cwd=mtree)
        (files / "work" / "verify.md").write_text(f"Head: {head}\n", newline="\n")
        on(mac, "verdict", M, "VERIFIED", *lease(M), thread="thread-mac")
        on(mac, "handback", M, "ready", pr, *lease(M), thread="thread-mac", show=r".")
        cost(H, M, label="(after the hand-back)")

        title("C2: what the Mac sent")
        reqs = [json.loads(x) for x in
                (ROOT / "mac" / "requests.jsonl").read_text("utf-8").splitlines()]
        for r in reqs:
            body_ = r["body"]
            c = body_.get("caller") or {}
            argv = body_.get("argv", [])
            say(f"    {r['op']} argv={argv[:4]} caller keys={sorted(k for k, v in c.items() if v)}"
                f"{' context=' + str(c.get('context')) if c.get('context') else ''}")
        spends = [r["body"]["caller"]["spend"] for r in reqs
                  if (r["body"].get("caller") or {}).get("spend")]
        if spends:
            last = spends[-1]
            say("    last spend keys:", sorted(last), "| thread:", last["thread"],
                "| models:", last["models"])
            say("    agent keys:", sorted({k for a in last["agents"] for k in a}))
            say("    one agent:", json.dumps(last["agents"][-1])[:600])
            strings = sorted({s for a in last["agents"] for s in
                              (a["agent"], a["parent"], a["type"], *a["unread"])})
            say("    every string in the agents:", strings)
        everything = json.dumps(reqs)
        for mark in MARKS:
            say(f"    {mark}: in {len(reqs)} request bodies sent: {mark in everything}; "
                f"in batch.json: {mark in (sw.folder() / 'batch.json').read_text('utf-8')}")
        sent_only = json.dumps([spends, [r["body"]["caller"].get("context") for r in reqs
                                         if r["body"].get("caller")]])
        figures_kept = json.dumps(sw.batch().get("driver_figures", []))
        say("    'my-copy' (clone path) in spend/context sent:", "my-copy" in sent_only,
            "| in batch.json driver_figures:", "my-copy" in figures_kept)

        title("C3: two machines on one CR after a move")
        store(pc["t3"], [("thread-pc", "claudeAgent", "uuid-pc")], [])
        transcript(pc["projects"], pc["clone"], "uuid-pc", [{"id": str(i)} for i in range(4)])
        cost(X, label="(held on PC, nothing sent)")
        on(pc, "round", X, *lease(X), thread="thread-pc", show=r"round|context")
        cost(X, label="(PC sent 4 calls)")
        m("agents", "set", X, "-", "--epoch", 1, quiet=True)
        take(X, mac, "--note", "resume: another machine")
        cost(X, label="(moved to the Mac, nothing sent from it yet)")
        store(mac["t3"], [("thread-x", "claudeAgent", "uuid-x")], [])
        transcript(mac["projects"], mac["clone"], "uuid-x", [{"id": str(i)} for i in range(2)])
        on(mac, "note", X, "resumed on the Mac", *lease(X), thread="thread-x", show=r"ok|context")
        on(mac, "round", X, *lease(X), thread="thread-x", show=r"round|context")
        cost(X, label="(both: 4 + 2 calls)")

        title("C5: a store that is missing, junk, locked; another provider")
        from chantier.costs.t3code import STORE_FILE

        def rounds(cr):
            return f"    recorded round of {cr}: {sw.cr(cr).get('round')}"

        (mac["t3"] / STORE_FILE).unlink()
        say("-- store removed")
        on(mac, "round", GONE, *lease(GONE), thread="thread-g", show=r"round|context")
        say(rounds(GONE))
        (mac["t3"] / STORE_FILE).write_bytes(b"not a database" * 100)
        say("-- store is junk")
        on(mac, "round", JUNK, *lease(JUNK), thread="thread-j", show=r"round|context")
        say(rounds(JUNK))
        store(mac["t3"], [("thread-l", "claudeAgent", "uuid-x")], [])
        held = sqlite3.connect(mac["t3"] / STORE_FILE, isolation_level=None)
        held.execute("BEGIN EXCLUSIVE")
        say("-- store locked by another connection")
        on(mac, "round", LOCK, *lease(LOCK), thread="thread-l", show=r"round|context")
        held.close()
        say(rounds(LOCK))
        store(mac["t3"], [("thread-c", "codex", "uuid-c")], [])
        say("-- the thread runs on another provider")
        on(mac, "round", CODEX, *lease(CODEX), thread="thread-c", show=r"round|context")
        say(rounds(CODEX))
        cost(GONE, JUNK, LOCK, CODEX)

        title("C7: the context past the maximum, then the budget rail")
        store(mac["t3"], [("thread-b", "claudeAgent", "uuid-b")], [])
        transcript(mac["projects"], mac["clone"], "uuid-b", [{"id": "0", "read": 450_000}])
        on(mac, "note", BIG, "started", *lease(BIG), thread="thread-b", show=r"ok|context")
        on(mac, "round", BIG, *lease(BIG), thread="thread-b", show=r"round|context")
        on(mac, "phase", BIG, "coder", "--note", "going on", *lease(BIG), thread="thread-b",
           show=r"ok|context")
        m("cost", show=r"^batch-|^Total|total")
        say("-- the Mac thread's next figures are large (20M output tokens)")
        transcript(mac["projects"], mac["clone"], "uuid-b",
                   [{"id": "huge", "out": 20_000_000, "read": 450_000}], add=True)
        on(mac, "note", BIG, "more work", *lease(BIG), thread="thread-b", show=r"ok|context")
        on(mac, "round", BIG, *lease(BIG), thread="thread-b")
        say(rounds(BIG))
        m("cost", show=r"^batch-|^Total|total|^" + BIG)
        m("take", QUEUED, "--epoch", 1)

        title("C6: close and pause pass; one CR with old figures, some with none")
        for cr, box in ((X, mac), (N, pc)):
            tree(cr, box)
            on(box, "gate", cr, rs.GATE_NAME, *lease(cr), show=r"gate|pass|fail|error")
            on(box, "handback", cr, "ready", "done", "--no-pr", *lease(cr), show=r"handback|ready")
        cost(X, N, label="(both handed back from a shell with no thread: X older figures, N none)")
        for x in sw.batch().get("driver_figures", []):
            if x["cr"] == X:
                say(f"    X figures: machine={x['machine']} received={x['received']}")
        events = (sw.state / "4-batch" / "events.jsonl").read_text("utf-8").splitlines()
        for e in map(json.loads, events):
            if e.get("cr") in (X, N) and e["kind"] == "handback":
                say("    handback event:", json.dumps(e)[:200])
        _, merged = rs.merge_pr(sw, pr)
        sw.sh("git", "fetch", "--quiet", "origin", cwd=sw.work)
        for cr in (H, M, X, N, GONE, JUNK, LOCK, CODEX, BIG):
            m("agents", "set", cr, "-", "--epoch", 1, quiet=True)
        m("order", "merged", M, "--epoch", 1, show=r".")
        for cr in (H, GONE, JUNK, LOCK, CODEX, BIG, QUEUED):
            m("order", "drop", cr, "--note", "P1", quiet=True)
        for cr in (X, N):
            m("order", "accept", cr, "--note", "keep it", show=r".")
        for cr in (H, GONE, JUNK, LOCK, CODEX, BIG):
            m("cancel", cr, "--epoch", 1, show=r"cancel|refused|error")
        for k in range(1, 16):
            done = sw.chantier("order", "done", f"O-{k}", "--epoch", 1, expect=None, lease=False,
                               named=False)
            if not done[0]:
                say(f"[main] $ chantier order done O-{k} --epoch 1 -> exit 0")
        say("batch status now:", sw.batch().get("status"),
            "| CR statuses:", sorted({c["status"] for c in sw.batch()["crs"]}))
        if sw.batch().get("status") != "paused":
            m("pause", "--epoch", 1, show=r".")
        say("batch status now:", sw.batch().get("status"))
        cost(M, X, N, label="(batch ended, before close)")
        m("close", "--yes", show=r".")
        archives = sorted((sw.state / "5-archives").rglob("batch-*.json"))
        say("batch record still in 4-batch:", (sw.folder() / "batch.json").exists() if sw.folder().exists() else False,
            "| closed records:", [a.relative_to(sw.state).as_posix() for a in archives])
        if archives:
            text = archives[0].read_text("utf-8")
            data = json.loads(text)
            receipt = json.dumps(data.get("cost_receipt"))
            say("closed record:", archives[0].name, "| closed_unpriced:",
                data.get("closed_unpriced"))
            for word in ("my-copy", str(ROOT), ROOT.as_posix(), *MARKS):
                say(f"    {clean(word)!r} in the closed record: {word in text}")
            say("    figure labels in the receipt:", sorted(set(re.findall(
                r"(?:Mac|PC), figures of \d\d:\d\d", receipt))))
            say("    unknown parts in the receipt:", sorted(set(re.findall(
                r"unknown: [^\"\\;]+", receipt))))
            say("    figures kept in the closed record:", len(data.get("driver_figures", [])),
                "| 'my-copy' in them:", "my-copy" in json.dumps(data.get("driver_figures", [])))
    finally:
        if link is not None and link.ok:
            request = urllib.request.Request(
                f"http://127.0.0.1:{link.port}/api/v1/call/board.stop", data=b"{}", method="POST",
                headers={"X-Chantier-Board-Key": link.key, "Content-Type": "application/json"})
            try:
                with urllib.request.urlopen(request, timeout=60) as reply:
                    say("\nPOST /api/v1/call/board.stop (key <key>) ->", reply.status)
            except Exception as e:  # noqa: BLE001
                say("\nboard.stop refused:", e)
            try:
                board.p.wait(timeout=60)
            except Exception as e:  # noqa: BLE001
                say("board still running, PID", board.p.pid, e)
            say("board process ended:", board.p.poll() is not None, "exit", board.p.poll())
            entry = sw.surface / ".git" / "chantier" / "board.json"
            say("board entry left in board.json:",
                entry.exists() and "board" in json.loads(entry.read_text("utf-8")))


main()
