"""Stage 1: read the local Claude Code transcripts and keep counts only.

    python extract.py <chantier checkout> <out.jsonl> [--folders <regex>] [--since 2026-12-04]

One JSON line per transcript file: the role its first prompt or skill names, the projects and
batches its chantier commands name, and one short event per tool call (command words, topic names,
card names, byte figures). No prompt, reply, path or command text is kept. The classification is
the eval kit's (`evals/kit/behaviour.py`, `cost_scorecard.py`); what is added here: the topics a
result really printed (its `topic <name>:` header lines), the bytes of each, and the topics a CLI
line named before.
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
from multiprocessing import Pool
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("checkout")
ap.add_argument("out")
ap.add_argument("--folders", default=".")
ap.add_argument("--since", default="2026-12-04")
ap.add_argument("--jobs", type=int, default=12)
A = ap.parse_args()
KIT = Path(A.checkout) / "evals" / "kit"
sys.path.insert(0, str(KIT))
import audit  # noqa: E402
import behaviour  # noqa: E402
import cost_scorecard  # noqa: E402

TOPICS = json.loads(behaviour.TOPICS.read_text(encoding="utf-8"))["topics"]
SINCE = A.since
HEAD = re.compile(r"^(?:\s*\d+\t)?topic ([a-z][a-z0-9-]*): .*\([a-z, -]+\)\s*$", re.M)
FILEHEAD = re.compile(r"^--- references/([\w./#+ -]+?) ---\s*$", re.M)
NAMED = re.compile(r"\bhelp ((?:[a-z][a-z0-9-]+)(?: [a-z][a-z0-9-]+)*)")
FOREMAN = re.compile(r"^chantier Foreman n°(\d+) of batch (\S+?),")
PROMPT = re.compile(r"^chantier (?P<role>[a-z][a-z0-9-]*) for (?P<what>.+?)(?: of batch (?P<batch>[\w-]+))?, in the project")
SKILL_BASE = re.compile(r"^Base directory for this skill: .*[\\/]skills[\\/](chantier|chief-of-staff|griller|status|configure)\s*$", re.M)
PROJ = re.compile(r"[\\/]projects[\\/]([\w-]+)(?=[\"'\s\\/]|$)")
BPROJ = re.compile(r"chantier[\\/]+briefs[\\/]+([\w-]+)[\\/]+([\w-]+)[\\/]+([\w.-]+?)\.md")
BATCH = re.compile(r"\bbatch-\d+\b")
GIT = re.compile(r"\bgit(?:\s+-C\s+(?:\"[^\"]*\"|'[^']*'|\S+)|\s+-c\s+\S+|\s+--[\w-]+(?:=\S+)?)*\s+([a-z][a-z-]+)")
GH = re.compile(r"\b(gh|glab)\s+([a-z]+)\s+([a-z]+)")
VERSION = re.compile(r"chantier-version: (\d+\.\d+\.\d+)")
ARGWORD = re.compile(r"<command-args>\s*([\w-]*)")
PERSISTED = re.compile(r"Output too large|Full output saved to|output truncated|\[\d+ lines truncated\]")
ROLEWORDS = "|".join(sorted(audit.ROLES, key=len, reverse=True))
TEMPLATE = re.compile(r"pull_request_template|pull-request\.guidelines", re.I)  # the project's own PR rules
FACTS = {"beside": "ci: beside the long gate", "nogate": "names no long gate", "chain": "chain base:",
         "resume": "resume:", "rebase": "rebase:", "context": "context:", "prlink": "PR:"}
WORD = re.compile(r"[a-z][a-z-]*")
T3 = re.compile(r"\A\s*\[T3 Code: [^\n]*\][ \t]*(?:\n[ \t]*)*(?:Act as the [^\n]*? sub-agent for this task\.[ \t]*(?:\n[ \t]*)*)?")
CARDKINDS = ("hosts/", "forges/", "topics/")


def h(s):
    return hashlib.sha1(str(s).encode()).hexdigest()[:12]


def blen(s):
    return len(s.encode("utf-8", "replace"))


ARRAY = re.compile(r"(?<![\w$])(\w+)=\(([^()\n]*\bchantier\b[^()\n]*)\)")
LOOP = re.compile(r"\bfor\s+(\w+)\s+in\s+([^;\n]+?)\s*(?:;|\n)\s*do\b")
PSLOOP = re.compile(r"\bforeach\s*\(\s*\$(\w+)\s+in\s+@?\(?([^)]*)\)?\s*\)", re.I)
PSFUNC = re.compile(r"\bfunction\s+([\w-]+)\s*(?:\([^)]*\)\s*)?\{([^{}]*\bchantier\b[^{}]*)\}", re.I)


HELD = re.compile(r"(?:^|[;&\s])(?:export\s+)?\$?(?:env:)?(\w+)\s*=\s*(\"[^\"\n]*\"|'[^'\n]*')")
SPLAT = re.compile(r"\$(\w+)\s*=\s*@\(([^)]*['\"]chantier['\"][^)]*)\)")


def held(c):
    """The variables a command sets to a value that holds the CLI's call, each assignment read on
    its own (the kit's `ASSIGN` takes the first of a line)."""
    return {m[1] for m in HELD.finditer(c) if re.search(r"\schantier(?=[\s\"'])", m[2])}


def normal(c):
    """The command with the forms the kit's `cli_calls` does not read written as it reads them: a
    `timeout`, a bash array holding the CLI, a PowerShell function that hands `@args` on, a call after `do`,
    `then` or `{`, and a `for` loop over topic names."""
    c = re.sub(r"(?:Invoke-Expression|\biex)\s+\"(\$\w+\s[^\"\n]*)\"", r"\1", c)
    for m in list(SPLAT.finditer(c)):
        c = c.replace(m[0], "")
        c = re.sub(r"(?:&\s*)?\b(?:uv|uvx)(?:\.exe)?\s+@" + m[1] + r"(?=\s)", "chantier", c)
    for m in list(ARRAY.finditer(c)):
        name = m[1]
        c = c.replace(m[0], name + "=" + "'" + m[2].replace("'", "") + "'")
        c = re.sub(r"[\"']?\$\{" + name + r"\[[@*]\]\}[\"']?", "$" + name, c)
    for m in list(PSFUNC.finditer(c)):
        if "args" in m[2].lower():
            c = c.replace(m[0], "")
            c = re.sub(r"(?<![\w$-])" + re.escape(m[1]) + r"(?=\s)", "chantier", c)
    for m in list(LOOP.finditer(c)) + list(PSLOOP.finditer(c)):
        words = " ".join(w for w in re.findall(r"[a-z][a-z0-9-]+", m[2]))
        c = re.sub(r"(\bhelp\s+)[\"']?\$\{?" + m[1] + r"\}?[\"']?", lambda k: k[1] + words, c)
    c = re.sub(r"(^|[;&|\n]\s*)(?:do|then|else|\{|\(|!)\s+(?=[$\w\"'&])", r"\1", c)
    return re.sub(r"(^|[;&|\n]\s*)timeout\s+(?:-\S+\s+)*\d+[smh]?\s+", r"\1", c)


def names_in(text):
    return {n for m in NAMED.finditer(text) for n in m[1].split(" ") if n in TOPICS}


def printed(text):
    """{topic: bytes} of a help output, and {file: bytes} by its reading headers."""
    heads = list(HEAD.finditer(text))
    out, files = {}, {}
    for a, b in zip(heads, heads[1:] + [None]):
        part = text[a.start(): b.start() if b else len(text)]
        out[a[1]] = out.get(a[1], 0) + blen(part)
    fh = list(FILEHEAD.finditer(text))
    for a, b in zip(fh, fh[1:] + [None]):
        part = text[a.start(): b.start() if b else len(text)]
        cut = HEAD.search(part)
        if cut:
            part = part[: cut.start()]
        files[a[1]] = files.get(a[1], 0) + blen(part)
    return out, files


def role_line(text):
    text = T3.sub("", text).strip()
    line = text.splitlines()[0].strip() if text else ""
    m = FOREMAN.match(line)
    if m:
        return {"role": "foreman", "batch": m[2], "what": "batch", "n": int(m[1])}
    m = PROMPT.match(line)
    if m:
        what = m["what"].split(" ")[0]
        return {"role": m["role"], "batch": m["batch"], "what": what if re.fullmatch(r"CR-\d+", what) else "other"}
    m = re.match(r"^chantier ([a-z][a-z0-9-]*) for ", line)
    if m:
        b = BATCH.search(line)
        return {"role": m[1], "batch": b[0] if b else None, "what": "other"}
    return None


def scan(job):
    path, main, folder, meta, parent = job
    d = {"file": h(path.stem), "folder": folder, "main": main, "meta": meta, "parent": h(parent) if parent else None,
         "forks": [], "roles": [], "skills": [], "projects": {}, "batches": {}, "events": [], "first": None,
         "last": None, "msgs": 0, "t3": False, "copilot": False, "compactions": 0, "worktree": None, "fallback": 0, "told": []}
    forks, msgs, names, pending, seen = set(), {}, set(), {}, set()
    prompts = 0
    try:
        handle = open(path, encoding="utf-8", errors="replace")
    except OSError:
        return None
    with handle:
        for line in handle:
            if '"type":"user"' not in line and '"type":"assistant"' not in line and '"type": "' not in line:
                continue
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if not isinstance(r, dict):
                continue
            kind, msg = r.get("type"), r.get("message")
            if kind not in ("user", "assistant") or not isinstance(msg, dict):
                continue
            ts = str(r.get("timestamp") or "")
            fk = r.get("forkedFrom")
            if isinstance(fk, dict) and fk.get("sessionId"):
                forks.add(h(fk["sessionId"]))
            if ts:
                d["first"] = min(d["first"] or ts, ts)
                d["last"] = max(d["last"] or ts, ts)
            if d["worktree"] is None and r.get("cwd"):
                d["worktree"] = "worktree" in str(r["cwd"])
            content = msg.get("content")
            blocks = [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
            if kind == "assistant":
                mid = msg.get("id")
                if mid not in msgs:
                    msgs[mid] = len(msgs)
                for b in blocks:
                    if b.get("type") != "tool_use" or b.get("id") in seen:
                        continue
                    seen.add(b.get("id"))
                    args = b.get("input") if isinstance(b.get("input"), dict) else {}
                    name = str(b.get("name"))
                    e = {"id": h(b.get("id")), "t": ts[:19], "m": msgs[mid], "k": name if re.fullmatch(r"[A-Za-z]+", name) else "mcp"}
                    u = msg.get("usage") if isinstance(msg.get("usage"), dict) else {}
                    e["ctx"] = sum(u.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
                    e["out"] = u.get("output_tokens") or 0
                    if TEMPLATE.search(json.dumps(args)):
                        e["tpl"] = 1
                    m = BPROJ.search(json.dumps(args).replace("\\\\", "/"))
                    if m:
                        r = re.search(r"-(" + ROLEWORDS + r")$", m[3])
                        e["brief"] = r[1] if r else "other"
                    if name in behaviour.SHELLS and isinstance(args.get("command"), str):
                        c = args["command"]
                        for p in PROJ.findall(c):
                            d["projects"][p] = d["projects"].get(p, 0) + 1
                        for x in BATCH.findall(c):
                            d["batches"][x] = d["batches"].get(x, 0) + 1
                        names |= held(c)
                        calls = behaviour.cli_calls(cost_scorecard.unfold(normal(c)), names)
                        if calls or "chantier" in c:
                            words, topics, fors, dash = [], [], [], 0
                            for call in calls:
                                w = behaviour.words_of(call)
                                plain = [behaviour.unquote(t) for t in call]
                                words.append(" ".join(x for x in w[:3] if WORD.fullmatch(x)) or "-")
                                if w and w[0] == "help":
                                    topics += behaviour.help_names(plain)
                                    if "--for" in plain:
                                        i = plain.index("--for") + 1
                                        fors.append(plain[i] if i < len(plain) and WORD.fullmatch(plain[i]) else "other")
                                elif w and w[0] == "brief" and "--pass" in plain[:-1]:
                                    kind = plain[plain.index("--pass") + 1]
                                    e["pass"] = kind if kind in ("normal", "matrix", "description", "image") else "other"
                                elif "--help" in plain or "-h" in plain:
                                    dash += 1
                            if words:
                                e["c"] = words
                            if topics:
                                e["asked"] = topics
                            if fors:
                                e["for"] = fors
                            if dash:
                                e["dash"] = dash
                            if re.search(r"(?:--project|--from)[ =][\"']?[^\"'\s]*worktree", c):
                                e["wt"] = 1
                        if "c" not in e and re.search(r"\bhelp\b", c):
                            e["help?"] = 1
                        g = [x for x in GIT.findall(c)]
                        if g:
                            e["git"] = g[:4]
                        f = [" ".join(x) for x in GH.findall(c)]
                        if f:
                            e["gh"] = f[:4]
                        cards = behaviour.card_names(c)
                        if cards:
                            e["cards"] = [x for x in cards if x != "other-card"][:12]
                            e["cardwt"] = int("worktree" in c)
                    elif name in ("Read", "Grep", "Glob", "Edit", "Write"):
                        p = str(args.get("file_path") or args.get("path") or "")
                        cards = behaviour.card_names(p)
                        m = BPROJ.search(p)
                        if m:
                            d["projects"][m[1]] = d["projects"].get(m[1], 0) + 1
                            d["batches"][m[2]] = d["batches"].get(m[2], 0) + 1
                        if cards:
                            e["cards"] = [x for x in cards if x != "other-card"][:3]
                            e["cardwt"] = int("worktree" in p)
                            if args.get("offset") or args.get("limit"):
                                e["part"] = [args.get("offset"), args.get("limit")]
                    elif name == "Skill":
                        s = str(args.get("skill"))
                        if s.startswith("chantier:"):
                            e["skill"] = s
                            a = re.match(r"\s*([a-z-]*)", str(args.get("args") or ""))
                            d["skills"].append([ts[:19], s[9:], a[1] if a and a[1] in ("reload", "foreman", "direct", "factory") else "", 0])
                    pending[b.get("id")] = e
                    d["events"].append(e)
                continue
            results = [b for b in blocks if b.get("type") == "tool_result"]
            for b in results:
                e = pending.pop(b.get("tool_use_id"), None)
                if e is None:
                    continue
                text = behaviour.text_of(b.get("content"))
                e["b"] = blen(text)
                if b.get("is_error"):
                    e["err"] = 1
                if behaviour.denial_kind(text):
                    e["denied"] = 1
                if "c" in e and "asked" not in e:
                    f = [k for k, x in FACTS.items() if x in text]
                    if f:
                        e["facts"] = f
                if "c" in e or "asked" in e:
                    if PERSISTED.search(text[:400]) or PERSISTED.search(text[-400:]):
                        e["cut"] = 1
                    m = behaviour.REFUSAL.search(text[:4000])
                    if m and m[1].startswith("no topic"):
                        said = re.sub(r"\([^)]*\)", "", m[1].split(";")[0])
                        e["unknown"] = [x for x in re.findall(r"[a-z][a-z0-9-]+", said) if x not in ("no", "topic", "topics")][:4]
                    elif m:
                        e["ref"] = 1
                got, files = printed(text) if "topic " in text and "--- references/" in text else ({}, {})
                if got and "c" not in e and e["k"] in behaviour.SHELLS:
                    d["fallback"] += 1
                if got and e["k"] in behaviour.SHELLS:
                    e["got"], e["files"] = got, files
                    if "c" not in e and not e.pop("help?", 0):
                        e["viafile"] = 1  # a saved help output read again, not a `help` call
                    cut = HEAD.search(text).start()
                    if "c" in e and names_in(text[:cut]):
                        e["named"] = sorted(names_in(text[:cut]))
                    if names_in(text[cut:]):
                        e["xref"] = sorted(names_in(text[cut:]))
                elif e["k"] in behaviour.SHELLS and "c" in e and "asked" not in e and "for" not in e:
                    if names_in(text):
                        e["named"] = sorted(names_in(text))
                elif "cards" in e and names_in(text):
                    e["cardnames"] = sorted(names_in(text))
                tr = r.get("toolUseResult")
                if isinstance(tr, dict) and isinstance(tr.get("file"), dict) and "cards" in e:
                    f = tr["file"]
                    e["lines"] = [f.get("startLine"), f.get("numLines"), f.get("totalLines")]
            if results:
                continue
            texts = [content] if isinstance(content, str) else [str(b.get("text", "")) for b in blocks]
            for t in texts:
                if not t.strip():
                    continue
                told = names_in(t) if not SKILL_BASE.search(t[:600]) else set()
                if told:
                    d["told"].append([ts[:19], sorted(told)])
                if t.lstrip().startswith("[T3 Code:"):
                    d["t3"] = True
                if behaviour.WAKE_COMPACTION in t[:400]:
                    d["compactions"] += 1
                m = SKILL_BASE.search(t[:600])
                if m:
                    a = re.search(r"^ARGUMENTS: *([a-z-]*)", t, re.M)
                    v = VERSION.search(t)
                    d["skills"].append([ts[:19], m[1], a[1] if a and a[1] in ("reload", "foreman", "direct", "factory") else "", blen(t), v[1] if v else None])
                    continue
                m = re.search(r"<command-name>/?chantier:([a-z-]+)</command-name>", t[:600])
                if m:
                    a = ARGWORD.search(t[:2000])
                    d["skills"].append([ts[:19], m[1], a[1] if a and a[1] in ("reload", "foreman", "direct", "factory") else "", 0])
                    continue
                r1 = role_line(t)
                if r1:
                    r1["t"] = ts[:19]
                    r1["first"] = prompts == 0
                    r1["bytes"] = blen(t)
                    d["roles"].append(r1)
                if not t.lstrip().startswith("<"):
                    prompts += 1
    d["forks"] = sorted(forks)
    d["msgs"] = len(msgs)
    d["own"] = h(path.stem)
    return d


def jobs():
    root = behaviour.projects_root(None)
    lim = datetime.datetime.fromisoformat(SINCE).timestamp()
    for folder in sorted(p for p in root.iterdir() if p.is_dir() and re.search(A.folders, p.name)):
        for p in folder.glob("*.jsonl"):
            if p.stat().st_mtime >= lim:
                yield p, True, folder.name, None, None
        for p in folder.glob("*/subagents/**/agent-*.jsonl"):
            if p.stat().st_mtime < lim:
                continue
            meta = None
            try:
                meta = json.loads(p.with_name(p.stem + ".meta.json").read_text(encoding="utf-8")).get("agentType")
            except (OSError, ValueError, AttributeError):
                pass
            yield p, False, folder.name, meta if isinstance(meta, str) else None, p.relative_to(folder).parts[0]


if __name__ == "__main__":
    todo = sorted(jobs(), key=lambda j: -j[0].stat().st_size)
    print(len(todo), "transcripts", file=sys.stderr)
    with Pool(A.jobs) as pool, open(A.out, "w", encoding="utf-8") as out:
        for i, d in enumerate(pool.imap_unordered(scan, todo, chunksize=1), 1):
            if d:
                out.write(json.dumps(d) + "\n")
            if i % 500 == 0:
                print(i, file=sys.stderr)
