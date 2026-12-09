"""Where a CR's wall clock goes, from its go to its PR ready to merge (CR-580). Read-only.

Run (see README.md beside this file):

    python 01-measure.py --changes <project's changes folder> --code <code checkout> \\
        --out <report folder> --data <log folder> --batches 32,33 [--earlier 24-31] \\
        [--events <events.jsonl>] [--refresh] [--note <sentence>]...

Reads: the batch records and archived CRs' STATUS.json (their `steps`) and gate logs under the
changes folder, an events.jsonl when given, and the forge through `gh` (GET calls only), cached in
the log folder. Writes `01-timeline.md` in the report folder and `measure.json` in the log folder.
It writes CR ids, PR numbers, times, step names and shas only: no id of a session, transcript or
agent, no name, no path, and no text of a note or an event.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import statistics
import subprocess
from pathlib import Path

NOW = dt.datetime.now(dt.UTC)
SHA = r"[0-9a-f]{7,40}"
# What an event may give; every other field (agent, session, transcript, note text) is dropped.
EVENT_FIELDS = ("t", "kind", "cr", "round", "result", "head", "note")


def when(text: str) -> dt.datetime:
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00"))


def minutes(a: dt.datetime, b: dt.datetime) -> float:
    return (b - a).total_seconds() / 60


def hm(t: dt.datetime | None) -> str:
    return t.strftime("%m-%d %H:%M") if t else "-"


def med(values: list[float]) -> str:
    return f"{statistics.median(values):.0f}" if values else "-"


def spread(values: list[float]) -> str:
    if not values:
        return "- | - | - | 0"
    return (
        f"{statistics.median(values):.0f} | {min(values):.0f} | {max(values):.0f} | {len(values)}"
    )


# ---------------------------------------------------------------- the record


class Step:
    """One dated record of a CR: what it says happened, and the source it comes from."""

    def __init__(self, at: dt.datetime, kind: str, source: str, n: int = 0, ok: bool = True,
                 head: str = ""):
        self.at, self.kind, self.source = at, kind, source
        self.n, self.ok, self.head = n, ok, head


def classify(name: str, verdict: str, note: str) -> tuple[str, int, bool, str] | None:
    """(kind, round, ok, head) of a STATUS step, or None when it marks no step's end."""
    head = (re.search(rf"\b({SHA})\b", note) or [None, ""])[1]
    if m := re.match(r"Round (\d+)", name):
        return "round", int(m[1]), True, ""
    if name == "Verdict":
        return "verdict", 0, verdict == "VERIFIED", head
    if name.startswith("Long gate"):
        if verdict not in ("pass", "fail"):  # waived, exempt or stopped: it ends no step
            return None
        return "longgate", 0, verdict == "pass", head
    if name in ("Shipped", "Handed back", "Blocked", "Merged"):
        kind = {"Shipped": "shipped", "Handed back": "handback", "Blocked": "blocked",
                "Merged": "merged"}[name]
        return kind, 0, True, ""
    text = note.strip()
    if re.match(r"(investigator|investigation) done", text, re.I):
        return "investigated", 0, True, ""
    if m := re.match(r"r(\d+) coder done", text, re.I):
        return "coded", int(m[1]), True, ""
    if "committed as" in text:
        return "committed", 0, True, head
    if re.search(r"inspector (approved|fix|findings|rejected)", text[:80], re.I):
        return "reviewed", 0, "approved" in text[:80], head
    if m := re.match(r"(before|after)[^:]*: just (check|eval-dry-run|mod)\b(.{0,40})", text, re.I):
        kind = {"check": "check", "eval-dry-run": "dryrun", "mod": "mod"}[m[2].lower()]
        return kind, 0, "fail" not in m[3].lower(), head
    if text.startswith("CI:"):
        return "ci", 0, True, head
    if text.startswith("closing: body posted"):
        return "body", 0, True, head
    if text.startswith("closing: PR ready"):
        return "prready", 0, True, ""
    if re.match(r"(restack|rebased)\b", text, re.I):
        return "restack", 0, True, head
    return None


def status_steps(folder: Path) -> list[Step]:
    data = json.loads((folder / "STATUS.json").read_text(encoding="utf-8"))
    found = []
    for s in data.get("steps", []):
        if not s.get("at"):
            continue
        got = classify(s.get("name", ""), s.get("verdict") or "", s.get("note") or "")
        at = when(s["at"])
        if got:
            found.append(Step(at, got[0], "STATUS", got[1], got[2], got[3]))
        else:
            found.append(Step(at, "mark", "STATUS"))
    return sorted(found, key=lambda s: s.at)


def event_steps(events: Path) -> dict[str, list[Step]]:
    """The same steps from an events.jsonl (source 1): `take` is the go."""
    out: dict[str, list[Step]] = {}
    for line in events.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        e = {k: v for k, v in json.loads(line).items() if k in EVENT_FIELDS}
        cr, kind = e.get("cr"), e.get("kind")
        if not cr or not str(cr).startswith("CR-"):
            continue
        at, note = when(e["t"]), str(e.get("note") or "")
        step = None
        if kind == "take":
            step = Step(at, "take", "events")
        elif kind == "round":
            step = Step(at, "round", "events", int(e.get("round") or 0))
        elif kind == "verdict":
            step = Step(at, "verdict", "events", ok=e.get("result") == "VERIFIED",
                        head=str(e.get("head") or ""))
        elif kind == "gate" and e.get("result") in ("pass", "fail"):
            step = Step(at, "longgate", "events", ok=e["result"] == "pass",
                        head=str(e.get("head") or ""))
        elif kind == "ship":
            step = Step(at, "shipped", "events")
        elif kind == "handback":
            step = Step(at, "handback" if e.get("result") == "ready" else "blocked", "events")
        elif kind == "note" and (got := classify("Note", "", note)):
            step = Step(at, got[0], "events", got[1], got[2], got[3])
        if step:
            out.setdefault(str(cr), []).append(step)
    return out


# ---------------------------------------------------------------- gate logs (source 3)


def born(path: Path) -> float:
    s = os.stat(path)
    return getattr(s, "st_birthtime", s.st_ctime)


def utc(stamp: float) -> dt.datetime:
    return dt.datetime.fromtimestamp(stamp, dt.UTC)


def gate_logs(folder: Path) -> list[dict]:
    """The local gate runs a CR kept: kind, start (file creation), end (last write), result, and
    `own`, the minutes the log itself states (pytest's time for `just check`, the dry run's `took`
    line, the long gate's wall time). `minutes`, from the file times, is only approximate: a file
    written again keeps its first creation time."""
    runs = []
    for log in sorted((folder / "work").rglob("*.log")):
        text = log.read_text(encoding="utf-8", errors="replace").replace("\x00", "")
        start, end = utc(born(log)), utc(log.stat().st_mtime)
        run: dict = {"start": start, "end": end, "head": "", "ok": None}
        if text.startswith("gate CR-"):
            run["kind"] = "long gate"
            if m := re.search(rf"head ({SHA})", text[:400]):
                run["head"] = m[1][:8]
            if m := re.search(r"^result: (pass|FAIL)", text, re.M):
                run["ok"] = m[1] == "pass"
            if m := re.search(r"^wall time: ([\d.]+) s", text, re.M):
                run["wall"] = run["own"] = float(m[1]) / 60
            run["units"] = {
                u[0]: {"seconds": float(u[1]), "budget": float(u[2]), "status": u[3].strip()}
                for u in re.findall(
                    r"^\| ([\w-]+) \| \w+ \| \d+/\d+ \| \d+ \| ([\d.]+) \| (\d+) \| ([^|]+)\|",
                    text, re.M)
            }
        elif log.name.startswith("ci"):
            continue
        elif re.search(r"ruff(@[\d.]+)? format --check", text[:3000]) and "pytest" in text:
            run["kind"] = "just check"
            if times := re.findall(r"(?m)^[= ]*\d+ (?:passed|failed)\b[^\n]*? in ([\d.]+)s", text):
                run["own"] = float(times[-1]) / 60
            if re.search(r"^error: recipe", text, re.M):
                run["ok"] = False
            elif re.search(r"release-notes: .* ok", text):
                run["ok"] = True
        elif m := re.search(r"dry run: (\d+) of (\d+) cases as expected", text):
            run["kind"] = "eval-dry-run"
            run["ok"] = m[1] == m[2]
            run["cases"] = int(m[2])
            if times := re.findall(r"(?m)^\(took ([\d.]+) s\)", text):
                run["own"] = float(times[-1]) / 60
        else:
            continue
        run["minutes"] = minutes(start, end)
        run["failed"] = sorted(set(re.findall(r"^FAILED [\w./-]*?(tests/[\w/]+\.py)", text, re.M)))
        runs.append(run)
    return runs


# ---------------------------------------------------------------- the forge (source 4)


def gh(code: Path, *args: str) -> str:
    done = subprocess.run(["gh", *args], cwd=code, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", check=True)
    return done.stdout


class Forge:
    """Read-only `gh` calls, cached as JSON in the log folder."""

    def __init__(self, code: Path, data: Path, refresh: bool):
        self.code, self.data, self.refresh = code, data, refresh

    def _load(self, path: Path):
        if self.refresh or not path.exists():
            return None
        return json.loads(path.read_text(encoding="utf-8"))

    def _cached(self, name: str, *args: str):
        path = self.data / name
        found = self._load(path)
        if found is None:
            found = json.loads(gh(self.code, *args))
            for row in found:  # a personal branch can carry a user name: the surface is public
                for key in ("headRefName", "headBranch"):
                    if str(row.get(key, "")).startswith("dev/"):
                        row[key] = "dev/<name>"
            path.write_text(json.dumps(found), encoding="utf-8")
        return found

    def prs(self) -> dict[int, dict]:
        fields = ("number,state,createdAt,mergedAt,headRefName,baseRefName,headRefOid,"
                  "additions,deletions,changedFiles")
        rows = self._cached("forge-prs.json", "pr", "list", "--state", "all", "--limit", "900",
                            "--json", fields)
        return {r["number"]: r for r in rows}

    def runs(self) -> list[dict]:
        fields = ("databaseId,headSha,headBranch,event,status,conclusion,createdAt,startedAt,"
                  "updatedAt,attempt,workflowName")
        rows = self._cached("forge-runs.json", "run", "list", "--limit", "2500", "--json", fields)
        return [r for r in rows if r["workflowName"].lower() in ("ci", "")] or rows


# ---------------------------------------------------------------- one CR

CATEGORY_ORDER = (
    "start, before round 1", "investigation", "coder", "coder and inspector (one record)",
    "inspector", "between rounds", "commit", "rebase or restack", "pre-push just check",
    "pre-push eval-dry-run", "pre-push just mod", "local long gate", "push and PR open",
    "CI wait", "verification", "description writing", "description pass", "hand-back",
    "after a later ship", "wait (blocked)", "CI after hand-back",
)


def intervals(steps: list[Step], go: dt.datetime, ready: dt.datetime) -> list[dict]:
    """The wall clock from go to ready cut at each record that ends a step; an interval carries
    the name of the record that ends it. After a `Blocked` record the next interval is a wait."""
    rows: list[dict] = []
    start, coded, blocked, shipped, body, rnd = go, False, False, False, False, 0
    unreviewed = False  # a round is open and no inspector record has closed it
    for s in steps:
        if s.at < go or s.at > ready or s.kind in ("mark", "take", "merged"):
            continue
        k = s.kind
        if blocked:
            label, cat = "wait (blocked)", "wait (blocked)"
            blocked = False
            rows.append({"step": label, "category": cat, "start": start, "end": s.at,
                         "source": s.source})
            start = s.at
            if k == "round":
                rnd, coded, unreviewed = s.n, False, True
            continue
        if k == "investigated":
            cat = label = "investigation"
        elif k == "round":
            cat = label = "start, before round 1" if s.n <= 1 else "between rounds"
            if s.n > 1 and unreviewed and not coded:
                cat = label = "coder and inspector (one record)"
            rnd, coded, unreviewed = s.n, False, True
        elif k == "committed" and unreviewed and not coded:
            cat = "coder and inspector (one record)"
            label, unreviewed = f"{cat} round {rnd}, committed", False
        elif k == "coded":
            cat, label = "coder", f"coder round {s.n}"
            coded = True
        elif k == "reviewed":
            cat = "inspector" if coded else "coder and inspector (one record)"
            label = f"{cat} round {rnd}" + ("" if s.ok else ": fix required")
            coded, unreviewed = True, False
        elif k == "committed":
            cat = label = "commit"
        elif k in ("check", "dryrun", "mod"):
            name = {"check": "just check", "dryrun": "eval-dry-run", "mod": "just mod"}[k]
            cat = f"pre-push just {name.removeprefix('just ')}" if name.startswith("just") \
                else f"pre-push {name}"
            label = cat + ("" if s.ok else ": red")
            if shipped:
                cat = "after a later ship"
                label = f"{name} after the first ship" + ("" if s.ok else ": red")
        elif k == "longgate":
            cat = "local long gate"
            label = cat + ("" if s.ok else ": red")
        elif k == "shipped":
            cat = "after a later ship" if shipped else "push and PR open"
            label = "ship again" if shipped else cat
            shipped = True
        elif k == "ci":
            cat = label = "CI wait"
        elif k == "verdict":
            cat = "description pass" if body else "verification"
            label = cat + ("" if s.ok else ": NOT VERIFIED")
        elif k == "body":
            cat = label = "description writing"
            body = True
        elif k in ("prready", "handback"):
            cat = label = "hand-back"
        elif k == "restack":
            cat = label = "rebase or restack"
        elif k == "blocked":
            cat, label = "between rounds", "to a blocked hand-back"
            blocked = True
        else:
            continue
        if rows and rows[-1]["step"] == label and cat in ("hand-back",):
            rows[-1]["end"] = s.at
        else:
            rows.append({"step": label, "category": cat, "start": start, "end": s.at,
                         "source": s.source})
        start = s.at
    return rows


def measure_cr(batch: int, entry: dict, changes: Path, events: dict[str, list[Step]],
               prs: dict[int, dict], runs: list[dict], opened: dt.datetime) -> dict:
    folder = changes / entry["archive"]
    steps = events.get(entry["cr"]) or status_steps(folder)
    out: dict = {"batch": batch, "cr": entry["cr"], "kind": entry.get("kind"),
                 "rounds": entry.get("rounds"), "result": entry["result"]}
    number = int(entry["pr"].rsplit("/", 1)[1]) if entry.get("pr") else None
    out["pr"] = number
    pr = prs.get(number or -1, {})
    out["lines"] = pr.get("additions", 0) + pr.get("deletions", 0)
    if not steps:
        return out
    takes = [s for s in steps if s.kind == "take"]
    go = (takes[0] if takes else steps[0]).at
    out["go"] = go
    out["go_source"] = "events: take" if takes else "STATUS: first dated step"
    out["open_to_go"] = minutes(opened, go)
    handed = [s for s in steps if s.kind == "handback" and s.at >= go]
    verdicts = [s for s in steps if s.kind == "verdict"]
    out["not_verified"] = sum(not s.ok for s in verdicts)
    body_at = next((s.at for s in steps if s.kind == "body"), None)
    out["not_verified_description"] = sum(
        not s.ok and body_at is not None and s.at > body_at for s in verdicts)
    out["red_local"] = sum(s.kind in ("check", "dryrun", "longgate") and not s.ok for s in steps)
    out["blocked"] = sum(s.kind == "blocked" for s in steps)
    out["gates"] = gate_logs(folder) if (folder / "work").is_dir() else []
    merged_at = when(pr["mergedAt"]) if pr.get("mergedAt") else None
    out["merged_at"] = merged_at
    if not handed:
        return out
    hand = handed[0].at
    head = ""
    for s in steps:
        if s.at <= hand and s.head and s.kind in ("verdict", "longgate", "check", "body", "ci"):
            head = s.head[:7]
    branch = pr.get("headRefName")
    mine = [r for r in runs if r["headBranch"] == branch and r["event"] == "pull_request"]
    green = [when(r["updatedAt"]) for r in mine
             if head and r["headSha"].startswith(head) and r["conclusion"] == "success"]
    ready = max(hand, min(green)) if green else hand
    out.update(handed=hand, ready=ready, head=head, total=minutes(go, ready),
               ci_green=min(green) if green else None)
    rows = intervals(steps, go, hand)
    if rows and rows[-1]["end"] < hand:
        rows.append({"step": "hand-back", "category": "hand-back", "start": rows[-1]["end"],
                     "end": hand, "source": "STATUS"})
    if ready > hand:
        rows.append({"step": "CI after hand-back", "category": "CI after hand-back",
                     "start": hand, "end": ready, "source": "forge"})
    out["rows"] = rows
    out["ci_runs"] = [
        {"id": r["databaseId"], "head": r["headSha"][:7], "start": when(r["startedAt"]),
         "end": when(r["updatedAt"]), "conclusion": r["conclusion"], "attempt": r["attempt"]}
        for r in sorted(mine, key=lambda r: r["startedAt"]) if when(r["startedAt"]) <= ready
    ]
    if merged_at:
        out["merge_wait"] = minutes(ready, merged_at)
    return out


# ---------------------------------------------------------------- the report


def main_runs(batch: dict, crs: list[dict], runs: list[dict]) -> dict:
    """Red CI on `main`: the push runs of main in the batch's window and the day after."""
    start, end = when(batch["opened"]), when(batch["closed"] or NOW.isoformat())
    mine = [r for r in runs if r["headBranch"] == "main" and r["event"] == "push"
            and start <= when(r["createdAt"]) <= end + dt.timedelta(days=1)]
    mine.sort(key=lambda r: r["createdAt"])
    red = [r for r in mine if r["conclusion"] == "failure" or r["attempt"] > 1]
    after: dict[str, str] = {}
    for c in crs:
        if c.get("merged_at"):
            got = next((r for r in mine if when(r["createdAt"]) >= c["merged_at"]
                        - dt.timedelta(seconds=30)), None)
            if got:
                after[c["cr"]] = got["conclusion"] or got["status"]
    return {"runs": len(mine), "failure": sum(r["conclusion"] == "failure" for r in mine),
            "rerun": sum(r["attempt"] > 1 for r in mine),
            "red": [{"head": r["headSha"][:7], "at": r["createdAt"], "conclusion": r["conclusion"],
                     "attempt": r["attempt"], "id": r["databaseId"]} for r in red],
            "crs_red_after_merge": sorted(k for k, v in after.items() if v == "failure"),
            "crs_checked": len(after)}


def counted(crs: list[dict]) -> list[dict]:
    """The CRs the medians use: a change CR with a PR and a ready hand-back."""
    return [c for c in crs if c.get("pr") and c.get("kind") != "release" and "total" in c]


def baseline_tables(batches: list[int], crs: list[dict], mains: dict[int, dict]) -> list[str]:
    groups = [(f"batch-{n}", [c for c in counted(crs) if c["batch"] == n]) for n in batches]
    if len(batches) > 1:
        groups.append((" + ".join(f"batch-{n}" for n in batches),
                       [c for c in counted(crs) if c["batch"] in batches]))
    out = ["## Go to ready, minutes", "",
           "| batches | median | min | max | CRs |", "| --- | ---: | ---: | ---: | ---: |"]
    out += [f"| {name} | {spread([c['total'] for c in g])} |" for name, g in groups]
    out += ["", "Owner's wait from ready to merge (measured, not counted above):", "",
            "| batches | median | min | max | CRs |", "| --- | ---: | ---: | ---: | ---: |"]
    out += [f"| {name} | {spread([c['merge_wait'] for c in g if 'merge_wait' in c])} |"
            for name, g in groups]
    out += ["", "Time from the batch's open to each CR's go (queueing, outside the measure):", "",
            "| batches | median | min | max | CRs |", "| --- | ---: | ---: | ---: | ---: |"]
    out += [f"| {name} | {spread([c['open_to_go'] for c in g])} |" for name, g in groups]
    out += ["", "## Share per step", "",
            "Mean minutes per CR in each step, and its share of all go-to-ready minutes; "
            "`in` is the number of CRs that hold the step, `median` its minutes in those.", ""]
    head = "| step |" + "".join(f" {n}: mean min | share | in | median |" for n, _ in groups)
    out += [head, "| --- |" + " ---: | ---: | ---: | ---: |" * len(groups)]
    for cat in CATEGORY_ORDER:
        line, seen = f"| {cat} |", False
        for _, g in groups:
            per = [sum(minutes(r["start"], r["end"]) for r in c["rows"] if r["category"] == cat)
                   for c in g]
            held = [v for c, v in zip(g, per, strict=True)
                    if any(r["category"] == cat for r in c["rows"])]
            total = sum(c["total"] for c in g) or 1
            seen = seen or bool(held)
            line += (f" {sum(per) / max(len(g), 1):.1f} | {100 * sum(per) / total:.1f} % |"
                     f" {len(held)} | {med(held)} |")
        if seen:
            out.append(line)
    out += ["", "## The three guards (D6)", "",
            "| batches | CRs with a PR | inspection rounds: total | mean | median |"
            " NOT VERIFIED verdicts: total | of them dated after the body was posted | per CR |"
            " CRs with a red run on main after their merge |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
    for name, _ in groups:
        nums = [int(x) for x in re.findall(r"batch-(\d+)", name)]
        g = [c for c in crs if c["batch"] in nums and c.get("pr") and c.get("kind") != "release"]
        rounds = [c["rounds"] for c in g if c["rounds"] is not None]
        nv = sum(c.get("not_verified", 0) for c in g)
        red = sorted({x for n in nums for x in mains[n]["crs_red_after_merge"]})
        checked = sum(mains[n]["crs_checked"] for n in nums)
        out.append(
            f"| {name} | {len(g)} | {sum(rounds)} | {statistics.mean(rounds):.2f} |"
            f" {statistics.median(rounds):.1f} | {nv} |"
            f" {sum(c.get('not_verified_description', 0) for c in g)} | {nv / len(g):.2f} |"
            f" {len(red)} of {checked}" + (f" ({', '.join(red)})" if red else "") + " |")
    out += ["", "A verdict counts as dated after the body was posted when it follows the CR's first"
            " `closing: body posted` note. That is read from the times alone, not from what the"
            " verdict refused; it is taken as a sign that the description was at issue.", "",
            "| batch | push runs of main | failed | re-run |",
            "| --- | ---: | ---: | ---: |"]
    out += [f"| batch-{n} | {mains[n]['runs']} | {mains[n]['failure']} | {mains[n]['rerun']} |"
            for n in batches]
    return out


def step_row_limits(batches: list[int], earlier: list[int], crs: list[dict]) -> list[str]:
    """What this report has no step rows for, and the CRs counted as ready without a green CI."""
    mine = [c for c in crs if c["batch"] in batches and c.get("kind") != "release"]
    bare = [c["cr"] for c in mine if "rows" not in c]
    red = [c for c in counted(mine) if not c.get("ci_green")]
    out = ["What is missing, and one exception:", "",
           "- No step rows: " + (", ".join(bare) if bare else "no CR of these batches")
           + (" (no ready hand-back, so no end to cut the steps at)." if bare else ".")]
    if earlier:
        out.append(f"- No step rows in this report for batches {earlier[0]} to {earlier[-1]}: they"
                   " are given as one line per batch (the trend table); the rows computed for their"
                   " CRs are in `measure.json` only.")
    if red:
        done = counted(mine)
        rest = [c["total"] for c in done if c.get("ci_green")]
        names = ", ".join(f"{c['cr']} ({c['total']:.0f} min, head {c['head']})" for c in red)
        out.append(
            f"- Counted as ready with no green CI run at the head handed back: {names}. Its end is"
            " the hand-back alone, which is not the specification's `ready` (the later of the"
            f" hand-back and green CI). Without it the median is {statistics.median(rest):.1f} min"
            f" over {len(rest)} CRs, against {statistics.median([c['total'] for c in done]):.1f}"
            f" over {len(done)}.")
    return [*out, ""]


def cr_table(c: dict) -> list[str]:
    title = f"### batch-{c['batch']} {c['cr']}, PR {c.get('pr') or '-'}"
    out = [title, ""]
    if "total" not in c:
        why = "no ready hand-back is recorded" if "go" in c else "no dated step is recorded"
        return [*out, f"Not counted: {why}.", ""]
    out += [f"Go {hm(c['go'])} ({c['go_source']}); ready {hm(c['ready'])} at"
            f" {c['head'] or 'unknown head'}; **{c['total']:.0f} min**; rounds {c['rounds']};"
            f" open to go {c['open_to_go']:.0f} min; merge wait"
            f" {c.get('merge_wait', float('nan')):.0f} min.", "",
            "| step | start | end | min | source |", "| --- | --- | --- | ---: | --- |"]
    for r in c["rows"]:
        out.append(f"| {r['step']} | {hm(r['start'])} | {hm(r['end'])} |"
                   f" {minutes(r['start'], r['end']):.1f} | {r['source']} |")
    for r in c["gates"]:
        if r["start"] <= c["ready"] and r["end"] >= c["go"] and r["minutes"] > 0.2:
            red = "" if r["ok"] is not False else ": red"
            if "own" in r:
                took, source = r["own"], ("gate log, its own time"
                                          + (" (pytest's)" if r["kind"] == "just check" else "")
                                          + "; start and end are file times, approximate")
            else:
                took, source = r["minutes"], "gate log, file times: approximate"
            out.append(f"| (inside the rows above) local {r['kind']}{red} | {hm(r['start'])} |"
                       f" {hm(r['end'])} | {took:.1f} | {source} |")
    for r in c["ci_runs"]:
        out.append(f"| (parallel) CI at {r['head']}: {r['conclusion']}"
                   + (f", attempt {r['attempt']}" if r["attempt"] > 1 else "")
                   + f" | {hm(r['start'])} | {hm(r['end'])} |"
                     f" {minutes(r['start'], r['end']):.1f} | forge |")
    if c.get("merged_at"):
        out.append(f"| (not counted) wait for the owner's merge | {hm(c['ready'])} |"
                   f" {hm(c['merged_at'])} | {c['merge_wait']:.1f} | forge |")
    return [*out, ""]


def spec_numbers(text: str) -> list[int]:
    out: list[int] = []
    for part in filter(None, text.split(",")):
        a, _, b = part.partition("-")
        out += range(int(a), int(b or a) + 1)
    return out


def encode(o):
    if isinstance(o, dt.datetime):
        return o.strftime("%Y-%m-%dT%H:%M:%SZ")
    if isinstance(o, Step):
        return None
    raise TypeError(type(o).__name__)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--changes", type=Path, required=True)
    p.add_argument("--code", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--batches", default="32,33")
    p.add_argument("--earlier", default="", help="earlier batches, listed apart (e.g. 24-31)")
    p.add_argument("--events", type=Path, action="append", default=[])
    p.add_argument("--refresh", action="store_true", help="read the forge again")
    p.add_argument("--note", action="append", default=[],
                   help="a sentence about this run, printed under the header")
    a = p.parse_args()
    a.data.mkdir(parents=True, exist_ok=True)
    forge = Forge(a.code, a.data, a.refresh)
    prs, runs = forge.prs(), forge.runs()
    events: dict[str, list[Step]] = {}
    for f in a.events:
        for cr, steps in event_steps(f).items():
            events.setdefault(cr, []).extend(steps)
    batches, earlier = spec_numbers(a.batches), spec_numbers(a.earlier)
    crs: list[dict] = []
    mains: dict[int, dict] = {}
    for n in [*earlier, *batches]:
        record = json.loads(
            (a.changes / f"5-archives/batches/batch-{n}.json").read_text(encoding="utf-8"))
        opened = when(record["opened"])
        mine = [
            measure_cr(n, e, a.changes, events if n in batches else {}, prs, runs, opened)
            for e in record["crs"]
            if e["result"] == "merged" and e.get("archive")
            and (a.changes / e["archive"] / "STATUS.json").exists()
        ]
        crs += sorted(mine, key=lambda c: c["cr"])
        mains[n] = main_runs(record, mine, runs)
    sources = "events (source 1)" if a.events else (
        "no events.jsonl: the archived STATUS.json steps (2), the gate logs (3), the forge (4)"
        " and file times (5)")
    out = [
        f"# 01 Timeline: batches {', '.join(map(str, batches))}", "",
        f"Written by `01-measure.py` on {NOW:%Y-%m-%d}. Times are UTC. Sources: {sources}.", "",
        *[x for n in a.note for x in (n, "")],
        "How to read it:", "",
        "- go: the CR's first `take` when events are read; else its first dated STATUS step.",
        "- ready: the later of the first `ready` hand-back and the first green CI run at the head"
        " it was handed back at. Work done after that hand-back (a take-back, a later round) is"
        " not counted.",
        "- A step row is the time between two records and carries the name of the record that ends"
        " it, so it also holds whatever else was done in between. A note that states two gates"
        " gives one row, named for the first.",
        "- Waits have a row of their own only after a blocked hand-back. The specification asks for"
        " one at every gap, and these records cannot give it: each holds one time, the end of a"
        " step, and no start, so idle time between two records is inside the later step's row. For"
        " batch-33, the idle time per CR as a whole is in 03-agents.md.",
        "- Gate log and CI rows overlap the step rows and are not added to them.",
        "- Medians count change CRs with a PR and a ready hand-back; release CRs are left out.",
        "",
    ]
    out += step_row_limits(batches, earlier, crs)
    out += baseline_tables(batches, crs, mains)
    out += ["", "## CRs not counted", ""]
    skipped = [c for c in crs if c["batch"] in batches and c not in counted(crs)]
    out += [f"- batch-{c['batch']} {c['cr']}: "
            + ("release CR" if c.get("kind") == "release" else
               "no PR in the batch record" if not c.get("pr") else "no ready hand-back recorded")
            for c in skipped] or ["- none"]
    if earlier:
        out += ["", "## Earlier batches, for the trend", "",
                "Same rules; these batches are outside the D6 baseline.", "",
                "| batch | median | min | max | CRs | median rounds | NOT VERIFIED per CR |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for n in earlier:
            g = [c for c in counted(crs) if c["batch"] == n]
            if g:
                out.append(
                    f"| batch-{n} | {spread([c['total'] for c in g])} |"
                    f" {statistics.median([c['rounds'] for c in g]):.1f} |"
                    f" {sum(c['not_verified'] for c in g) / len(g):.2f} |")
    out += ["", "## Per CR", ""]
    for c in crs:
        if c["batch"] in batches:
            out += cr_table(c)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "01-timeline.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
    (a.data / "measure.json").write_text(
        json.dumps({"batches": batches, "earlier": earlier, "crs": crs, "mains": mains},
                   default=encode, indent=1),
        encoding="utf-8", newline="\n")
    done = counted([c for c in crs if c["batch"] in batches])
    print(f"CRs measured: {len(done)}; median go to ready: {med([c['total'] for c in done])} min")


if __name__ == "__main__":
    main()
