"""Verifier probe of CR-131: disposable bundles, driven through the okfreq CLI."""

import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

V = Path(__file__).resolve().parent
BASE = str(V / "b" / "src")
OLD = str(V / "o" / "src")
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
FAILS: list[str] = []
DEFAULT_SCOPE = "  default: {source_dirs: [src], test_dirs: [tests]}\n"


def clean(text):
    for form in (str(V), V.as_posix(), str(V).replace("\\", "\\\\")):
        text = text.replace(form, "<scratch>")
    return text


def say(*items):
    print(clean(" ".join(str(i) for i in items)))


def check(label, cond, detail=""):
    say("PASS" if cond else "FAIL", label, "" if cond or not detail else f":: {detail}")
    if not cond:
        FAILS.append(label)


def cli(*args, src="-"):
    done = subprocess.run(
        [sys.executable, str(V / "run.py"), src, *map(str, args)],
        capture_output=True, text=True, encoding="utf-8", cwd=str(V), env=ENV,
    )
    return done.returncode, done.stdout + done.stderr


def must(*args, src="-"):
    code, out = cli(*args, src=src)
    if code:
        raise SystemExit(clean(f"{args} exit {code}\n{out}"))
    return out


def make(name, scopes=None, src="-"):
    project = V / name
    shutil.rmtree(project, ignore_errors=True)
    must("init", project / "requirements", src=src)
    if scopes is not None:
        config = project / "requirements" / "config.yml"
        text = config.read_text(encoding="utf-8")
        assert DEFAULT_SCOPE in text
        config.write_text(text.replace(DEFAULT_SCOPE, scopes), encoding="utf-8")
    return project


def new(project, tier, title, scope="default", parent=None, lifecycle="proposed", src="-"):
    args = ["new", tier, title, "--description", f"The product SHALL do {title}.",
            "--project", "demo", "--scope", scope, "--lifecycle", lifecycle, "--path", project]
    if parent:
        args += ["--derives-from", ident(parent)]
    else:
        args += ["--user-need", f"Users need {title}."]
    out = must(*args, src=src)
    return Path(re.search(r"Created (.+\.md)", out).group(1))


def ident(path):
    return re.search(r"(?m)^id: (.+)$", path.read_text(encoding="utf-8")).group(1)


def put(path, line):
    text = path.read_text(encoding="utf-8")
    text, count = re.subn(r"(?m)^(tier: \w+)$", lambda m: f"{m.group(1)}\n{line}", text, count=1)
    assert count == 1
    path.write_text(text, encoding="utf-8")


def dev(path, value):
    put(path, f"known_deviation: {json.dumps(value)}")


def field(path, key, value):
    text = path.read_text(encoding="utf-8")
    text, count = re.subn(rf"(?m)^{key}: .*$", lambda m: f"{key}: {value}", text, count=1)
    if not count:
        put(path, f"{key}: {value}")
    else:
        path.write_text(text, encoding="utf-8")


def reports(project, out="out", src="-"):
    target = V / project.name / out
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir()
    code, text = cli("generate-report", project, "--output-json", target / "r.json",
                     "--output-summary-md", target / "r.md", "--html-single", target / "one.html",
                     "--html-site", target / "site", "--html-chunks", target / "ch", src=src)
    return code, text, target


def read(path):
    return path.read_text(encoding="utf-8")


def plain(markup):
    return html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", " ", markup)))


def pages(root):
    return {p.relative_to(root).as_posix(): read(p) for p in root.rglob("*.html")}


def page_of(files, name):
    found = [k for k in files if k == f"{name}/index.html" or k.endswith(f"/{name}/index.html")]
    assert len(found) == 1, (name, found, list(files))
    return found[0]


def area_page(files, scope):
    found = [k for k, v in files.items() if re.search(rf"(?i)(^|/){scope}/index\.html$", k)]
    assert found, (scope, list(files))
    return found[0]


def standards_md(text):
    if "## Standards followed" not in text:
        return ""
    return re.split(r"(?m)^## (?!Standards)", text.split("## Standards followed", 1)[1])[0]


def standards_one(text):
    if "<h2>Standards followed</h2>" not in text:
        return ""
    return re.split(r"<h2>|<section", text.split("<h2>Standards followed</h2>", 1)[1])[0]


def contracts(target, label):
    from jsonschema import Draft202012Validator

    from okf_schema.okfreq.core import report_schema
    from okf_schema.okfreq.html_manifest import manifest_schema

    data = json.loads(read(target / "r.json"))
    manifest = json.loads(read(target / "ch" / "manifest.json"))
    errors = [e.message for e in Draft202012Validator(report_schema()).iter_errors(data)]
    errors += [e.message for e in Draft202012Validator(manifest_schema()).iter_errors(manifest)]
    check(f"C9 {label}: JSON report (format {data['format_version']}) and manifest (format "
          f"{manifest['format_version']}) validate against their schemas",
          not errors and data["format_version"] == 3 and manifest["format_version"] == 1, errors[:3])
    return data, manifest


def manifest_scopes(manifest):
    return {s["id"]: s for s in manifest["scopes"]}


def scope_yaml(key, token, follows=None, title=None, extra=""):
    lines = [f"  {key}:", f"    title: {title or key.title()}", f"    id_token: {token}",
             "    source_dirs: [src]", "    test_dirs: [tests]"]
    if follows is not None:
        lines.append(f"    follows: {follows}")
    return "\n".join(lines) + "\n" + extra


GFM = "{name: GFM, version: '0.29', url: 'https://github.github.com/gfm/'}"
NESTED = "A list item indented by one space stays in the parent paragraph."


# ------------------------------------------------------------------ C1
def c1():
    say("\n=== C1 one standard, one deviation")
    p = make("c1", scope_yaml("markdown", "MD", GFM, "Markdown"))
    s = new(p, "strs", "Markdown rendering", "markdown")
    r = new(p, "swrs", "Nested lists", "markdown", s)
    dev(r, NESTED)
    rid = ident(r)
    code, out = cli("validate", p)
    say("validate:", code, out.strip())
    check("C1 validate is clean", code == 0 and "0 errors, 0 warnings" in out, out)
    code, out = cli("scope", p)
    check("C1 scope prints follows", code == 0 and "GFM" in out and "0.29" in out, out)
    code, out, t = reports(p)
    check("C1 generate-report exit 0", code == 0, out)
    data, manifest = contracts(t, "with fields")
    sentence = "Follows GFM 0.29: 1 known deviation"
    entry = data["conformance"]
    say("json conformance:", json.dumps(entry))
    check("C1 JSON report data", entry == [{"scope": "markdown", "name": "GFM", "version": "0.29",
          "url": "https://github.github.com/gfm/", "known_deviations": [
              {"id": rid, "title": "Nested lists", "text": NESTED}]}])
    m = manifest_scopes(manifest)["markdown"]
    say("manifest follows:", json.dumps(m["follows"]), json.dumps(m["known_deviations"]))
    check("C1 manifest data", m["follows"] == {"name": "GFM", "version": "0.29",
          "url": "https://github.github.com/gfm/"} and m["known_deviations"][0]["id"] == rid
          and m["known_deviations"][0]["title"] == "Nested lists"
          and m["known_deviations"][0]["text_html"] == NESTED)
    md = read(t / "r.md")
    say("markdown section:", standards_md(md).strip())
    check("C1 Markdown summary", "Follows [GFM](https://github.github.com/gfm/) 0.29: 1 known deviation" in md
          and f"- {rid} Nested lists: {NESTED}" in md)
    one = read(t / "one.html")
    sec = standards_one(one)
    say("one-page section:", plain(sec).strip())
    check("C1 one-page report", sentence in plain(sec) and rid in sec and "Nested lists" in sec and NESTED in sec)
    for kind in ("site", "ch"):
        files = pages(t / kind)
        area = area_page(files, "markdown")
        body = files[area]
        text = plain(body)
        check(f"C1 {kind} area page: sentence, id, title, text", all(x in text for x in (sentence, rid, "Nested lists", NESTED)), area)
        order = [text.find(x) for x in ("linked to code and tests", sentence, "Use cases")]
        check(f"C1 {kind} section sits between the facts and Use cases", -1 not in order and order == sorted(order), order)
        check(f"C1 {kind} hint", "Deviations written by the project; okfreq does not check conformance." in text)
        href = re.search(rf'<a class="id" href="([^"]+)">{re.escape(rid)}</a>', body)
        target = os.path.normpath(t / kind / Path(area).parent / href.group(1)) if href else None
        if target and os.path.isdir(target):
            target = os.path.join(target, "index.html")
        check(f"C1 {kind} id links to the requirement page", bool(target) and os.path.isfile(target), href and href.group(1))
        req = plain(read(Path(target)))
        check(f"C1 {kind} requirement page shows the deviation", "Known deviation from GFM 0.29" in req and NESTED in req)


# ------------------------------------------------------------------ C2
def c2():
    say("\n=== C2 several scopes")
    p = make("c2", scope_yaml("markdown", "MD", GFM, "Markdown")
             + scope_yaml("export", "EX", "{name: RFC 4180}", "Export")
             + scope_yaml("notes", "NT", "{name: YAML, version: '1.2'}", "Notes")
             + scope_yaml("quiet", "QT", "{name: SemVer, version: '2.0.0'}", "Quiet"))
    s = new(p, "strs", "Markdown rendering", "markdown")
    a = new(p, "swrs", "Ninth rule", "markdown", s)
    b = new(p, "swrs", "Tenth rule", "markdown", s)
    renamed = []
    for path, number in ((a, "9"), (b, "10")):
        old = ident(path)
        nid = old.rsplit("-", 1)[0] + "-" + number
        dest = path.with_name(path.name.replace(path.stem, nid))
        dest.write_text(read(path).replace(f"id: {old}", f"id: {nid}"), encoding="utf-8")
        path.unlink()
        renamed.append(dest)
    a, b = renamed
    dev(b, "TEXT-TEN differs.")
    dev(a, "TEXT-NINE differs.")
    e = new(p, "swrs", "Export rule", "export", s)
    dev(e, "TEXT-EXPORT differs.")
    n = new(p, "strs", "Notes need", "notes")
    dev(n, "TEXT-NOTES differs.")
    new(p, "swrs", "Quiet rule", "quiet", s)
    code, out = cli("validate", p)
    say("validate:", code, clean(out).strip()[-400:])
    code, out, t = reports(p)
    check("C2 generate-report exit 0", code == 0, out)
    data, manifest = contracts(t, "four standards")
    got = {x["scope"]: [d["text"].split()[0] for d in x["known_deviations"]] for x in data["conformance"]}
    say("json:", got)
    want = {"markdown": ["TEXT-NINE", "TEXT-TEN"], "export": ["TEXT-EXPORT"], "notes": ["TEXT-NOTES"], "quiet": []}
    check("C2 JSON: each scope its own, natural order, scope order", got == want and list(got) == list(want), got)
    say("json scopes with a coverage target:", sorted(data["scopes"]))
    check("C2 the StRS-only scope has no coverage target", "notes" not in data["scopes"], list(data["scopes"]))
    ms = manifest_scopes(manifest)
    mg = {k: [d["text"].split()[0] for d in v.get("known_deviations", [])] for k, v in ms.items() if "follows" in v}
    check("C2 manifest: each scope its own", mg == want, mg)
    sentences = {"markdown": "Follows GFM 0.29: 2 known deviations", "export": "Follows RFC 4180: 1 known deviation",
                 "notes": "Follows YAML 1.2: 1 known deviation", "quiet": "Follows SemVer 2.0.0: no known deviation"}
    md = standards_md(read(t / "r.md"))
    say("markdown section:\n" + md.strip())
    blocks = dict(zip(["Markdown", "Export", "Notes", "Quiet"], re.split(r"(?m)^### .*$", md)[1:]))
    one = standards_one(read(t / "one.html"))
    ob = dict(zip(["Markdown", "Export", "Notes", "Quiet"], re.split(r"<h3>.*?</h3>", one)[1:]))
    for scope, sentence in sentences.items():
        texts = set(want[scope])
        mdtext = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", blocks.get(scope.title(), "")).replace("\\", "")
        check(f"C2 {scope} Markdown", sentence in mdtext and set(re.findall(r"TEXT-\w+", mdtext)) == texts, mdtext)
        check(f"C2 {scope} one-page", sentence in plain(ob.get(scope.title(), "")) and set(re.findall(r"TEXT-\w+", ob.get(scope.title(), ""))) == texts)
        for kind in ("site", "ch"):
            files = pages(t / kind)
            body = files[area_page(files, scope)]
            check(f"C2 {scope} {kind} area page", sentence in plain(body) and set(re.findall(r"TEXT-\w+", body)) == texts, plain(body)[:300])
    check("C2 natural order in HTML", one.index("TEXT-NINE") < one.index("TEXT-TEN"))


# ------------------------------------------------------------------ C3
def c3():
    say("\n=== C3 optional parts")
    url = "https://example.org/s"
    p = make("c3", scope_yaml("a", "AA", "{name: ONLY}", "A")
             + scope_yaml("b", "BB", "{name: NV, version: '1.10'}", "B")
             + scope_yaml("c", "CC", "{name: NVU, version: '3', url: '%s'}" % url, "C"))
    s = new(p, "strs", "Need", "a")
    for k in "abc":
        dev(new(p, "swrs", f"Rule {k}", k, s), f"Deviation {k}.")
    code, out, t = reports(p)
    check("C3 generate-report exit 0", code == 0, out)
    data, manifest = contracts(t, "optional parts")
    ms = manifest_scopes(manifest)
    md = standards_md(read(t / "r.md"))
    one = standards_one(read(t / "one.html"))
    say("markdown section:\n" + md.strip())
    for scope, keys, line, linked in (
        ("a", {"name"}, "Follows ONLY: 1 known deviation", False),
        ("b", {"name", "version"}, "Follows NV 1.10: 1 known deviation", False),
        ("c", {"name", "version", "url"}, "Follows NVU 3: 1 known deviation", True),
    ):
        entry = next(x for x in data["conformance"] if x["scope"] == scope)
        check(f"C3 {scope} JSON keys {sorted(keys)}", set(entry) - {"scope", "known_deviations"} == keys, entry)
        check(f"C3 {scope} manifest keys", set(ms[scope]["follows"]) == keys, ms[scope]["follows"])
        name = line.split()[1].rstrip(":")
        check(f"C3 {scope} Markdown link={linked}", (f"Follows [{name}]({url})" in md) == linked and (line in md or linked), md)
        for kind in ("site", "ch"):
            files = pages(t / kind)
            body = files[area_page(files, scope)]
            heading = next(h for h in re.findall(r"<h2>.*?</h2>", body, re.S) if "Follows" in h)
            say(f"{scope} {kind} heading:", heading)
            check(f"C3 {scope} {kind}", plain(heading) == line and ("<a href" in heading) == linked and (not linked or f'href="{url}"' in heading))
        para = next(h for h in re.findall(r"<p>Follows.*?</p>", one, re.S) if name in plain(h))
        check(f"C3 {scope} one-page", plain(para) == line and ("<a href" in para) == linked, para)


# ------------------------------------------------------------------ C4
def normalise(text):
    text = re.sub(r"\d{4}-\d\d-\d\d[T ]\d\d:\d\d(:\d\d(\.\d+)?)?(Z|[+-]\d\d:\d\d)?", "<date>", text)
    return text.replace("\r\n", "\n")


def snapshot(project, src):
    result = {}
    for args in (["validate"], ["validate", "--json"], ["scope"]):
        code, out = cli(*args[:1], project, *args[1:], src=src)
        result["cli " + " ".join(args)] = f"exit {code}\n{out}"
    code, out, t = reports(project, "snap", src=src)
    result["cli generate-report"] = f"exit {code}\n{out}"
    for f in sorted(t.rglob("*")):
        if f.is_file():
            result[f.relative_to(t).as_posix()] = normalise(f.read_bytes().decode("utf-8", "replace"))
    return result


def compare(project, label):
    head = snapshot(project, "-")
    for name, src in (("011a1c0", BASE), ("5bfe42a", OLD)):
        base = snapshot(project, src)
        differ = sorted(k for k in set(head) | set(base) if k != "r.schema.json" and head.get(k) != base.get(k))
        say(f"{label} vs {name}: published JSON Schema differs (excluded by C4):", head.get("r.schema.json") != base.get("r.schema.json"))
        say(f"{label} vs {name}: {len(head)} outputs head, {len(base)} base, differing: {differ}")
        for k in differ[:6]:
            import difflib
            say("\n".join(list(difflib.unified_diff(base.get(k, "").splitlines(), head.get(k, "").splitlines(), "base", "head", lineterm="", n=0))[:12]))
        check(f"C4 {label}: identical to {name}", not differ, differ)
    say(f"{label} head exit lines:", [v.splitlines()[0] for k, v in head.items() if k.startswith("cli ")])


def c4():
    say("\n=== C4 neither field")
    p = make("c4", scope_yaml("markdown", "MD", None, "Markdown", "    description: The *Markdown* part.\n")
             + scope_yaml("export", "EX", None, "Export", "    apart: true\n"))
    s = new(p, "strs", "Markdown rendering", "markdown")
    new(p, "swrs", "Nested lists", "markdown", s)
    old = new(p, "swrs", "Old rule", "export", s)
    must("archive", ident(old), "--yes", "--path", p) if "--yes" in cli("archive", "--help")[1] else must("archive", ident(old), "--path", p)
    new(p, "swrs", "Draft rule", "export", s, lifecycle="draft")
    compare(p, "disposable bundle")
    data, manifest = contracts(V / "c4" / "snap", "without fields")
    check("C4 no conformance key, no follows key", "conformance" not in json.loads(read(V / "c4" / "snap" / "r.json")))
    compare(V / "b", "requirements/ of 011a1c0")


# ------------------------------------------------------------------ C5
def all_text(t):
    """Text of every report file; r.json without its verbatim copy of each requirement."""
    out = {f.relative_to(t).as_posix(): read(f) for f in t.rglob("*") if f.is_file() and f.suffix in (".html", ".md", ".json", ".js")}
    if "r.json" in out:
        data = json.loads(out["r.json"])
        data.pop("requirements")
        out["r.json"] = json.dumps(data)
    return out


def c5():
    say("\n=== C5 deviation without follows")
    p = make("c5", scope_yaml("markdown", "MD", None, "Markdown"))
    s = new(p, "strs", "Markdown rendering", "markdown")
    r = new(p, "swrs", "Nested lists", "markdown", s)
    dev(r, "SENTINEL deviation.")
    rid = ident(r)
    want = (f"W008 {r}: {rid} has a known_deviation, but its scope markdown follows no standard. "
            "Name the standard in scopes.markdown.follows of config.yml, or remove the field.")
    must("update-coverage", p)
    for args in (["validate"], ["validate", "--json"], ["lint"], ["lint", "--check"]):
        code, out = cli(args[0], p, *args[1:])
        say(f"$ okfreq {' '.join(args)} -> exit {code}\n{out.strip()}")
        if "--json" in args:
            data = json.loads(out)
            check("C5 validate --json: W008 under warnings, exit 0", code == 0 and any(x.replace("\\", "/") == want.replace("\\", "/") for x in map(str, data.get("warnings", []))), data)
        else:
            check(f"C5 {' '.join(args)}: exact W008, exit 0", code == 0 and want in out, out)
    code, out, t = reports(p)
    found = [k for k, v in all_text(t).items() if "SENTINEL" in v]
    say("files holding the deviation text:", found)
    check("C5 deviation in no report section", code == 0 and not found, found)
    config = p / "requirements" / "config.yml"
    config.write_text(read(config) + scope_yaml("Markdown", "MX", GFM, "Other"), encoding="utf-8")
    code, out = cli("validate", p)
    say(f"letter case -> exit {code}\n{out.strip()}")
    check("C5 letter case is named", code == 0 and want + " config.yml gives follows to Markdown: correct the letter case." in out, out)


# ------------------------------------------------------------------ C6
def c6():
    say("\n=== C6 retired requirements")
    p = make("c6", scope_yaml("markdown", "MD", GFM, "Markdown") + scope_yaml("plain", "PL", None, "Plain"))
    config = p / "requirements" / "config.yml"
    config.write_text(read(config).replace("  field: req_lifecycle\n", "  field: req_lifecycle\n  values: [draft, proposed, approved, deprecated, superseded, archived]\n"), encoding="utf-8")
    schema = p / "requirements" / "tiers" / "_schema" / "base.schema.yaml"
    text, n = re.subn(r"(?m)^(\s+)- superseded\n", lambda m: f"{m.group(1)}- superseded\n{m.group(1)}- archived\n", read(schema), count=1)
    text = text.replace("      superseded: deprecated\n", "      superseded: deprecated\n      archived: deprecated\n")
    say("schema enum and projection extended:", n)
    schema.write_text(text, encoding="utf-8")
    config.write_text(read(config).replace("derives_from: [StRS], approval_lock: false", "derives_from: [StRS], approval_lock: true"), encoding="utf-8")
    s = new(p, "strs", "Markdown rendering", "markdown")
    made = {}
    for scope, tag in (("markdown", "F"), ("plain", "N")):
        for state in ("deprecated", "superseded", "archived", "draft", "approved", "main"):
            life = "draft" if state == "draft" else "proposed"
            made[tag, state] = new(p, "swrs", f"{tag} {state}", scope, s, lifecycle=life)
            if state != "main":
                dev(made[tag, state], f"DEV-{tag}-{state.upper()} differs.")
    for tag in ("F", "N"):
        must("archive", ident(made[tag, "deprecated"]), "--yes", "--path", p)
        code, out = cli("supersede", ident(made[tag, "superseded"]), ident(made[tag, "main"]), "--yes", "--path", p)
        say("supersede:", code, out.strip()[:200])
        field(made[tag, "archived"], "req_lifecycle", "archived")
        field(made[tag, "approved"], "req_lifecycle", "approved")
        put(made[tag, "approved"], "approved_by: owner@example.org\napproved_at: '2026-09-01T09:00:00+00:00'")
    for (tag, state), path in made.items():
        if state != "main":
            say(tag, state, "->", re.search(r"(?m)^req_lifecycle: (.+)$", read(path)).group(1))
    must("update-coverage", p)
    code, out = cli("validate", p)
    say(f"validate -> exit {code}\n{out.strip()}")
    w = [line for line in out.splitlines() if "W008" in line]
    named = sorted(ident(made["N", st]) for st in ("draft", "approved"))
    check("C6 W008 for draft and approved only", len(w) == 2 and all(any(i + " has" in line for line in w) for i in named), w)
    code, out, t = reports(p)
    check("C6 generate-report exit 0", code == 0, out)
    data, manifest = contracts(t, "retired requirements")
    got = [d["text"].split()[0] for x in data["conformance"] for d in x["known_deviations"]]
    want = ["DEV-F-DRAFT", "DEV-F-APPROVED"]
    check("C6 JSON lists draft and approved only", sorted(got) == sorted(want), got)
    mg = [d["text"].split()[0] for x in manifest["scopes"] for d in x.get("known_deviations", [])]
    check("C6 manifest lists draft and approved only", sorted(mg) == sorted(want), mg)
    texts = all_text(t)
    found = sorted({(m, k) for k, v in texts.items() for m in re.findall(r"DEV-\w-(?:DEPRECATED|SUPERSEDED|ARCHIVED)", v)})
    say("retired texts found anywhere in the report files:", found)
    check("C6 retired deviation in no report file", not found, found)
    for label, section in (("Markdown", standards_md(read(t / "r.md"))), ("one-page", standards_one(read(t / "one.html")))):
        check(f"C6 {label} lists draft and approved", sorted(re.findall(r"DEV-\w-\w+", section)) == sorted(want) and "2 known deviations" in section, section)


# ------------------------------------------------------------------ C7
MSG = {
    "map": "config.yml: scopes.markdown.follows must be a mapping with a name, and optionally a version and a url",
    "name": "config.yml: scopes.markdown.follows.name must be a non-empty text",
    "version": "config.yml: scopes.markdown.follows.version must be a non-empty text; put it between quotes, as in '0.29'",
    "url": "config.yml: scopes.markdown.follows.url must be an http:// or https:// address",
}
OK_NAME, OK_V, OK_U = "name: GFM", "version: '0.29'", "url: 'https://example.org/gfm'"


def c7():
    say("\n=== C7 wrong values")
    cases = [("map", "GFM"), ("map", "[GFM]"), ("map", "true"),
             ("name", "{%s, %s}" % (OK_V, OK_U)), ("name", "{name: '', %s}" % OK_V), ("name", "{name: '   '}"),
             ("name", "{name: 42}"), ("name", "{name: null}"), ("name", "{name: 2005-10-01}"), ("name", "{}"),
             ("version", "{%s, version: 0.29}" % OK_NAME), ("version", "{%s, version: 2005-10-01}" % OK_NAME),
             ("version", "{%s, version: 1.10}" % OK_NAME), ("version", "{%s, version: ''}" % OK_NAME),
             ("version", "{%s, version: [1]}" % OK_NAME),
             ("url", "{%s, url: 'ftp://example.org'}" % OK_NAME), ("url", "{%s, url: 'javascript:alert(1)'}" % OK_NAME),
             ("url", "{%s, url: ''}" % OK_NAME), ("url", "{%s, url: 7}" % OK_NAME), ("url", "{%s, url: 'http://a b'}" % OK_NAME),
             ("url", "{%s, url: 2005-10-01}" % OK_NAME)]
    for number, (kind, follows) in enumerate(cases):
        scopes = scope_yaml("markdown", "MD", follows, "Markdown")
        empty = make("e", scopes)
        code, out = cli("validate", empty)
        check(f"C7 no requirement, follows {follows}: message and exit 1", code == 1 and MSG[kind] in out, f"{code} {out}")
        p = make("c7", scopes)
        s = new(p, "strs", "Need", "markdown")
        dev(new(p, "swrs", "Rule", "markdown", s), "SENTINEL deviation.")
        results = {args: cli(args, p) for args in ("validate", "lint", "scope")}
        for args in ("validate", "lint"):
            code, out = results[args]
            check(f"C7 {args} follows {follows}", code == 1 and MSG[kind] in out and "W008" not in out, f"{code} {out}")
        if number in (0, 3, 11, 15):
            say(f"[follows: {follows}] validate -> {results['validate'][0]}\n{results['validate'][1].strip()}")
        code, out, t = reports(p)
        clean_run = code == 0 and not any("Traceback" in o for _, o in results.values()) and "Traceback" not in out and results["scope"][0] == 0
        check(f"C7 scope and reports run, no traceback: {follows}", clean_run, out + results["scope"][1])
        data = json.loads(read(t / "r.json"))
        conf = data.get("conformance")
        if kind in ("map", "name"):
            check(f"C7 no standard: {follows}", conf is None and "Standards followed" not in read(t / "r.md") + read(t / "one.html")
                  and not any("SENTINEL" in v for v in all_text(t).values()), conf)
        else:
            check(f"C7 {kind} left out: {follows}", conf and kind not in conf[0] and conf[0]["name"] == "GFM", conf)
    for value in ('""', "null", "", '"   "', "42", "1.5", "true", "[a]", "{a: b}", "2005-10-01", "[2005-10-01]"):
        p = make("c7", scope_yaml("markdown", "MD", GFM, "Markdown"))
        s = new(p, "strs", "Need", "markdown")
        r = new(p, "swrs", "Rule", "markdown", s)
        put(r, f"known_deviation: {value}")
        results = {args: cli(args, p) for args in ("validate", "lint", "scope")}
        want = f"{r}: known_deviation must be a non-empty text"
        for args in ("validate", "lint"):
            code, out = results[args]
            check(f"C7 {args} known_deviation: {value!r}", code == 1 and want in out, f"{code} {out}")
        if value in ("null", "2005-10-01"):
            say(f"[known_deviation: {value}] validate -> {results['validate'][0]}\n{results['validate'][1].strip()}")
        code, out, t = reports(p)
        traced = "Traceback" in out or any("Traceback" in o for _, o in results.values())
        conf = json.loads(read(t / "r.json")).get("conformance") if code == 0 else None
        check(f"C7 reports run and treat known_deviation {value!r} as absent", code == 0 and not traced and conf and conf[0]["known_deviations"] == []
              and "Known deviation from" not in "".join(all_text(t).values()), f"{code} {out} {conf}")


# ------------------------------------------------------------------ C8
HOSTILE = "<script>alert(1)</script> [x](javascript:alert(1)) `code` *emphasis* a | b\nsecond line"


def c8():
    say("\n=== C8 safety")
    p = make("c8", scope_yaml("markdown", "MD", '{name: "<b>G*F*M", version: "<i>1|2", url: "https://example.org/a(b)"}', "Markdown"))
    s = new(p, "strs", "Need", "markdown")
    r = new(p, "swrs", "Rule <b>bold</b> *x*", "markdown", s)
    dev(r, HOSTILE)
    r2 = new(p, "swrs", "Second", "markdown", s)
    dev(r2, "Other.")
    code, out = cli("validate", p)
    say("validate:", code, out.strip()[-300:])
    code, out, t = reports(p)
    check("C8 generate-report exit 0", code == 0, out)
    data, manifest = contracts(t, "hostile text")
    one = read(t / "one.html")
    htmls = {"one-page": standards_one(one)}
    for kind in ("site", "ch"):
        files = pages(t / kind)
        htmls[f"{kind} area"] = files[area_page(files, "markdown")]
        htmls[f"{kind} requirement"] = files[page_of(files, ident(r))]
    htmls["manifest text_html"] = manifest_scopes(manifest)["markdown"]["known_deviations"][0]["text_html"]
    say("manifest text_html:", htmls["manifest text_html"])
    for label, body in htmls.items():
        bad = [x for x in ("<script>alert", 'href="javascript:', "<b>G*", "<b>G<", "<i>1", "<b>bold") if x in body]
        good = "<code>code</code>" in body and "<em>emphasis</em>" in body
        check(f"C8 {label}: no markup passes, code and emphasis converted", not bad and good, f"{bad} {good}")
    everything = [k for k, v in pages(t / "site").items() if "<script>alert" in v or 'href="javascript:' in v]
    check("C8 no site page holds raw script or javascript link", not everything and "<script>alert" not in one and 'href="javascript:' not in one, everything)
    md = standards_md(read(t / "r.md"))
    say("markdown section:\n" + md.strip())
    bullets = [line for line in md.splitlines() if line.startswith("- ")]
    check("C8 Markdown: one bullet per requirement", len(bullets) == 2 and "second line" in bullets[0] and "Other." in bullets[1], bullets)
    check("C8 Markdown: name, version and title escaped", r"\<b\>G\*F\*M" in md and r"\<i\>1\|2" in md and r"Rule \<b\>bold\</b\> \*x\*" in md)


# ------------------------------------------------------------------ C10
def c10():
    say("\n=== C10 old and new projects")
    p = make("c10", None, src=OLD)
    s = new(p, "strs", "Need", src=OLD)
    r = new(p, "swrs", "Old project rule", parent=s, src=OLD)
    schema = read(p / "requirements" / "tiers" / "_schema" / "base.schema.yaml")
    check("C10 the 0.21.0 schema does not know the field", "known_deviation" not in schema)
    say("0.21.0 source version line:", [l for l in (V / "o").parent.joinpath("o", "src").rglob("_version.py")][:1])
    config = p / "requirements" / "config.yml"
    config.write_text(read(config).replace(DEFAULT_SCOPE, "  default:\n    source_dirs: [src]\n    test_dirs: [tests]\n    follows: {name: GFM, version: '0.29'}\n"), encoding="utf-8")
    dev(r, "Old project deviation.")
    code, out = cli("validate", p)
    say(f"head validate on the 0.21.0 project -> {code}: {out.strip()}")
    check("C10 accepted, no finding", code == 0 and "0 errors, 0 warnings" in out, out)
    code, out, t = reports(p)
    check("C10 deviation shown", code == 0 and "Old project deviation." in standards_md(read(t / "r.md")), out)
    n = make("c10n")
    text = read(n / "requirements" / "tiers" / "_schema" / "base.schema.yaml")
    block = re.search(r"(?ms)^\s+known_deviation:\n.*?(?=^\s{2}\w+:\n)", text)
    say("head base.schema.yaml:\n" + (block.group(0).rstrip() if block else "(none)"))
    check("C10 a new project declares the field", block is not None)


# ------------------------------------------------------------------ C11
def c11():
    say("\n=== C11 approved requirement")
    p = make("c11", "  default:\n    source_dirs: [src]\n    test_dirs: [tests]\n    follows: {name: GFM, version: '0.29'}\n")
    s = new(p, "strs", "Need")
    new(p, "swrs", "Rule", parent=s)
    field(s, "req_lifecycle", "approved")
    put(s, "approved_by: owner@example.org\napproved_at: '2026-09-01T09:00:00+00:00'")
    must("update-coverage", p)
    code, out = cli("validate", p)
    say("before:", code, out.strip())

    def keys():
        return [l for l in read(s).splitlines() if re.match(r"(approved_by|approved_at|verified|status|req_lifecycle)\b", l) or l.startswith("  ")]

    before, body = keys(), read(s).split("\n---\n", 1)[1]
    dev(s, "Added after approval.")
    must("update-coverage", p)
    code, out = cli("validate", p)
    say("after:", code, out.strip())
    say("approval and generated lines before:", before, "after:", keys())
    check("C11 no finding", code == 0 and "0 errors, 0 warnings" in out, out)
    check("C11 approval and verified unchanged, body intact", keys() == before and read(s).split("\n---\n", 1)[1] == body)


if __name__ == "__main__":
    for fn in (c1, c2, c3, c4, c5, c6, c7, c8, c10, c11):
        if len(sys.argv) > 1 and fn.__name__ not in sys.argv[1:]:
            continue
        try:
            fn()
        except Exception as exc:  # report and go on
            import traceback

            say(traceback.format_exc())
            FAILS.append(f"{fn.__name__} crashed: {exc}")
    say("\nFAILS:", len(FAILS))
    for item in FAILS:
        say(" -", item)
