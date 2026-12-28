"""Verifier, second pass of CR-138: redirected output with no PYTHON* variable, base / 927125b / head.

``base`` (43f2217) and ``prev`` (927125b) are ``git archive`` copies of ``src`` under the scratch
folder, run by the head venv through PYTHONPATH. Stdout and stderr go to files, as with ``> file``.
"""

from __future__ import annotations

import io
import os
import shutil
import subprocess
import sys
import tarfile

from probe_okfkb import CR, HEAD, SCRATCH, SCRIPTS, c_superseded, concept, delta, put, snap, updated_template

REVS = {"base": "43f221779cc28768155541f95b814434650b59ca", "prev": "927125bc0942b24db3d63480ca5ee149d7600890"}
ARROW, CJK = "\u2192", "\u7f13\u5b58"
EVIDENCE = CR / "work/verifier/evidence"
report: list[str] = []


def say(line: str = "") -> None:
    report.append(line)


def env(rev: str, utf8: bool = False) -> dict[str, str]:
    e = {k: v for k, v in os.environ.items() if not k.upper().startswith("PYTHON")}
    if rev != "head":
        e["PYTHONPATH"] = str(SCRATCH / rev / "src")
    if utf8:
        e["PYTHONIOENCODING"] = "utf-8"
    return e


def run(rev: str, tool: str, *args: str, cwd=SCRATCH, utf8: bool = False):
    """Run the real executable with stdout and stderr redirected to files."""
    out, err = SCRATCH / "stdout.txt", SCRATCH / "stderr.txt"
    with out.open("wb") as o, err.open("wb") as x:
        code = subprocess.run([str(SCRIPTS / f"{tool}.exe"), *args], env=env(rev, utf8), stdout=o, stderr=x, cwd=str(cwd)).returncode
    return code, out.read_bytes(), err.read_bytes()


def encoding(data: bytes) -> str:
    if data.isascii():
        return "ascii"
    try:
        data.decode("utf-8")
        return "utf-8"
    except UnicodeDecodeError:
        return "not-utf-8"


def crash(err: bytes) -> str:
    lines = err.decode("utf-8", "replace").splitlines()
    return next((x[:90] for x in reversed(lines) if x.startswith("UnicodeEncodeError")), "")


# --- templates ---------------------------------------------------------------
def settled(title: str):
    def build(kb):
        updated_template(kb)
        put(kb, "concepts/arrow.md", concept(title))
        assert run("base", "okfkb", "update", str(kb), utf8=True)[0] == 0
        (kb / "concepts/index.md").unlink()

    return build


def superseded_cjk(kb):
    updated_template(kb)
    old = "status: deprecated\nsuperseded_by: /concepts/\u65b0.md\n"
    put(kb, "concepts/\u65b0.md", concept(f"New {CJK}"))
    put(kb, "concepts/\u65e7.md", concept(f"Old {ARROW}", extra=old))
    put(kb, "concepts/src.md", concept("Source", f"See [{CJK} {ARROW}](\u65e7.md)."))


def cjk_folder(kb):
    updated_template(kb)
    put(kb, "concepts/\u30ad\u30e3/leaf.md", concept("Leaf"))


CASES = {
    "arrow_title": settled(f"Cache {ARROW} store"),
    "cjk_title": settled(CJK),
    "cjk_folder": cjk_folder,
    "superseded": c_superseded,
    "superseded_cjk": superseded_cjk,
}
OPTIONS = (("--check",), ("--diff",), ("--check", "--diff"), ("--check", "--no-links"), ("--diff", "--no-links"))


def fresh(template, name: str):
    work = SCRATCH / "w" / name / "kb"
    shutil.rmtree(work, ignore_errors=True)
    shutil.copytree(template, work)
    return work


def main() -> None:
    shutil.rmtree(SCRATCH, ignore_errors=True)
    SCRATCH.mkdir(parents=True)
    for rev, sha in REVS.items():
        blob = subprocess.run(["git", "-C", str(HEAD), "archive", sha, "src"], capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
            tar.extractall(SCRATCH / rev, filter="data")
    for rev in ("base", "prev", "head"):
        p = subprocess.run([str(SCRIPTS / "python.exe"), "-B", "-c", "import okf_schema,sys;print(okf_schema.__file__);print(sys.stdout.encoding)"], env=env(rev), capture_output=True, cwd=str(SCRATCH), text=True)
        say(f"# {rev}: {p.stdout.split()}")
    say(f"# PYTHON* variables of a head run: {sorted(k for k in env('head') if k.startswith('PYTHON'))}")

    templates = {}
    for name, build in CASES.items():
        templates[name] = SCRATCH / "t" / name / "kb"
        templates[name].parent.mkdir(parents=True)
        build(templates[name])

    say("\n## dry runs, redirected")
    for name, template in templates.items():
        for tool, pre in (("okfkb", ()), ("okf-schema", ("kb",))):
            for options in OPTIONS:
                for rev in ("base", "prev", "head"):
                    work = fresh(template, name)
                    before = snap(work)
                    code, out, err = run(rev, tool, *pre, "update", str(work), *options)
                    writes = delta(before, snap(work))
                    extra = ""
                    if rev == "head":
                        ucode, uout, uerr = run(rev, tool, *pre, "update", str(work), *options, utf8=True)
                        text = out.decode("utf-8", "replace")
                        extra = (
                            f" same-as-utf8-terminal={(code, out, err) == (ucode, uout, uerr)}"
                            f" arrow={ARROW in text} cjk={any(ord(c) > 0x3000 for c in text)}"
                            f" would-index={text.count('Would index:')} hunks={text.count(chr(10) + '@@ ')}"
                        )
                    say(f"{name} {rev} {' '.join((tool, *pre))} update {' '.join(options)}: exit={code} writes={len(writes)} out={encoding(out)} {crash(err)}{extra}")

    say("\n## real update, then --check, redirected")
    for name, template in templates.items():
        results = {}
        for rev in ("base", "prev", "head"):
            work = fresh(template, name)
            code, out, err = run(rev, "okfkb", "update", str(work))
            files = snap(work, times=False)
            again, aout, aerr = run(rev, "okfkb", "update", str(work), "--check")
            results[rev] = (code, out, files)
            say(f"{name} {rev}: update exit={code} out={encoding(out)} {crash(err)} | --check after: exit={again} {crash(aerr)}")
        say(f"{name}: head files equal to base={results['head'][2] == results['base'][2]}")

    # okf-schema is unchanged by the shared helper; okfkb on text that cp1252 holds.
    say("\n## okf-schema, bytes prev (927125b) against head")
    mixed = SCRATCH / "t" / "mixed" / "kb"
    mixed.parent.mkdir(parents=True)
    superseded_cjk(mixed)
    put(mixed, "concepts/bad.md", f"---\ntype: Concept\ntitle: [{CJK} {ARROW}\n---\n\n[gone](\u65e0.md)\n")
    commands = [
        ("--help",), ("--version",), ("lint", "--help"), ("kb", "--help"), ("kb", "update", "--help"),
        ("validate", "--path", "{kb}"), ("validate",), ("lint", "--check", "{kb}"), ("lint", "--diff", "{kb}"),
        ("index", "--path", "{kb}"), ("kb", "validate", "{kb}"), ("kb", "get", "concepts/\u65b0.md", "{kb}"),
        ("kb", "search", CJK, "{kb}"), ("kb", "update", "{kb}", "--diff"), ("kb", "update", "{kb}"),
        ("no-such-command-" + ARROW,),
    ]
    for command in commands:
        results = {}
        for rev in ("prev", "head"):
            work = fresh(mixed, "mixed")
            results[rev] = (*run(rev, "okf-schema", *[a.format(kb=work) for a in command], cwd=work), snap(work, times=False))
        code, out, err, _ = results["head"]
        say(f"okf-schema {' '.join(command)}: identical={results['prev'] == results['head']} exit={code} out={encoding(out)} err={encoding(err)} {crash(err)}")

    say("\n## okfkb on text that cp1252 holds (e acute, em dash), redirected")
    latin = SCRATCH / "t" / "latin" / "kb"
    latin.parent.mkdir(parents=True)
    updated_template(latin)
    put(latin, "concepts/e.md", concept("Caf\u00e9 \u2014 bar"))
    for args in (("update", "{kb}", "--diff"), ("get", "concepts/e.md", "{kb}"), ("update", "{kb}", "--check")):
        results = {}
        for rev in ("base", "head"):
            work = fresh(latin, "latin")
            results[rev] = run(rev, "okfkb", *[a.format(kb=work) for a in args], cwd=work)
        b, h = results["base"], results["head"]
        say(
            f"okfkb {' '.join(args)}: exit base={b[0]} head={h[0]} out base={encoding(b[1])} head={encoding(h[1])}"
            f" same-text={b[1].decode('cp1252', 'replace') == h[1].decode('utf-8', 'replace')}"
        )

    # Strict error handling after reconfigure: a name holding a lone surrogate (NTFS allows it).
    say("\n## lone surrogate in a file name or a YAML value")
    for label, build in (
        ("surrogate_file", lambda kb: put(kb, "concepts/bad\udc80.md", "---\ntype: Concept\ntitle: [x\n---\n")),
        ("surrogate_title", lambda kb: put(kb, "concepts/s.md", '---\ntype: Concept\ntitle: "a\\uDC80"\ndescription: d\n---\n\n# s\n')),
    ):
        template = SCRATCH / "t" / label / "kb"
        template.parent.mkdir(parents=True)
        updated_template(template)
        build(template)
        for command in (("update", "{kb}", "--check"), ("validate", "{kb}")):
            for tool, pre in (("okfkb", ()), ("okf-schema", ("kb",))):
                for rev in ("base", "prev", "head"):
                    work = fresh(template, label)
                    code, out, err = run(rev, tool, *pre, *[a.format(kb=work) for a in command])
                    say(f"{label} {rev} {' '.join((tool, *pre))} {command[0]} {' '.join(command[2:])}: exit={code} {crash(err)}")

    say("\n## okfreq: base.schema.yaml that is there, or not")
    for label, content in (("absent", None), ("empty", b""), ("comment_only", b"# nothing\n"), ("blank", b"  \n\n"), ("marker_only", b"---\n"), ("list", b"- a\n"), ("scalar", b"word\n"), ("empty_mapping", b"{}\n")):
        for rev in ("base", "head"):
            project = SCRATCH / "r" / label / "p"
            shutil.rmtree(project, ignore_errors=True)
            shutil.copytree(HEAD / "examples/okfreq-examples", project, ignore=shutil.ignore_patterns("__pycache__"))
            schema = project / "requirements/tiers/_schema/base.schema.yaml"
            schema.unlink()
            if content is not None:
                schema.write_bytes(content)
            code, out, err = run(rev, "okfreq", "validate", str(project / "requirements"), utf8=True)
            line = next((x for x in (out + err).decode("utf-8", "replace").splitlines() if "missing requirement schema" in x), "(no such line)")
            say(f"{label} {rev}: exit={code} line={'yes' if 'missing' in line else 'no'} W17={'W17' in line}")

    text = "\n".join(report) + "\n"
    (EVIDENCE / "delta-58d483c.txt").write_text(text, encoding="utf-8")
    shutil.rmtree(SCRATCH, ignore_errors=True)
    sys.stdout.reconfigure(encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
