"""Shared reader of the study: one dict per agent, one entry per model call.

Reuses the eval kit (`behaviour.cli_calls`, `words_of`, `cost_scorecard.unfold`, `audit.PROMPT`) and
chantier's own price table. Reads transcripts; keeps in memory what a table needs; prints counts only.
Usage: import it from a checkout: PYTHONPATH=<checkout>/evals/kit;<checkout>/skills/chantier/scripts/cli/src
"""
from __future__ import annotations
import json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve()
KIT = None
for p in sys.path:
    if (Path(p) / "cost_scorecard.py").is_file():
        KIT = Path(p)
assert KIT, "put evals/kit on PYTHONPATH"
sys.path.insert(0, str(KIT.parents[1] / "skills/chantier/scripts/cli/src"))
import behaviour as b  # noqa: E402
import cost_scorecard as cs  # noqa: E402
from chantier.costs import transcripts as costs  # noqa: E402

PROJECTS = Path.home() / ".claude" / "projects"
SLUG = re.sub(r"[^A-Za-z0-9]", "-", str(Path.home() / "Projets" / "chantier"))  # the transcript folder of a checkout
EVAL = SLUG + "-eval-real-foreman-"
RUNS = {"run9": EVAL + "2026-12-04-run9", "run10": EVAL + "2026-12-04-run10", "run11": EVAL + "2026-12-09",
        "run12": EVAL + "2026-12-12", "run13": EVAL + "2026-12-17"}
REAL = SLUG
# the prices CR-660 adds for the 5.6 models, the same as the 5.5 ones
PRICES = {m: dict(zip(costs.PRICE_KEYS, costs.PRICE[old])) for m, old in
          (("claude-opus-5-6", "claude-opus-5-5"), ("claude-sonnet-5-6", "claude-sonnet-5-5"))}

UNTIL = "2026-12-24T08:45:00"  # records later than this are not read: batch-37 is still running

SPLIT = re.compile(r"&&|\|\||[;|\n]")
TRIVIAL = {"cd", "echo", "export", "set", "true", "printf", "head", "tail", "pushd", "popd", "Set-Location", "Select-Object",
           "Write-Output", "sed", "cat", "grep", "tr", "cut", "exit", "sleep", "}", "{", "fi", "if", "[", "test", "for", "while", "until", "tee", "ls", "pwd", "read", ")", "wait", "mkdir", "HEREDOC", "wc", "then", "do", "done", "2>&1", ":"}


HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n.*?\n\s*\2(?=\s|$)", re.S)
QUOTED = re.compile(r"\"(?:\\.|[^\"\\])*\"|'[^']*'", re.S)


def bare(command: str) -> str:
    """The command with its heredoc bodies and its quoted texts holding a separator taken out."""
    command = HEREDOC.sub(" HEREDOC ", command)
    return QUOTED.sub(lambda m: m[0] if not re.search(r"[;|\n]|&&", m[0]) else '"Q"', command)


EVAL = re.compile(r"""(^|[;&|\n(]\s*)eval\s+(?:"((?:\\.|[^"\\])*)"|'([^']*)')""")
ASSIGNED = re.compile(r"""^(?:export\s+|local\s+|readonly\s+)?\$?(?:env:)?\w+\s?=\s?(?:"[^"]*"|'[^']*'|\$\([^)]*\)|\([^)]*\)|\S*)\s*""")


def uneval(command: str) -> str:
    """`eval "$C note ..."` written `$C note ...`: the kit's reader knows no `eval`, batch-37's agents use it."""
    command = EVAL.sub(lambda m: m[1] + (m[2] or m[3] or "").replace('\\"', '"'), command)
    return re.sub(r"(^|[;&|\n(]\s*)(?:(?:timeout\s+(?:-\S+\s+)*\d+[smh]?|do|then|else|if)\s+)+", r"\1", command)


def first_words(command: str, names: set) -> list[str]:
    """The first word of each segment that is no chantier call (a filter after a pipe included)."""
    out = []
    for seg in SPLIT.split(bare(command)):
        seg = seg.strip().lstrip("(").strip()
        while (m := ASSIGNED.match(seg)) and m[0]:
            seg = seg[m.end():]
        if not seg or seg.startswith("#"):
            continue
        if b.cli_calls(seg, names):
            continue
        toks = b.TOKEN.findall(seg)
        while toks and re.match(r"^\$?(?:env:)?\w+=", toks[0]):
            toks = toks[1:]
        if len(toks) > 1 and toks[1] == "=":
            continue
        if toks:
            out.append(re.split(r"[\\/]", b.unquote(toks[0]))[-1].removesuffix(".exe"))
    return out


def tool_info(block: dict, names: set) -> dict:
    args = block.get("input") if isinstance(block.get("input"), dict) else {}
    name = block.get("name")
    info = {"id": block.get("id"), "name": name, "chantier": [], "other": [], "result": None, "len": 0,
            "err": False, "kind": None, "command": None, "args": args, "kit": 0}
    if name in b.SHELLS and isinstance(args.get("command"), str):
        command = cs.unfold(args["command"])
        info["kit"] = len(b.cli_calls(command, set(names)))
        command = uneval(command)
        info["command"] = command
        for call in b.cli_calls(command, names):
            info["chantier"].append({"words": b.words_of(call), "plain": [b.unquote(t) for t in call]})
        info["other"] = first_words(command, names)
    return info


def read(paths: list[Path], role: str, what: str, group: str) -> dict:
    """One agent from its transcript(s): the forks T3 Code copies are one agent, read once by message id."""
    calls: dict[str, dict] = {}
    tools: dict[str, dict] = {}
    names: set = set()
    events = []  # (time, 'wake'|'call', id)
    seen_user = set()
    shape = None; blobs = []; atts = []; first_done = False; efforts = Counter(); versions = Counter(); compactions = 0
    entry = Counter()
    for path in paths:
        shape_hash = None
        for line in open(path, encoding="utf-8", errors="replace"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            t = r.get("type")
            if (r.get("timestamp") or "") > UNTIL: continue
            if t == "system" and r.get("subtype") == "compact_boundary" and r.get("uuid") not in seen_user:
                seen_user.add(r.get("uuid")); compactions += path == paths[0]  # the largest copy holds them all
            if not first_done:
                if t == "api-request-shape":
                    shape = r["shape"]
                elif t == "api-request-blob":
                    blobs.append(r["message"])
                elif t == "attachment":
                    a = r["attachment"]; ren = r.get("rendered") or []
                    atts.append((a.get("type"), sum(len(x) if isinstance(x, str) else len(x.get("text", "") or json.dumps(x)) for x in ren), a))
            if t == "assistant":
                m = r.get("message") or {}
                mid, u = m.get("id"), m.get("usage")
                if not u or m.get("model") == "<synthetic>" or not mid:
                    continue
                first_done = True
                versions[r.get("version")] += 1; entry[r.get("entrypoint")] += 1
                if r.get("effort"): efforts[r["effort"]] += 1
                tok = costs._tokens(u, path, 0)
                if mid not in calls:
                    if not any(tok): continue
                    calls[mid] = {"id": mid, "t": r.get("timestamp"), "model": m.get("model"), "tokens": tok, "tools": [],
                                  "text": 0, "think": 0}
                    events.append((r.get("timestamp"), "call", mid))
                c = calls[mid]
                # the last record of a message holds its final output count
                if tok[4] > c["tokens"][4]: c["tokens_last"] = tok
                for block in m.get("content") or []:
                    if not isinstance(block, dict): continue
                    if block.get("type") == "tool_use" and block.get("id") not in tools:
                        info = tool_info(block, names)
                        tools[block["id"]] = info; c["tools"].append(info)
                    elif block.get("type") == "text": c["text"] += len(block.get("text") or "")
                    elif block.get("type") == "thinking": c["think"] += 1
            elif t == "user":
                m = r.get("message") or {}; content = m.get("content")
                blocks = content if isinstance(content, list) else []
                res = [x for x in blocks if isinstance(x, dict) and x.get("type") == "tool_result"]
                for x in res:
                    info = tools.get(x.get("tool_use_id"))
                    if info is None or info["result"] is not None: continue
                    text = b.text_of(x.get("content")); info["result"] = text; info["len"] = len(text)
                    info["err"] = bool(x.get("is_error"))
                if not res and r.get("uuid") not in seen_user and not r.get("isMeta"):
                    seen_user.add(r.get("uuid"))
                    events.append((r.get("timestamp"), "wake", b.text_of(content)))
    events.sort(key=lambda e: (e[0] or "", e[1] != "wake"))
    ordered, woke, wtext = [], False, None
    for when, kind, x in events:
        if kind == "wake":
            woke, wtext = True, x
        else:
            c = calls[x]; c["woke"] = woke; c["wake"] = wtext if woke else None; woke, wtext = False, None
            ordered.append(c)
    for c in ordered:
        c["ctx"] = sum(c["tokens"][:4])
        rate = costs._price(c["model"], c["ctx"], PRICES)
        c["usd"] = [a * p / 1e6 for a, p in zip(c["tokens"], rate)] if rate else None
    return {"role": role, "what": what, "group": group, "calls": ordered, "names": names, "shape": shape, "blobs": blobs,
            "atts": atts, "efforts": efforts, "versions": versions, "entry": entry, "files": len(paths), "paths": paths,
            "compactions": compactions}


def head(path: Path):
    """(first prompt, its time) of a transcript."""
    for line in open(path, encoding="utf-8", errors="replace"):
        if '"user"' not in line: continue
        try: r = json.loads(line)
        except ValueError: continue
        if r.get("type") == "user" and not r.get("isMeta"):
            return b.text_of(r["message"]["content"]), r.get("timestamp"), r.get("uuid")
    return "", None, None


def role_of(first: str, meta: str | None):
    text = b.audit.T3_PREFIX.sub("", first or "").lstrip()
    line = text.splitlines()[0] if text else ""
    m = b.audit.PROMPT.match(line)
    if meta and meta.startswith("chantier:"):
        return meta[9:], (m["what"] if m else "")
    if line.startswith("chantier Foreman n°"):
        return "foreman", "batch"
    if m:
        return m["role"], m["what"]
    q = b.audit.QA_PROMPT.match(line)
    return (q["role"], q["what"]) if q else (None, "")


def load(folder: str, group: str, since: str = "", roles: set | None = None, batch: str | None = None) -> list[dict]:
    mains = defaultdict(list)
    for path in sorted((PROJECTS / folder).glob("*.jsonl")):
        first, when, uid = head(path)
        if when is None or when < since or when > UNTIL: continue
        role, what = role_of(first, None)
        if batch and (role is None or batch not in first and role != "foreman"): continue
        mains[(when, role, what)].append((path, role, what))
    agents = []
    for key, group_files in mains.items():
        role, what = group_files[0][1:]
        main = read([p for p, *_ in sorted(group_files, key=lambda x: x[0].stat().st_size, reverse=True)], role, what, group)
        main["parent"] = None; agents.append(main)
        seen = set()
        for path, *_ in group_files:
            for sub in sorted(path.with_suffix("").glob("subagents/agent-*.jsonl")):
                if sub.name in seen: continue
                seen.add(sub.name)
                try: meta = json.loads(sub.with_name(sub.stem + ".meta.json").read_text(encoding="utf-8")).get("agentType")
                except (OSError, ValueError): meta = None
                first, *_x = head(sub)
                r, w = role_of(first, meta)
                child = read([sub], r or f"({meta})", w, group); child["parent"] = role; agents.append(child)
    return agents


def usd(calls, i=None):
    if i is None: return sum(sum(c["usd"]) for c in calls if c["usd"])
    return sum(c["usd"][i] for c in calls if c["usd"])


def real() -> list[dict]:
    """Batch-37's agents: the sessions of chantier's own checkout whose prompt names batch-37 (or steers it)."""
    found = load(REAL, "batch37", since="2026-12-18T16:41", batch="batch-37")
    return [a for a in found if a["role"] and not a["role"].startswith("(") and a["calls"]]


def everything() -> dict[str, list[dict]]:
    out = {run: [a for a in load(folder, run) if a["role"]] for run, folder in RUNS.items()}
    out["batch37"] = real()
    return out
