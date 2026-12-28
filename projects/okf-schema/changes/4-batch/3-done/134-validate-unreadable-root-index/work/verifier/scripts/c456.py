"""C4 (W26), C5 (W27), C6 (W28)."""

import re

from lib import ROOT, Log, bundle, codes, concept, make

LOGLOG = "# Log\n\n## 2026-07-06\n\n- entry\n"
FM = 'type: Concept\ntitle: A\ndescription: A concept.\ngenerated: {by: "human:v", at: "2026-12-01T00:00:00Z"}'
BODY = "\n\n# A\n\nText.\n"


def lines_of(out, code):
    return [line for line in out.split("\n") if f"[{code}]" in line]


def both(log, case, files):
    out = {}
    for side in ("base", "head"):
        root = make(side, case, files)
        out[side] = log.cmd(side, root, "okf-schema", "validate", "--path", "kb")
    return out["head"]


log = Log("C4.txt")
log("# C4: a frontmatter line that is not exactly ---")
md = ("okf-schema", "validate-md", "--schemas-dir", "kb/_schema", "--input", "kb/a.md")
# name, file, text, [(line, verb)], other codes expected
closing = f"---\n{FM}\n----{BODY}"
CASES = [
    ("close-4dash", "a.md", closing, [(6, "closes")], []),
    ("close-space", "a.md", f"---\n{FM}\n--- {BODY}", [(6, "closes")], []),
    ("open-space", "a.md", f"--- \n{FM}\n---{BODY}", [(1, "opens")], []),
    ("open-4dash", "a.md", f"----\n{FM}\n---{BODY}", [(1, "opens")], ["E1"]),  # E1 as at base: an opening ---- is read as before
    ("open-text-tab", "a.md", f"---text\n{FM}\n---\t{BODY}", [(1, "opens"), (6, "closes")], None),
    ("both-4dash", "a.md", f"----\n{FM}\n----{BODY}", [(1, "opens"), (6, "closes")], None),
    ("type-below", "a.md", f"---\ntitle: A\n----\ntype: Concept\n---{BODY}", [(3, "closes")], ["W19"]),
    ("with-E1", "a.md", f"---\ntype: [oops\n----{BODY}", [(3, "closes")], ["E1"]),
    ("root-index", "index.md", '---\nokf_version: "0.3"\n----\n\n# Contents\n\n- [A](a.md)\n', [(3, "closes")], []),
    ("root-index-open", "index.md", '--- \nokf_version: "0.3"\n---\n\n# Contents\n\n- [A](a.md)\n', [(1, "opens")], []),
]
for name, rel, text, expected, other in CASES:
    log(f"\n## {name}: {rel} = {text.split(chr(10) + '# ')[0]!r}")
    files = bundle(**{rel: text})
    code, out = both(log, f"c4-{name}", files)
    got = []
    for line in lines_of(out, "W26"):
        m = re.search(r"line (\d+) is '(.*)' and (opens|closes)", line)
        got.append((int(m.group(1)), m.group(3)))
        log.check(m.group(2) == text.split("\n")[int(m.group(1)) - 1], f"{name}: quoted line {m.group(2)!r} is the file's line")
        log.check(("Everything below it" in line) == (m.group(3) == "closes"), f"{name}: closing-line sentence only on closes")
        log.check("write '---' alone on that line" in line and rel in line, f"{name}: names the file and the fix")
    log.check(sorted(got) == expected, f"{name}: W26 at {expected} (got {sorted(got)})")
    if other is not None:
        rest = sorted(set(codes(out)) - {"W26"})
        log.check(rest == sorted(other), f"{name}: other codes {other} (got {rest})")
    if rel == "a.md":
        root = make("head", f"c4-md-{name}", files)
        c, o = log.cmd("head", root, *md)
        log.check(codes(o).count("W26") == len(expected), f"{name}: validate-md gives {len(expected)} W26 ({codes(o)})")
        if not other or "E1" not in other:
            sc, _ = log.cmd("head", root, *md, "--strict")
            want = 1 if "E1" in codes(o) else 0
            log.check(c == want and sc == 1, f"{name}: validate-md exit {want} / strict 1 (got {c}/{sc})")

log("\n## CRLF with exact --- lines")
crlf = {k: v.replace("\n", "\r\n") for k, v in bundle(**{"log.md": LOGLOG}).items()}
code, out = both(log, "c4-crlf", crlf)
log.check(codes(out) == [], f"CRLF: no finding ({codes(out)})")
log("\n## CRLF with a ---- closing line")
crlf = {k: v.replace("\n", "\r\n") for k, v in bundle(**{"a.md": closing}).items()}
code, out = both(log, "c4-crlf4", crlf)
log.check(codes(out) == ["W26"] and "is '----' and closes" in out, f"CRLF ----: one W26, no stray carriage return ({codes(out)})")

log("\n## a long line is cut at 40 characters")
code, out = both(log, "c4-long", bundle(**{"a.md": f"---\n{FM}\n---{'x' * 80}{BODY}"}))
m = re.search(r"is '(.*)' and closes", out)
log.check(bool(m) and len(m.group(1)) <= 40, f"long line: quoted {len(m.group(1)) if m else None} characters")
log("\n## trailing spaces are kept in the quoted line")
code, out = both(log, "c4-trail", bundle(**{"a.md": f"---\n{FM}\n---   {BODY}"}))
log.check("is '---   ' and closes" in out, "trailing spaces kept")

log("\n## nested index.md and log.md with a ---- frontmatter keep E3 alone")
files = bundle(
    **{
        "sub/index.md": "---\ntitle: S\n----\n\n# Contents\n\n- [C](c.md)\n",
        "sub/c.md": concept("C"),
        "log.md": "---\ntitle: L\n----\n\n" + LOGLOG,
    }
)
code, out = both(log, "c4-reserved", files)
log.check(codes(out) == ["E3", "E3"], f"reserved: E3 twice and nothing else ({codes(out)})")

log("\n## a .md file that is not a concept: W19 alone when lines are exact")
code, out = both(log, "c4-annex", bundle(**{"note.md": "# Note\n\nText.\n"}))
log.check(codes(out) == ["W19"], f"annex: W19 alone ({codes(out)})")

log("\n## lint: trailing space may go, ---- stays")
root = make("head", "c4-lint", bundle(**{"a.md": f"---\n{FM}\n--- {BODY}", "b.md": closing}))
log.cmd("head", root, "okf-schema", "lint", "--path", "kb")
a = (root / "kb" / "a.md").read_text(encoding="utf-8")
b = (root / "kb" / "b.md").read_text(encoding="utf-8")
log(f"a.md after lint: {a.split(chr(10) + '# ')[0]!r}\nb.md after lint: {b.split(chr(10) + '# ')[0]!r}")
log.check("\n----\n" in b, "lint keeps the ---- line")
log.close()

# ---------------------------------------------------------------- C5
log = Log("C5.txt")
log("# C5: an index.md with no section of links")
ROOTFM = '---\nokf_version: "0.3"\n---\n'
GOOD_ROOT = ROOT + "- [sub](sub/)\n"
INDEX_CASES = {
    "empty": ("", True),
    "prose": ("Some words about this folder.\n", True),
    "list-no-heading": ("- [C](c.md)\n", True),
    "heading-no-link": ("# Contents\n\nwords\n", True),
    "link-above-heading": ("- [C](c.md)\n\n# Contents\n", True),
    "link-in-fence": ("# Contents\n\n```\n- [C](c.md)\n```\n", True),
    "link-in-comment": ("# Contents\n\n<!--\n- [C](c.md)\n-->\n", True),
    "heading-in-fence": ("```\n# Contents\n```\n\n- [C](c.md)\n", True),
    "heading-in-comment": ("<!-- # Contents -->\n\n- [C](c.md)\n", True),
    "link-in-code-span": ("# Contents\n\n- `[C](c.md)`\n", True),
    "image-only": ("# Contents\n\n![C](c.md)\n", True),
    "inline": ("# Contents\n\n- [C](c.md)\n", False),
    "h6": ("###### Contents\n\n- [C](c.md)\n", False),
    "setext-equals": ("Contents\n===\n\n- [C](c.md)\n", False),
    "setext-dash": ("Contents\n---\n\n- [C](c.md)\n", False),
    "reference": ("# Contents\n\n- [C][c]\n\n[c]: c.md\n", False),
    "shortcut-reference": ("# Contents\n\n- [C]\n\n[C]: c.md\n", False),
    "autolink": ("# Contents\n\n- <https://example.org/c>\n", False),
    "html-anchor": ('# Contents\n\n<a href="c.md">C</a>\n', False),
    "deep-below": ("# A\n\n## B\n\nwords\n\n### C\n\n- [C](c.md)\n", False),
}


def w27_files(out):
    return sorted(re.findall(r"\[W27\] File '([^']*)'", out))


for where in ("root", "sub"):
    for name, (body, warned) in INDEX_CASES.items():
        log(f"\n## {where}/{name}: body = {body!r}")
        if where == "root":
            files = bundle(**{"index.md": ROOTFM + "\n" + body, "c.md": concept("C")})
            target = "kb\\index.md"
        else:
            files = bundle(**{"index.md": GOOD_ROOT, "sub/index.md": body, "sub/c.md": concept("C")})
            target = "kb\\sub\\index.md"
        if name in ("empty", "prose", "list-no-heading", "inline"):
            code, out = both(log, f"c5-{where}-{name}", files)
        else:
            root = make("head", f"c5-{where}-{name}", files)
            code, out = log.cmd("head", root, "okf-schema", "validate", "--path", "kb")
        expected = [target] if warned else []
        log.check(w27_files(out) == expected, f"{where}/{name}: W27 {'given' if warned else 'not given'} ({w27_files(out)})")

log("\n## folders with no concept at any depth")
files = bundle(
    **{
        "index.md": GOOD_ROOT,
        "sub/index.md": "",
        "sub/note.md": "# Note\n",
        "sub/log.md": LOGLOG,
        "sub/inner/index.md": "prose\n",
    }
)
code, out = both(log, "c5-noconcept", files)
log.check(w27_files(out) == [], f"no concept below: no W27 ({w27_files(out)})")
log("\n## root index of a bundle with no concept")
code, out = both(log, "c5-empty-bundle", {"index.md": ROOTFM, "_schema/Concept.schema.yaml": "type: object\n"})
log.check(w27_files(out) == [], f"empty bundle: no W27 ({w27_files(out)})")
log("\n## a concept only deep below counts")
files = bundle(**{"index.md": GOOD_ROOT, "sub/index.md": "", "sub/x/y/c.md": concept("C")})
code, out = both(log, "c5-deep", files)
log.check(w27_files(out) == ["kb\\sub\\index.md"], f"deep concept: W27 on sub index ({w27_files(out)})")

log("\n## okf-schema index on an index of prose keeps the warning; a heading above the list ends it")
root = make("head", "c5-index", bundle(**{"index.md": ROOTFM + "\nProse only.\n"}))
_, out = log.cmd("head", root, "okf-schema", "index", "--path", "kb")
_, out = log.cmd("head", root, "okf-schema", "validate", "--path", "kb")
path = root / "kb" / "index.md"
text = path.read_text(encoding="utf-8")
log(f"index.md after index:\n{text}")
log.check(w27_files(out) == ["kb\\index.md"], "after index on prose: W27 stays")
path.write_bytes(text.replace("<!-- okf:index:start -->", "# Contents\n\n<!-- okf:index:start -->").encode("utf-8"))
log(f"index.md with a heading added:\n{path.read_text(encoding='utf-8')}")
_, out = log.cmd("head", root, "okf-schema", "validate", "--path", "kb")
log.check(w27_files(out) == [], "heading added above the list: W27 ends")

log("\n## a new concept in a fresh bundle warns until the index is generated")
root = make("head", "c5-fresh", {"x": "x"}, name="pad")
log.cmd("head", root, "okf-schema", "init", "nb")
log.cmd("head", root, "okf-schema", "new", "--help")
(root / "nb" / "bundle" / "c.md").write_text(concept("C"), encoding="utf-8")
_, out = log.cmd("head", root, "okf-schema", "validate", "--path", "nb/bundle")
log.check("W27" in codes(out), "fresh bundle with a concept: W27 before index")
log.cmd("head", root, "okf-schema", "index", "--path", "nb/bundle")
_, out = log.cmd("head", root, "okf-schema", "validate", "--path", "nb/bundle")
log.check("W27" not in codes(out), f"after index: no W27 ({codes(out)})")
log((root / "nb" / "bundle" / "index.md").read_text(encoding="utf-8"))
log.close()

# ---------------------------------------------------------------- C6
log = Log("C6.txt")
log("# C6: a log.md with entries and no date heading")
LOG_CASES = {
    "prose": ("We changed things.\n", ["W28"]),
    "title-prose": ("# Log\n\n- added a\n", ["W28"]),
    "h1-july": ("# July 6\n\n- added a\n", ["W28"]),
    "h3-july": ("### July 6\n\n- added a\n", ["W28"]),
    "impossible-date-h3": ("### 2026-13-45\n\n- added a\n", ["W28"]),
    "date-in-fence": ("- x\n\n```\n## 2026-07-06\n```\n", ["W28"]),
    "date-in-comment": ("<!--\n### 2026-07-06\n-->\n- x\n", ["W28"]),
    "date-plain-text": ("2026-07-06\n\n- x\n", ["W28"]),
    "empty": ("", []),
    "title-alone": ("# Log\n", []),
    "title-rule": ("# Log\n\n---\n", []),
    "h3-date": ("### 2026-07-06\n\n- added a\n", []),
    "h1-date": ("# 2026-07-06\n\n- added a\n", []),
    "indented-date": ("   ### 2026-07-06\n\n- added a\n", []),
    "setext-dash-date": ("2026-07-06\n---\n\n- added a\n", []),
    "setext-equals-date": ("2026-07-06\n===\n\n- added a\n", []),
    "closed-atx-date": ("### 2026-07-06 ###\n\n- added a\n", []),
    "good": (LOGLOG, []),
    "h2-july": ("## July 6\n\n- added a\n", ["W5"]),
}
for name, (text, expected) in LOG_CASES.items():
    log(f"\n## {name}: log.md = {text!r}")
    files = bundle(**{"log.md": text})
    if name in ("prose", "h1-july", "h3-july", "empty", "title-alone", "h3-date", "setext-dash-date", "h2-july"):
        code, out = both(log, f"c6-{name}", files)
    else:
        root = make("head", f"c6-{name}", files)
        code, out = log.cmd("head", root, "okf-schema", "validate", "--path", "kb")
    log.check(codes(out) == expected, f"{name}: codes {expected} (got {codes(out)})")
log("\n## a nested log.md is read too")
code, out = both(log, "c6-nested", bundle(**{"sub/log.md": "- x\n"}))
log.check(codes(out) == ["W4", "W28"] and "sub\\log.md" in out, f"nested log with no index: W4 as before, and W28 ({codes(out)})")
log.close()
