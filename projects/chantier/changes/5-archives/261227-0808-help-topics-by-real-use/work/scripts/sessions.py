"""Stage 2: the transcripts of `extract.py` joined into sessions.

T3 Code writes a new transcript each time it resumes a thread and copies the old records in it, so
files that share a tool call, or name each other in `forkedFrom`, are one session, and a tool call
counts once. A subagent's transcript is a session of its own.
"""
import collections
import json
import os
import re

SINCE = "2026-12-04"
# Another project of the machine: its folder name in TSTUDY_PROJECTS (separated by a space).
PROJECTS = ("chantier", "markdown-okf-schema-studio", "okf-schema", *os.environ.get("TSTUDY_PROJECTS", "").split())
STEERING = ("chief-of-staff", "griller", "foreman")
SKILLS = {"chief-of-staff": "chief-of-staff", "griller": "griller", "chantier": "router",
          "status": "status", "configure": "configure"}
DRIVERS = ("cr-driver", "stack-driver", "release-driver", "study-driver", "pruning-driver", "qa-driver")


class Session:
    pass


def _find(par, x):
    while par.setdefault(x, x) != x:
        par[x] = par[par[x]]
        x = par[x]
    return x


def load(path):
    files = [json.loads(line) for line in open(path, encoding="utf-8")]
    par, owner = {}, {}
    for d in files:
        key = ("m" if d["main"] else "s") + d["own"]
        d["key"] = key
        _find(par, key)
        if d["main"]:
            for f in d["forks"]:
                par[_find(par, key)] = _find(par, "m" + f)
    for d in files:
        for e in d["events"]:
            k = (d["main"], e["id"])
            if k in owner:
                par[_find(par, owner[k])] = _find(par, d["key"])
            else:
                owner[k] = d["key"]
    groups = collections.defaultdict(list)
    for d in files:
        groups[_find(par, d["key"])].append(d)
    in_main = {i for (main, i) in owner if main}
    out = []
    for key, ds in groups.items():
        ds.sort(key=lambda d: d["first"] or "")
        s = Session()
        s.id, s.files, s.main, s.folder = key, len(ds), ds[0]["main"], ds[0]["folder"]
        seen, ev = set(), []
        for d in ds:
            for e in d["events"]:
                if e["id"] in seen or (not s.main and e["id"] in in_main):
                    continue
                seen.add(e["id"])
                ev.append(e)
        ev.sort(key=lambda e: e["t"])
        s.first = min((d["first"] for d in ds if d["first"]), default="")
        s.last = max((d["last"] for d in ds if d["last"]), default="")
        s.whole = s.first >= SINCE
        s.all = ev
        s.events = [e for e in ev if e["t"] >= SINCE]
        s.t3 = any(d["t3"] for d in ds)
        s.compactions = max(d["compactions"] for d in ds)
        roles = sorted((r["t"], r) for d in ds for r in d["roles"] if r["first"]) if any(d["roles"] for d in ds) else []
        s.skills = []
        for x in sorted((x for d in ds for x in d["skills"]), key=lambda x: x[0]):
            if x not in s.skills:
                s.skills.append(x)
        s.told = sorted({(t, tuple(n)) for d in ds for t, n in d["told"]})
        meta = next((d["meta"] for d in ds if d["meta"]), None)
        s.batch = s.what = None
        first = min((r for _, r in roles), key=lambda r: r["t"]) if roles else None
        if not s.main:
            s.role = meta[9:] if meta and meta.startswith("chantier:") else first["role"] if first else None
        elif first:
            s.role = first["role"]
        else:
            named = [SKILLS[x[1]] for x in s.skills if x[1] in SKILLS]
            strong = [n for n in named if n in STEERING]
            s.role = strong[0] if strong else named[0] if named else None
        if first:
            s.batch, s.what = first["batch"], first["what"]
        proj, batches = collections.Counter(), collections.Counter()
        for d in ds:
            proj.update(d["projects"])
            batches.update({b: n for b, n in d["batches"].items() if b != "none"})
        s.projects = proj
        s.eval = "eval-real-foreman" in s.folder
        known = [(n, p) for p, n in proj.items() if p in PROJECTS]
        s.project = "eval" if s.eval else max(known)[1] if known else None
        if s.project is None and "Temp" not in s.folder and not re.search(r"-eval(-|$)", s.folder):
            home = [p for p in ("markdown-okf-schema-studio", "okf-schema", "chantier") if p in s.folder]
            s.project = home[0] if home else None  # no command named the project: its folder does
        s.kind = "eval" if s.eval else "own" if s.project == "chantier" else "other" if s.project else "none"
        if not s.batch and batches:
            s.batch = batches.most_common(1)[0][0]
        s.batches = batches
        s.model_calls = len({(e["t"], e["m"]) for e in s.events})
        out.append(s)
    return out


def reads(s):
    """(index in the session, event, topic, bytes printed) of each topic a `help` call printed."""
    for i, e in enumerate(s.events):
        if e.get("viafile") or e.get("denied"):
            continue
        got = e.get("got", {})
        for t, b in got.items():
            yield i, e, t, b
        rest = [t for t in dict.fromkeys(e.get("asked", [])) if t not in got and t != "other"]
        if rest and not e.get("unknown") and not e.get("err") and e.get("b", 0) > 0:
            for t in rest:
                yield i, e, t, 0  # a cut output: read in part, its bytes are not known
