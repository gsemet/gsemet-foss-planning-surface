"""Write before-after.md: the same command on base (a1b286d) and head (2b14e9e)."""

import shutil
from pathlib import Path

from lib import HERE, changed, fresh, put, run, snap, tb

OUT = HERE.parent / "verifier" / "evidence" / "before-after.md"
OUT.parent.mkdir(parents=True, exist_ok=True)


def concept(title, extra=""):
    return f"---\ntype: Note\ntitle: {title}\ndescription: About {title}\n{extra}---\n\n# Body\n\nText.\n"


def latin1(data):
    return data + b"\ncaf\xe9\n"


def clean(text, work):
    for root in (str(work), work.as_posix(), str(HERE), HERE.as_posix()):
        text = text.replace(root, "<bundle>")
    return text.replace("\\", "/").rstrip()


def shown(out, err, work):
    if tb(out, err):
        last = [line for line in err.splitlines() if line.strip()][-1]
        return clean(f"Traceback (most recent call last):\n  [frames cut]\n{last}", work)
    parts = []
    if out.strip():
        parts.append("-- stdout\n" + clean(out, work))
    if err.strip():
        parts.append("-- stderr\n" + clean(err, work))
    return "\n".join(parts) or "(no output)"


def pair(title, what, source, edit, *argv):
    lines = [f"## {title}", "", what, "", f"Reproduce: {edit[0]}; then `{' '.join(argv)}`.", ""]
    for side, label in (("base", "Before (base a1b286d)"), ("head", "After (head 2b14e9e)")):
        work = fresh(f"ev-{side}", source)
        edit[1](work)
        before = snap(work)
        code, out, err = run(side, work, *argv)
        diff = changed(before, snap(work))
        lines += [f"{label}: exit {code}, files written: {', '.join(diff) or 'none'}", "",
                  "```", shown(out, err, work), "```", ""]
        shutil.rmtree(work)
    return lines


small = HERE / "b" / "ev-src"
if small.exists():
    shutil.rmtree(small)
put(small / "kb/index.md", "---\nokf_version: \"0.3\"\n---\n\n# Index\n")
put(small / "kb/broken.md", concept("Broken"))
put(small / "kb/good.md", concept("Good"))


def bad_latin1(work):
    path = work / "kb/broken.md"
    path.write_bytes(latin1(path.read_bytes()))


def bad_date(work):
    put(work / "kb/broken.md", concept("Broken", "when: 2026-13-45\n"))


def bad_kb(work):
    path = work / "kb/concepts/broken.md"
    path.write_bytes(latin1(path.read_bytes()))


def append(relative, data):
    def edit(work):
        path = work / relative
        path.write_bytes(path.read_bytes() + data)
    return edit


req = HERE / "seed-req"
reqroot = req / "proj/.agents/requirements"
swrs = sorted(p for p in (reqroot / "tiers").rglob("*-*.md") if "SWRS" in p.stem.upper())
beta, gamma = swrs[0], swrs[1]
log = "proj/.agents/requirements/tiers/log.md"
schema = "proj/.agents/requirements/tiers/_schema/swrs.schema.yaml"

LATIN = "append the bytes `\\ncaf\\xe9\\n` to"
doc = ["# Before and after, CR-137", "",
       "Before: base `a1b286d`. After: head `2b14e9edf0cc5e1bb4b04f8e9ddb1e55261c15b2`.",
       "The change is in text output of the CLIs, so the pairs are text, not screenshots.",
       "The bundles are disposable ones written by the verifier; `<bundle>` stands for their folder.", ""]
doc += pair("1. validate, concept not UTF-8", "A traceback becomes one E1 that names the file.",
            small, (f"{LATIN} `kb/broken.md`", bad_latin1), "okf-schema", "validate", "--path", "kb")
doc += pair("2. validate, impossible date", "Same for `when: 2026-13-45`.",
            small, ("set `when: 2026-13-45` in `kb/broken.md`", bad_date),
            "okf-schema", "validate", "--path", "kb")
doc += pair("3. list, concept not UTF-8", "The file was left out in silence; it is now listed, with an E1.",
            small, (f"{LATIN} `kb/broken.md`", bad_latin1), "okf-schema", "list", "--path", "kb")
doc += pair("4. okfkb get on the unreadable file", "A wrong `No node matches id` becomes the E1.",
            HERE / "seed", (f"{LATIN} `kb/concepts/broken.md`", bad_kb),
            "okfkb", "get", "concepts/broken", "kb")
doc += pair("5. okfreq validate, requirement not UTF-8", "A traceback becomes one `Error:` line.",
            req, (f"{LATIN} a requirement document", append(beta.relative_to(req), b"\ncaf\xe9\n")),
            "okfreq", "validate", "proj")
doc += pair("6. okfreq retire, log.md not UTF-8",
            "Before, the requirement was deleted and config.yml written, then a traceback. "
            "After, nothing is written.",
            req, (f"{LATIN} `tiers/log.md`", append(log, b"\ncaf\xe9\n")),
            "okfreq", "retire", gamma.stem, "--path", "proj", "--yes")
doc += pair("7. okfreq validate, type schema not UTF-8", "A traceback becomes the W17 cause.",
            req, (f"{LATIN.replace(chr(92) + 'ncaf', chr(92) + 'n# caf')} `tiers/_schema/swrs.schema.yaml`",
                  append(schema, b"\n# caf\xe9\n")),
            "okfreq", "validate", "proj")

text = "\n".join(doc) + "\n"
assert Path.home().name.lower() not in text.lower(), "home folder leaked"
OUT.write_text(text, encoding="utf-8")
shutil.rmtree(small)
print(text)
