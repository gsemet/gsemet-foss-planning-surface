"""Stage 3: the study's tables, from `extract.py`, `topic_history.py` and `pointers.py`.

    python analyse.py <chantier worktree> <all.jsonl> <hist.json> <pointers.json> <planning projects folder> <topics-table.md>

Prints the figures of the report; writes the per-topic table. Counts, topic and role names only.
"""
import collections
import glob
import json
import re
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sessions as ses  # noqa: E402

ROOT, ALL, HIST, PTR, PLAN, TABLE = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4], Path(sys.argv[5]), sys.argv[6]
R = ROOT / "skills" / "chantier" / "references"
T = json.loads((R / "topics.json").read_text(encoding="utf-8"))["topics"]
P = json.load(open(PTR, encoding="utf-8"))
H = json.load(open(HIST, encoding="utf-8"))
TOK = 0.37  # tokens a byte, measured on 640 calls whose only result was a help page
NOW = "2026-12-10T22:00"  # UTC: `cr-path` merged (CR-616); the topics' list changed little since


def lf(path):
    return len(path.read_bytes().replace(b"\r\n", b"\n"))


def size(t, host="t3code"):
    return sum(lf(R / (r[host] if isinstance(r, dict) else r).split("#")[0]) for r in T[t]["readings"])


KNOWN = set(T) | set(H["born"])
windows = collections.defaultdict(list)
for f in glob.glob(str(PLAN / "*" / "changes" / "5-archives" / "batches" / "batch-*.json")):
    d = json.load(open(f, encoding="utf-8"))
    project = Path(f).parts[-5]
    if not d.get("opened") or not d.get("closed") and d["opened"] < "2026-12-04":
        continue
    windows[project].append((d.get("opened") or "", d.get("closed") or "9", d.get("batch")))


def batch_of(s, when):
    if s.eval:
        return (s.folder[-14:], "batch-01")
    if s.role in ("chief-of-staff", "griller", "spec-writer", "spec-critic", None):
        for a, b, n in windows.get(s.project, []):
            if a[:19] <= when <= b[:19]:
                return (s.project, n)
        return (s.project, "none open")
    return (s.project, s.batch)


rules = collections.defaultdict(set)
for line in (ROOT / "docs" / "protective-rules.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"\| ([^|]+) \|", line)
    if m:
        for n in re.findall(r"topics/([a-z0-9-]+)\.md", line):
            rules[n].add(m[1].strip())
homes = (ROOT / "skills/chantier/scripts/cli/tests/test_card_homes.py").read_text(encoding="utf-8")
homed = {t for t in T if re.search(rf"[\s\"]{re.escape(t)}[\s\"]", homes.split("def _file_gone")[0])}

S = [s for s in ses.load(ALL) if s.events and s.kind != "none" and (s.role or any(True for _ in ses.reads(s)))]
CODE = {"coder", "inspector", "verifier", "investigator", "conflict-resolver", "debugger", "spec-writer", "spec-critic",
        "retro-critic", "study-reviewer", None}


def is_use(s, t):
    """A read for the session's own work; a worker on chantier's code that prints a page of another
    role is testing or studying it."""
    return s.role in T[t]["roles"] or s.role not in CODE


use, test = collections.defaultdict(list), collections.defaultdict(list)
for s in S:
    for i, e, t, b in ses.reads(s):
        if t in T:
            (use if is_use(s, t) else test)[t].append((s, i, e, b))


def md(rows, head):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    return "\n".join(out + ["| " + " | ".join(str(x) for x in r) + " |" for r in rows])


def section(name):
    print(f"\n######## {name}")


# ---- sessions ------------------------------------------------------------------------------------
section("sessions per role")
rows = []
order = collections.Counter(s.role for s in S)
for role, n in order.most_common():
    ss = [s for s in S if s.role == role]
    k = collections.Counter(s.kind for s in ss)
    now = [s for s in ss if s.first >= NOW]
    b = {k0: len({batch_of(s, s.first[:19]) for s in ss if s.kind == k0}) for k0 in ("own", "other", "eval")}
    rows.append([role or "no chantier role", n, f"{k['own']} ({b['own']})", f"{k['other']} ({b['other']})", f"{k['eval']} ({b['eval']})",
                 len(now), sum(any(True for _ in ses.reads(s)) for s in ss)])
print(md(rows, ["role", "sessions", "own (batches)", "other projects (batches)", "eval runs (batches)", "of them since NOW", "with a help read"]))
print("other projects:", collections.Counter(s.project for s in S if s.kind == "other"))
print("t3", sum(s.t3 for s in S if s.main), "of main", sum(s.main for s in S))

# ---- per topic -----------------------------------------------------------------------------------
section("topics")
rows = []
for t in sorted(T, key=lambda t: (-len(use[t]), -size(t))):
    u = use[t]
    cell = []
    for k in ("own", "other", "eval"):
        l = [x for x in u if x[0].kind == k]
        cell.append(f"{len(l)} / {len({x[0].id for x in l})} / {len({batch_of(x[0], x[2]['t']) for x in l})}" if l else "0")
    byrole = collections.Counter(x[0].role for x in u)
    named = [n for n, k in (("CLI", "cli"), ("card", "cards"), ("host row", "hosts"), ("skill", "skills"), ("page", "topics")) if P[t][k]]
    files = [Path(r).stem if isinstance(r, str) else Path(r["t3code"]).stem for r in T[t]["readings"]]
    pr = sorted({x for f in files for x in rules.get(f, ())})
    born = H["born"].get(t, "")[:10]
    roles = T[t]["roles"]
    rows.append([f"`{t}`", size(t), size(t, "claude") if size(t, "claude") != size(t) else "", ", ".join(roles) if len(roles) < 4 else f"{len(roles)} roles: " + ", ".join(roles),
                 *cell, ", ".join(f"{r} {n}" for r, n in byrole.most_common()) or "-", len(test[t]) or "", ", ".join(named) or "nothing",
                 " ".join(pr) + (" (test_card_homes)" if t in homed else "") or "", born if born >= "2026-12-04" else ""])
Path(TABLE).write_text("""# Per-topic reads, 2026-12-04 to 2026-12-24

One row per topic of `topics.json` at the head studied (196). Bytes are LF, as `help` prints them on T3 Code (the second
figure: on Claude Code when it differs). A read is a `help` call that printed the page, whole or cut by the caller. The
three cells read `reads / sessions / batches`. "Test reads" are pages printed by a worker or a critic that the topic is not
listed for (nearly all on chantier's own CRs, checking a page they change): not counted in the cells. "Named by" says
which shipped text names the topic: a line of the CLI's source, a role's card, a host row, a skill, another help page. "Rules":
ids of `docs/protective-rules.md` whose home is one of the pages printed; `(test_card_homes)`: also pinned there.

""" + md(rows, ["topic", "bytes", "on Claude Code", "listed for", "own batches", "other projects", "eval runs", "reads by role", "test reads", "named by", "rules", "since"]) + "\n",
                       encoding="utf-8")
def files_of(t):
    return {json.dumps(r, sort_keys=True) for r in T[t]["readings"]}


def also(t):
    """The other topics that print one of this topic's files, with their reads."""
    return ", ".join(f"{o} {len(use[o])}" for o in T if o != t and use[o] and files_of(o) & files_of(t))


alltext = {f for t in T if use[t] for f in files_of(t)}
print("files whose text no read printed:", sum(1 for t in T for f in files_of(t) if f not in alltext and not use[t]), sorted({t for t in T if not use[t] and not files_of(t) & alltext}))
zero = [t for t in T if not use[t]]
one = [t for t in T if len({x[0].id for x in use[t]}) == 1]
print("topics", len(T), "bytes", sum(size(t) for t in T), "files LF", sum(lf(f) for f in (R / "topics").glob("*.md")), "cards LF", sum(lf(f) for f in R.glob("*.md")))
print("read:", len(T) - len(zero), "never:", len(zero), "bytes", sum(size(t) for t in zero), "one session:", len(one), "bytes", sum(size(t) for t in one))
realzero = [t for t in T if not [x for x in use[t] if x[0].kind != "eval"]]
print("never outside evals:", len(realzero), sum(size(t) for t in realzero))
tot = sum(len(v) for v in use.values())
top = sorted(T, key=lambda t: -len(use[t]))
print("reads", tot, "top 10 share", round(sum(len(use[t]) for t in top[:10]) / tot, 2), "top 20", round(sum(len(use[t]) for t in top[:20]) / tot, 2), "distinct sessions<=3:", sum(1 for t in T if len({x[0].id for x in use[t]}) <= 3))
for role in ("chief-of-staff", "foreman", "griller", "cr-driver", "stack-driver", "release-driver", "verifier"):
    mine = [t for t in T if role in T[t]["roles"]]
    r = [t for t in mine if any(x[0].role == role for x in use[t])]
    print(role, "listed", len(mine), sum(size(t) for t in mine), "bytes; read by the role", len(r), sum(size(t) for t in r), "bytes; unread", len(mine) - len(r))
section("never read")
print(md([[f"`{t}`", size(t), ", ".join(T[t]["roles"][:3]), ", ".join(P[t]["cli"][:2]), ", ".join(P[t]["cards"] + P[t]["hosts"]), ", ".join(x[7:-3] for x in P[t]["topics"]), " ".join(sorted({x for r in T[t]["readings"] for x in rules.get(Path(r if isinstance(r, str) else r["t3code"]).stem, ())})), t in homed, len(test[t]), also(t), T[t]["trigger"][:90]] for t in zero],
         ["topic", "bytes", "roles", "cli", "cards", "pages", "rules", "pinned", "test reads", "text also printed by", "trigger"]))
section("one session")
print(md([[f"`{t}`", size(t), use[t][0][0].role, use[t][0][0].kind, ", ".join(P[t]["cli"][:2]), ", ".join(P[t]["cards"] + P[t]["hosts"]), ", ".join(x[7:-3] for x in P[t]["topics"]), " ".join(sorted({x for r in T[t]["readings"] for x in rules.get(Path(r if isinstance(r, str) else r["t3code"]).stem, ())})), T[t]["trigger"][:80]] for t in one],
         ["topic", "bytes", "role", "kind", "cli", "cards", "pages", "rules", "trigger"]))

# ---- per role ------------------------------------------------------------------------------------
section("bytes per session, sessions started since NOW")
STEP = {"round", "phase", "gate", "push", "ship", "stack", "forge-stack", "order", "open", "take", "handback", "verdict"}


def first_step(s):
    for i, e in enumerate(s.events):
        if {c.split(" ")[0] for c in e.get("c", []) if not e.get("dash")} & STEP or set(e.get("git", [])) & {"worktree", "rebase", "commit", "push"} or e["k"] in ("Agent", "Task"):
            return i
    return len(s.events)


def words(s):
    return {c.split(" ")[0] for e in s.events for c in e.get("c", [])}


def chantier_bytes(s):
    help_, refused, brief, dash = 0, 0, 0, 0
    for e in s.events:
        b = e.get("b", 0)
        if e.get("unknown") and not e.get("got"):
            refused += b
        elif e.get("got") and not e.get("viafile"):
            help_ += sum(e["got"].values())
        elif "for" in e or ("help" in e.get("c", []) and "asked" not in e):
            help_ += b
        if e.get("dash") and not e.get("got"):
            dash += b
        if (e.get("cards") or [""])[0] == "brief" and not e.get("err"):
            brief += b
    skill = sum(x[3] for x in s.skills if len(x) > 3 and x[0] >= ses.SINCE)
    return help_, brief, dash, skill


def med(l):
    return int(st.median(l)) if l else 0


rows = []
GROUPS = [("cr-driver, ordinary", lambda s: s.role == "cr-driver" and {"round", "ship", "handback"} <= words(s)),
          ("cr-driver, other", lambda s: s.role == "cr-driver" and not {"round", "ship", "handback"} <= words(s))]
GROUPS += [(r, lambda s, r=r: s.role == r) for r in ("stack-driver", "release-driver", "study-driver", "pruning-driver", "foreman", "chief-of-staff",
                                                     "griller", "spec-writer", "spec-critic", "retro-critic", "verifier", "inspector", "coder", "investigator", "conflict-resolver", "debugger")]
share = {}
for name, pick in GROUPS:
    ss = [s for s in S if s.first >= NOW and pick(s)]
    if not ss:
        continue
    f = [chantier_bytes(s) for s in ss]
    tot_ = [sum(x) for x in f]
    seen = collections.Counter(t for s in ss for t in {t for _, _, t, _ in ses.reads(s)} if t in T)
    always = [(t, n / len(ss)) for t, n in seen.most_common() if n / len(ss) >= 0.8]
    share[name] = [(t, n / len(ss)) for t, n in seen.most_common(8)]
    ctx = [e["ctx"] for s in ss for e in s.events if e.get("ctx")]
    carried = re_read = 0
    for s in ss:
        m = sorted({(e["t"], e["ctx"], e["out"]) for e in s.events})
        re_read += sum(x[1] for x in m)
        for e in s.events:
            b = (sum(e["got"].values()) if e.get("got") and not e.get("viafile") else 0)
            if b:
                carried += TOK * b * sum(1 for x in m if x[0] > e["t"])
    rows.append([name, len(ss), med([s.model_calls for s in ss]), med([x[1] for x in f]), max(x[1] for x in f), med([x[0] for x in f]), max(x[0] for x in f), med([x[2] for x in f]),
                 med([x[3] for x in f]), med(tot_), max(tot_), int(med(tot_) * TOK), int(st.mean(ctx)) if ctx else 0, f"{carried / re_read:.1%}" if re_read else "",
                 "; ".join(f"`{t}` {p:.0%}" for t, p in always) or "none"])
print(md(rows, ["role", "sessions", "calls (median)", "brief", "brief max", "help", "help max", "--help", "skill", "all, median", "all, highest", "tokens", "context a call (mean)", "help pages' share of the context re-read", "read by 80 % or more"]))
for k, v in share.items():
    print(k, "; ".join(f"{t} {p:.0%}" for t, p in v))

section("when an always-read page is read")
rows = []
for name, pick in GROUPS[:1] + GROUPS[2:3] + GROUPS[6:9] + GROUPS[9:10]:
    ss = [s for s in S if s.first >= NOW and pick(s)]
    d = collections.defaultdict(list)
    for s in ss:
        fs, seen = first_step(s), set()
        for i, e, t, b in ses.reads(s):
            if t in T and t not in seen:
                seen.add(t)
                d[t].append((i + 1, i < fs, b / size(t) if b else 0, s.kind))
    for t, l in sorted(d.items(), key=lambda x: -len(x[1]))[:9]:
        n = {k: sum(s.kind == k for s in ss) for k in ("own", "other", "eval")}
        rows.append([name, f"`{t}`", size(t), f"{len(l) / len(ss):.0%}", *(f"{sum(x[3] == k for x in l) / n[k]:.0%}" if n[k] else "-" for k in ("own", "other", "eval")), med([x[0] for x in l]), f"{sum(x[1] for x in l) / len(l):.0%}", f"{sum(x[2] < 0.9 for x in l) / len(l):.0%}"])
print(md(rows, ["role", "topic", "bytes", "sessions", "own", "other", "eval", "tool call no. (median)", "before the first step", "printed in part"]))

section("refused help calls")
bad = [(s, e) for s in S for e in s.events if e.get("unknown") and not e.get("got")]
print(len(bad), "calls,", len({s.id for s, _ in bad}), "sessions; with a good topic beside:", sum(bool((set(e.get("asked", [])) & KNOWN) - set(e["unknown"])) for _, e in bad))
since = [(s, e) for s, e in bad if e["t"] >= NOW]
print("since NOW", len(since), "calls", len({s.id for s, _ in since}), "sessions", collections.Counter(s.role for s, _ in since).most_common())
names = collections.Counter(u for _, e in since for u in e["unknown"])
CMDS = set("take round note phase gate push ship handback handoff lease wait msg next host help init playbook brief open order status asks triage close cancel foreman seat access rules file summary watch retro judge agents conflicts release forge-stack board web live login cost pause sync models verdict log issues preflight".split())
print("names", names.most_common(25), "that are commands", sum(n for u, n in names.items() if u in CMDS), "of", sum(names.values()))
allhelp = [e for s in S if s.first >= NOW for e in s.events if e.get("got") and not e.get("viafile") or e.get("unknown")]
print("help calls since NOW", len(allhelp), "context of a refused call, mean", int(st.mean([e["ctx"] for _, e in since if e.get("ctx")])))

section("the Rare cases lines")
CARD = {"cr-driver": "cr-driver.md", "stack-driver": "stack-driver.md", "release-driver": "release-driver.md", "study-driver": "study-driver.md",
        "pruning-driver": "pruning-driver.md", "qa-driver": "qa-driver.md", "chief-of-staff": "chief-of-staff.md", "foreman": "foreman.md", "griller": "griller-skill.md", "verifier": "verifier.md", "spec-writer": "spec-writer.md"}
rare, inline = {}, {}
for r, f in CARD.items():
    text = (R / f).read_text(encoding="utf-8")
    line = "\n".join(x for x in text.splitlines() if re.match(r"(CRs by number and slug\. )?Rare( cases)?\b", x))
    rest = text.replace(line, "") if line else text
    rare[r] = {w for w in re.findall(r"`(?:\$CHANTIER )?(?:help )?([a-z][a-z0-9-]+)`", line) if w in T}
    inline[r] = {w for m in re.finditer(r"\bhelp ([a-z][a-z0-9-]+(?: [a-z][a-z0-9-]+)*)", rest) for w in m[1].split(" ") if w in T}
    path = {"cr-driver": "topics/cr-path.md", "pruning-driver": "topics/cr-path.md"}.get(r)
    onpath = {t for t in rare[r] if path and path in P[t]["topics"]}
    only = rare[r] - inline[r] - onpath - {t for t in rare[r] if P[t]["cli"]}
    print(f"{r}: card {lf(R / f)}, line {len(line.encode())} bytes, {len(rare[r])} topics; named by the CLI {sorted(t for t in rare[r] if P[t]['cli'])}; also in the card's rules {sorted(rare[r] & inline[r])}; on the path page {sorted(onpath)}; ONLY here {sorted(only)}")
src = collections.defaultdict(collections.Counter)
only_reads = collections.defaultdict(collections.Counter)
for s in S:
    if s.first < NOW or s.role not in CARD:
        continue
    cli, page, told, tl = {}, {}, set(), list(s.told)
    for i, e in enumerate(s.events):
        while tl and tl[0][0] <= e["t"]:
            told |= set(tl.pop(0)[1])
        for t in (e.get("got") or {}) if not e.get("viafile") else []:
            if t not in T or not is_use(s, t):
                continue
            k = ("a CLI line, 10 calls before or less" if t in cli and i - cli[t] <= 10 else "a CLI line, earlier" if t in cli else "a help page read before" if t in page
                 else "a prompt or message" if t in told else "the card's rules" if t in inline.get(s.role, set()) else "the card's list only" if t in rare.get(s.role, set()) else "nothing seen")
            src[s.role][k] += 1
            if k == "the card's list only":
                only_reads[s.role][t] += 1
        for t in e.get("named", []):
            cli[t] = i
        for t in e.get("xref", []):
            page.setdefault(t, i)
keys = ["a CLI line, 10 calls before or less", "a CLI line, earlier", "a help page read before", "the card's rules", "the card's list only", "a prompt or message", "nothing seen"]
print(md([[r, sum(v.values()), *(v[k] for k in keys)] for r, v in src.items()], ["role", "reads", *keys]))
for r, v in only_reads.items():
    print(r, v.most_common())
print("list calls", collections.Counter((s.role, s.kind) for s in S for e in s.events if ("help" in e.get("c", []) and "asked" not in e and not e.get("dash"))).most_common(20))

section("the project's own PR template")
c = collections.defaultdict(collections.Counter)
for s in S:
    if s.first >= NOW and s.role == "cr-driver" and {"round", "ship", "handback"} <= words(s):
        got = {t for _, _, t, _ in ses.reads(s)}
        c[s.project][("shipped page" if "pr-template" in got else "no shipped page") + (", project's file" if any(e.get("tpl") for e in s.events) else "")] += 1
for p, v in c.items():
    print(p, dict(v))

section("grill-visuals since it is mandatory")
g = [s for s in S if s.role == "griller" and s.first >= "2026-12-17T07:21"]
print(len(g), "Griller sessions;", sum(any(t == "grill-visuals" for _, _, t, _ in ses.reads(s)) for s in g), "read it;", sum(any(e["k"] == "AskUserQuestion" for e in s.events) for s in g), "asked by the question tool;",
      sum(any(e["k"] == "AskUserQuestion" for e in s.events) and not any(t == "grill-visuals" for _, _, t, _ in ses.reads(s)) for s in g), "asked and never read it")
