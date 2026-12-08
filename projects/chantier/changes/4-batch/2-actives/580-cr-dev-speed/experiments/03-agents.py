"""What each role's agents spent a CR's time on, from the host's own records (batch-33, T3 Code).

    uv run --no-sync --project <code checkout> python 03-agents.py --root <main checkout> \
        --data <log folder> --record <batch-33.json> --briefs <briefs folder of the batch>

Read-only. Reads T3 Code's store (`~/.t3/userdata/statev2.sqlite`, opened read-only) for the
batch's delegated tasks of the project at `--root`, the Claude Code transcripts of those threads
and of their subagents (`~/.claude/projects`), `measure.json` of the log folder (each CR's go and
ready) and the batch's role briefs. Needs `chantier` importable, for its price table.

Writes `agents-figures.md` and `agents.json` in the log folder: role names, CR ids, model names,
times, token counts and byte sizes only. It never writes a command, a title, a prompt, a path or
an id of a session, transcript, thread or agent.
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import re
import sqlite3
import statistics
from pathlib import Path

from chantier.costs.transcripts import usage

PRE = "orchestration_v2_projection_"
OUT: list[str] = []
DRIVERS = ("CR driver", "stack driver", "release driver")
ROLES = ("investigator", "coder", "inspector", "verifier", "description pass",
         "conflict resolver", "debugger", "CR driver", "stack driver", "release driver")
# How a title says its role, first match wins; any other title is no CR step.
TITLE_ROLES = (
    (r"spec|critic|trial|retro|fable|upload", None),
    (r"release[- ]driver", "release driver"), (r"stack.{0,8}driver", "stack driver"),
    (r"driver", "CR driver"), (r"conflict", "conflict resolver"),
    (r"description|PR bodies", "description pass"), (r"verifier", "verifier"),
    (r"inspector", "inspector"), (r"investigator", "investigator"), (r"coder", "coder"),
)
WAITS = ("waiting for a message", "waiting on a worker")
IGNORED_TOOLS = ("ToolSearch",)


def say(*lines: str) -> None:
    OUT.extend(lines)


def when(text: str) -> dt.datetime:
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def minutes(a: dt.datetime, b: dt.datetime) -> float:
    return (b - a).total_seconds() / 60


def med(values: list[float], digits: int = 0) -> str:
    return f"{statistics.median(values):.{digits}f}" if values else "-"


CI = r"\bgh (run|pr checks)\b|\bpr checks\b|\bgh pr view\b.*statusCheck"
# A loop or a sleep: the call waits for something else, whatever other command it also holds.
LOOP = (r"\buntil\s|\bfor \w+ in \$\(seq|\bsleep \d|time\.sleep\(|ping -n \d+ 127|"
        r"select\(undef|\bwhile\s.{0,200}\bdo\b|Start-Sleep|Wait-Process")
# A command left running behind the call.
DETACHED = r"[^&>]&\s*($|\n|echo)|\bnohup\b"


# A test run that names what it runs (a file, a node, `-k`), against the whole suite.
NAMED = (r"(\bpytest\b|\bjust\b[^|;&\n]*\btest\b)[^|;&\n]*"
         r"(test_\w+\.py|::|\s-k[ =])")


def tool_class(name: str, given: dict) -> str:
    if name in ("Bash", "PowerShell", "Monitor"):
        c = str(given.get("command") or "")
        if re.search(LOOP, c):
            return "CI wait" if re.search(CI, c) else "polling a wait"
        for label, pattern in (
            ("local long gate", r"run_scenario|just scenario|\bgate\s+\"?(CR-\d+|\$\w+)"),
            ("eval-dry-run", r"eval-dry-run|dry_run\.py"),
            ("just check or tests",
             r"\bjust\b(\s+(-\w|--[\w-]+)\s+\S+)*\s+(check|test|mod)\b|\bpytest\b|scripts/mod\.py"),
            ("lint", r"just lint|\bruff\b|\bmypy\b|\bbiome\b"),
            ("CI wait", CI),
            ("chantier command", r"chantier\.py|\bchantier\s+(--|[a-z]+\b)|\$\{?CHANTIER|"
             r"\b(take|round|ship|verdict|handback|handoff|brief|lease|push|note)\s+\"?CR-\d"),
            ("git and forge", r"\bgit\s|\bgh\s"),
        ):
            if re.search(pattern, c):
                if label == "just check or tests" and re.search(NAMED, c):
                    return "named tests"
                return label
        return "other shell"
    if name in ("Read", "Grep", "Glob", "Edit", "Write", "NotebookEdit"):
        return "file reads and writes"
    if name in ("Task", "Agent") or re.search(r"delegate_task|thread_wait|task_status", name):
        return "waiting on a worker"
    return "other tool"


def read_agent(path: Path) -> dict | None:
    """The segments of one transcript: (start, end, class), and what its start cost."""
    segments: list[tuple[dt.datetime, dt.datetime, str]] = []
    calls: dict[str, tuple[str, str]] = {}  # tool_use id -> (class, brief or card read?)
    models: collections.Counter = collections.Counter()
    last: dt.datetime | None = None
    first: dt.datetime | None = None
    ended_turn = False
    background = ""
    first_call = first_work = None
    start_bytes = 0
    for line in path.read_text(encoding="utf-8", errors="replace").split("\n"):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        kind = r.get("type")
        if kind not in ("user", "assistant") or not r.get("timestamp"):
            continue
        at = when(r["timestamp"])
        msg = r.get("message") or {}
        content = msg.get("content")
        blocks = content if isinstance(content, list) else []
        first = first or at
        label = None
        results = [b for b in blocks if b.get("type") == "tool_result"]
        if kind == "assistant":
            label = "model"
            if msg.get("model") and not str(msg["model"]).startswith("<"):
                models[msg["model"]] += 1
            for b in blocks:
                if b.get("type") != "tool_use":
                    continue
                given = b.get("input") or {}
                cls = tool_class(b.get("name", ""), given)
                target = str(given.get("file_path") or "").replace(chr(92), "/")
                orientation = b.get("name") == "Read" and bool(
                    re.search(r"chantier/briefs/|skills/[\w-]+/(references|SKILL)", target))
                calls[b.get("id", "")] = (cls, "start" if orientation else "")
                first_call = first_call or at
                if not orientation and b.get("name") not in IGNORED_TOOLS:
                    first_work = first_work or at
                if cls == "polling a wait" or b.get("name") == "TaskOutput":
                    calls[b.get("id", "")] = (background or "polling, run not told", "")
                elif (given.get("run_in_background") or b.get("name") == "Monitor"
                      or re.search(DETACHED, str(given.get("command") or ""))):
                    background = cls
        elif results:
            got = [calls.get(b.get("tool_use_id", ""), ("other tool", "")) for b in results]
            label = got[-1][0]
            for b, (_, mark) in zip(results, got, strict=True):
                if mark == "start" and first_work is None:
                    start_bytes += len(json.dumps(b.get("content"), ensure_ascii=False)
                                       .encode("utf-8"))
        else:
            label = (background or "waiting for a message") if ended_turn else "other"
        if last is not None and at > last:
            if ended_turn and kind == "user":
                label = background or "waiting for a message"
            segments.append((last, at, label))
        ended_turn = kind == "assistant" and msg.get("stop_reason") in ("end_turn", "stop_sequence")
        last = at
    if not first or not last:
        return None
    return {
        "start": first, "end": last, "segments": segments,
        "model": models.most_common(1)[0][0] if models else "?",
        "first_call_s": (first_call - first).total_seconds() if first_call else None,
        "first_work_s": (first_work - first).total_seconds() if first_work else None,
        "start_bytes": start_bytes,
    }


def title_role(title: str) -> str | None:
    for pattern, role in TITLE_ROLES:
        if re.search(pattern, title, re.I):
            return role
    return None


def find_agents(root: str, since: str, until: str) -> list[dict]:
    home = Path.home()
    db = sqlite3.connect(f"{(home / '.t3/userdata/statev2.sqlite').as_uri()}?mode=ro", uri=True)
    projects = {p: str(r).replace(chr(92), "/").lower().rstrip("/") for p, r in
                db.execute("SELECT project_id, workspace_root FROM projection_projects")}
    threads = dict(db.execute(f"SELECT thread_id, project_id FROM {PRE}threads"))
    native = {}
    for thread, payload in db.execute(
            f"SELECT thread_id, payload_json FROM {PRE}provider_threads"):
        ref = json.loads(payload).get("nativeThreadRef") or {}
        if ref.get("nativeId"):
            native[thread] = ref["nativeId"]
    files = {f.stem: f for f in (home / ".claude/projects").glob("*/*.jsonl")}
    wanted = root.replace(chr(92), "/").lower().rstrip("/")
    found, seen = [], set()
    for thread, child, payload in db.execute(
            f"SELECT thread_id, child_thread_id, payload_json FROM {PRE}subagents"
            " WHERE origin = 'app_owned' AND started_at >= ? AND started_at < ?"
            " ORDER BY started_at", (since, until)):
        if projects.get(threads.get(thread), "") != wanted:
            continue
        title = str(json.loads(payload).get("title") or "")
        role = title_role(title)
        path = files.get(native.get(child, ""))
        if not role or not path or path in seen:
            continue
        seen.add(path)
        cr = re.search(r"CR-(\d+)", title)
        got = read_agent(path)
        if got:
            found.append({**got, "role": role, "cr": f"CR-{cr[1]}" if cr else "",
                          "kind": "delegated thread", "path": path})
        for meta in sorted(path.with_suffix("").glob("subagents/agent-*.meta.json")):
            about = json.loads(meta.read_text(encoding="utf-8"))
            sub = meta.with_name(meta.name.replace(".meta.json", ".jsonl"))
            kind = str(about.get("agentType") or "").removeprefix("chantier:")
            name = {"cr-driver": "CR driver", "conflict-resolver": "conflict resolver"}.get(
                kind, kind)
            desc = str(about.get("description") or "")
            if name == "verifier" and re.search(r"description|body", desc, re.I):
                name = "description pass"
            mine = re.search(r"CR-(\d+)", desc)
            if name not in ROLES or not sub.exists() or not (got := read_agent(sub)):
                continue
            found.append({**got, "role": name, "kind": "subagent", "path": sub,
                          "cr": f"CR-{mine[1]}" if mine else (f"CR-{cr[1]}" if cr else "")})
    return found


def cost_of(agent: dict) -> None:
    try:
        row = usage(agent["path"])
        agent.update(usd=row.get("usd") or 0.0, out=row.get("out") or 0,
                     read=row.get("read") or 0, calls=row.get("calls") or 0)
    except Exception as e:  # the price code refuses a transcript it cannot read: say so
        agent.update(usd=None, out=None, read=None, calls=None, refused=type(e).__name__)


def busy(agent: dict) -> float:
    """The agent's minutes, its waits for a message left out."""
    return sum(minutes(a, b) for a, b, k in agent["segments"] if k != "waiting for a message")


def role_tables(agents: list[dict], crs: dict[str, dict]) -> None:
    say("## Agents per role (batch-33 CRs counted in the baseline)", "",
        "`min per agent` leaves out the time an agent sat waiting for a message. `per CR` sums"
        " a CR's agents of the role, median over the CRs that had one.", "",
        "| role | agents | CRs | min per agent (median) | min per CR (median) | USD per CR"
        " (median) | USD total | output tokens per agent (median) | model time | tool time | models"
        " |", "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |")
    for role in ROLES:
        mine = [a for a in agents if a["role"] == role and (a["cr"] in crs or role in DRIVERS)]
        if not mine:
            continue
        per_min: dict[str, float] = collections.defaultdict(float)
        per_usd: dict[str, float] = collections.defaultdict(float)
        for a in mine:
            if a["cr"]:
                per_min[a["cr"]] += busy(a)
                per_usd[a["cr"]] += a["usd"] or 0
        total = sum(busy(a) for a in mine) or 1
        model = sum(minutes(x, y) for a in mine for x, y, k in a["segments"] if k == "model")
        models = collections.Counter(a["model"].removeprefix("claude-") for a in mine)
        say(f"| {role} | {len(mine)} | {len(per_min)} | {med([busy(a) for a in mine], 1)} |"
            f" {med(list(per_min.values()), 1)} | {med(list(per_usd.values()), 2)} |"
            f" {sum(a['usd'] or 0 for a in mine):.0f} |"
            f" {med([a['out'] for a in mine if a['out'] is not None])} |"
            f" {100 * model / total:.0f} % | {100 * sum(minutes(x, y) for a in mine for x, y, k in a["segments"]
                          if k not in ("model", "other", *WAITS)) / total:.0f} % |"
            f" {', '.join(f'{m} {n}' for m, n in models.most_common())} |")
    refused = sum(1 for a in agents if a.get("refused"))
    say("", f"Transcripts the price code refused: {refused}.", "",
        "## Where each role's own time goes (share of its minutes)", "")
    classes = ["model", "just check or tests", "eval-dry-run", "local long gate", "lint",
               "CI wait", "waiting on a worker", "file reads and writes", "chantier command",
               "git and forge", "polling, run not told", "other shell", "other tool", "other"]
    roles = [r for r in ROLES if any(a["role"] == r for a in agents)]
    say("| class | " + " | ".join(roles) + " |", "| --- |" + " ---: |" * len(roles))
    sums = {}
    for role in roles:
        c: dict[str, float] = collections.defaultdict(float)
        for a in agents:
            if a["role"] == role and (a["cr"] in crs or role in DRIVERS):
                for x, y, k in a["segments"]:
                    if k != "waiting for a message":
                        c[k] += minutes(x, y)
        sums[role] = c
    for k in classes:
        say(f"| {k} | " + " | ".join(
            f"{100 * sums[r].get(k, 0) / (sum(sums[r].values()) or 1):.0f} %" for r in roles) + " |")
    say("")


def partition(agents: list[dict], cr: dict) -> dict[str, float]:
    """Each minute from go to ready given to one thing: a working worker first, else what the
    Driver is doing, else an open Driver that does nothing, else no agent at all."""
    go, ready = cr["go"], cr["ready"]
    mine = [a for a in agents if a["cr"] == cr["cr"]]
    spans: list[tuple[dt.datetime, dt.datetime, int, str]] = []
    for a in mine:
        driver = a["role"] in DRIVERS
        if driver:
            spans.append((a["start"], a["end"], 5, "Driver open, doing nothing|idle"))
        for x, y, k in a["segments"]:
            if k == "waiting for a message":
                continue
            if not driver:
                spans.append((x, y, 1, f"worker: {a['role']}|{k}"))
            elif k == "waiting on a worker":
                spans.append((x, y, 4, "Driver waiting on a worker that is not working|idle"))
            elif k == "model":
                spans.append((x, y, 3, "Driver: model|model"))
            else:
                spans.append((x, y, 2, f"Driver: {k}|{k}"))
    cuts = sorted({go, ready, *(t for s in spans for t in s[:2] if go < t < ready)})
    got: dict[str, float] = collections.defaultdict(float)
    for a, b in zip(cuts, cuts[1:], strict=False):
        live = [s for s in spans if s[0] <= a and s[1] >= b]
        label = min(live, key=lambda s: s[2])[3] if live else "no agent of the CR|idle"
        got[label] += minutes(a, b)
    return got


GATES = ("just check or tests", "named tests", "eval-dry-run", "local long gate")


def by_who(part: dict[str, float]) -> dict[str, float]:
    got: dict[str, float] = collections.defaultdict(float)
    for key, v in part.items():
        got[key.split("|")[0]] += v
    return got


def activity_tables(raw: dict[str, dict], crs: dict[str, dict]) -> None:
    """The same minutes by what was running, and the gates by who ran them."""
    total = sum(crs[cr]["total"] for cr in raw)
    what: collections.Counter = collections.Counter()
    cell: collections.Counter = collections.Counter()
    for part in raw.values():
        for key, v in part.items():
            who, k = key.split("|")
            who = "CR driver" if who.startswith("Driver") else who.removeprefix("worker: ")
            what[k] += v
            cell[(who, k)] += v
    say("## The same minutes by what was running", "",
        "| what | mean min per CR | share |", "| --- | ---: | ---: |")
    for k, v in what.most_common():
        say(f"| {k} | {v / len(raw):.1f} | {100 * v / total:.1f} % |")
    say("", "## Local gates on a CR's path, mean minutes per CR by who ran them", "",
        "| who | " + " | ".join(GATES) + " | together |", "| --- |" + " ---: |" * (len(GATES) + 1))
    people = ["coder", "inspector", "verifier", "conflict resolver", "CR driver"]
    for who in people:
        got = [cell[(who, g)] / len(raw) for g in GATES]
        say(f"| {who} | " + " | ".join(f"{v:.1f}" for v in got) + f" | {sum(got):.1f} |")
    every = [what[g] / len(raw) for g in GATES]
    say("| everyone | " + " | ".join(f"{v:.1f}" for v in every) + f" | {sum(every):.1f} |", "")


def partition_tables(agents: list[dict], crs: dict[str, dict], data: Path) -> None:
    parts = {cr: partition(agents, c) for cr, c in crs.items()
             if any(a["cr"] == cr and a["role"] == "CR driver" for a in agents)}
    raw = parts
    parts = {cr: by_who(p) for cr, p in raw.items()}
    total = sum(crs[cr]["total"] for cr in parts)
    say("## Go to ready, cut by who was working", "",
        f"{len(parts)} of the {len(crs)} batch-33 CRs have a Driver in the host's records. Each"
        " minute is counted once: a working worker first, else what the Driver did.", "",
        "| what | mean min per CR | share | CRs | median min in those |",
        "| --- | ---: | ---: | ---: | ---: |")
    labels = collections.Counter()
    for p in parts.values():
        for k, v in p.items():
            labels[k] += v
    for k, v in labels.most_common():
        held = [p[k] for p in parts.values() if p.get(k, 0) > 0.05]
        say(f"| {k} | {v / len(parts):.1f} | {100 * v / total:.1f} % | {len(held)} |"
            f" {med(held, 1)} |")
    say("")
    activity_tables(raw, crs)
    (data / "partition.json").write_text(
        json.dumps({k: {x: round(y, 2) for x, y in v.items()} for k, v in sorted(raw.items())},
                   indent=1), encoding="utf-8", newline="\n")
    lags = []
    for cr, c in crs.items():
        drivers = [a["start"] for a in agents if a["cr"] == cr and a["role"] == "CR driver"]
        if drivers:
            lags.append(minutes(min(drivers), c["go"]))
    say("## The go rule against the host's records", "",
        f"First dated STATUS step minus the start of the CR's first Driver, {len(lags)} CRs:"
        f" median {med(lags, 1)} min, min {min(lags):.1f}, max {max(lags):.1f}.", "")


def start_tables(agents: list[dict], crs: dict[str, dict], briefs: Path) -> None:
    sizes: dict[str, list[int]] = collections.defaultdict(list)
    for f in briefs.glob("*.md"):
        m = re.match(r"(?:CR-\d+|stack|[\w-]+?)-"
                     r"(cr-driver|stack-driver|release-driver|coder|investigator|inspector|"
                     r"verifier|conflict-resolver|debugger)\.md$", f.name)
        if m:
            sizes[m[1]].append(f.stat().st_size)
    say("## Start: brief size and time to the first action", "",
        "`first call` is the first tool call; `first own action` the first one that is not a"
        " reading of the brief, a card or the skill. `read at start` is what those readings"
        " returned. The brief sizes are the files as last written for the batch.", "",
        "| role | brief bytes (median) | briefs | read at start, bytes (median) | first call, s"
        " (median) | first own action, s (median) | agents |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    keys = {"CR driver": "cr-driver", "stack driver": "stack-driver",
            "release driver": "release-driver", "conflict resolver": "conflict-resolver",
            "description pass": "verifier"}
    for role in ROLES:
        mine = [a for a in agents if a["role"] == role and (a["cr"] in crs or role in DRIVERS)]
        if not mine:
            continue
        key = keys.get(role, role)
        say(f"| {role} | {med(sizes.get(key, []))} | {len(sizes.get(key, []))} |"
            f" {med([a['start_bytes'] for a in mine])} |"
            f" {med([a['first_call_s'] for a in mine if a['first_call_s'] is not None])} |"
            f" {med([a['first_work_s'] for a in mine if a['first_work_s'] is not None])} |"
            f" {len(mine)} |")
    say("")


def run_tables(agents: list[dict], crs: dict[str, dict]) -> None:
    say("## Gate runs of a minute or more, per CR", "",
        "Counted from the shell calls and the polls that wait on them, one run per stretch of one"
        " class.", "",
        "| who | " + " | ".join(f"{g}: runs per CR | min per run (median)" for g in GATES) + " |",
        "| --- |" + " ---: |" * (2 * len(GATES)))
    for who in ("coder", "inspector", "verifier", "conflict resolver", "CR driver"):
        line = f"| {who} |"
        for g in GATES:
            runs = []
            for a in agents:
                if a["role"] != who or a["cr"] not in crs:
                    continue
                total, previous = 0.0, ""
                for x, y, k in [*a["segments"], (None, None, "end")]:
                    if k == "model" and previous == g:
                        continue  # a look between two polls of the same run
                    if k == g:
                        total += minutes(x, y)
                    elif total:
                        runs.append(total)
                        total = 0.0
                    previous = k
            long = [r for r in runs if r >= 1]
            line += f" {len(long) / len(crs):.1f} | {med(long, 1)} |"
        say(line)
    say("")


def speed_tables(agents: list[dict], crs: dict[str, dict]) -> None:
    say("## Model speed and the two models, by role", "",
        "| role | model | agents | min per agent (median) | model min (median) | output tokens per"
        " second of model time | USD per agent (median) |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: |")
    for role in ROLES:
        mine = [a for a in agents if a["role"] == role and (a["cr"] in crs or role in DRIVERS)]
        for model in sorted({a["model"] for a in mine}):
            g = [a for a in mine if a["model"] == model and a["out"] is not None]
            if not g:
                continue
            model_min = [sum(minutes(x, y) for x, y, k in a["segments"] if k == "model")
                         for a in g]
            rate = sum(a["out"] for a in g) / (60 * sum(model_min) or 1)
            say(f"| {role} | {model.removeprefix('claude-')} | {len(g)} |"
                f" {med([busy(a) for a in g], 1)} | {med(model_min, 1)} | {rate:.0f} |"
                f" {med([a['usd'] for a in g], 2)} |")
    say("")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--root", required=True, help="the project's main checkout")
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--record", type=Path, required=True, help="the batch's record, batch-N.json")
    p.add_argument("--briefs", type=Path, required=True)
    a = p.parse_args()
    record = json.loads(a.record.read_text(encoding="utf-8"))
    number = int(re.search(r"batch-(\d+)", a.record.name)[1])
    measure = json.loads((a.data / "measure.json").read_text(encoding="utf-8"))
    crs = {c["cr"]: {**c, "go": when(c["go"]), "ready": when(c["ready"])}
           for c in measure["crs"]
           if c["batch"] == number and c.get("pr") and c.get("kind") != "release" and "total" in c}
    agents = find_agents(a.root, record["opened"][:19], record["closed"][:19])
    for agent in agents:
        cost_of(agent)
    say(f"batch-{number}: {len(agents)} agents of CR work found in the host's records.", "")
    role_tables(agents, crs)
    partition_tables(agents, crs, a.data)
    start_tables(agents, crs, a.briefs)
    run_tables(agents, crs)
    speed_tables(agents, crs)
    rows = [{"role": x["role"], "cr": x["cr"], "kind": x["kind"], "model": x["model"],
             "start": x["start"].strftime("%Y-%m-%dT%H:%M:%SZ"),
             "end": x["end"].strftime("%Y-%m-%dT%H:%M:%SZ"), "busy_min": round(busy(x), 2),
             "usd": None if x["usd"] is None else round(x["usd"], 3), "out": x["out"]}
            for x in agents]
    (a.data / "agents.json").write_text(json.dumps(rows, indent=1), encoding="utf-8",
                                        newline="\n")
    text = "\n".join(OUT) + "\n"
    (a.data / "agents-figures.md").write_text(text, encoding="utf-8", newline="\n")
    print(text)


if __name__ == "__main__":
    main()
