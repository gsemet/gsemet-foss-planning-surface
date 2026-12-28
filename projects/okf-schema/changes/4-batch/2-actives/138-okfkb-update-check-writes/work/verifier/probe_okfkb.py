"""Verifier probe of CR-138: the real CLI on disposable knowledge bases.

Run with the head worktree's venv python. ``base`` runs the same entrypoints with
PYTHONPATH on the sources of 43f2217.
"""

from __future__ import annotations

import difflib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HEAD = Path("C:/Users/gaeta/Projets/okf-schema.worktrees/batch-05-CR-138")
CR = Path(
    "C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/okf-schema/changes/4-batch/"
    "2-actives/138-okfkb-update-check-writes"
)
SCRATCH = CR / "work/scratch/verifier"
BASE_SRC = SCRATCH / "base/src"
SCRIPTS = HEAD / ".venv/Scripts"


def env(rev: str) -> dict[str, str]:
    e = {k: v for k, v in os.environ.items() if k not in ("PYTHONUTF8", "PYTHONIOENCODING", "PYTHONPATH")}
    e["PYTHONDONTWRITEBYTECODE"] = "1"
    if rev == "base":
        e["PYTHONPATH"] = str(BASE_SRC)
    return e


def run(rev: str, tool: str, *args: str):
    p = subprocess.run(
        [str(SCRIPTS / f"{tool}.exe"), *args], env=env(rev), capture_output=True, cwd=str(SCRATCH)
    )
    dec = lambda b: b.decode("utf-8", "replace").replace("\r\n", "\n")
    return p.returncode, dec(p.stdout), dec(p.stderr)


def snap(root: Path, times: bool = True) -> dict:
    out = {}
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_file():
            out[rel] = (p.read_bytes(), p.stat().st_mtime_ns if times else 0)
        else:
            out[rel] = None
    return out


def delta(a: dict, b: dict) -> list[str]:
    return sorted(
        [f"+{k}" for k in b.keys() - a.keys()]
        + [f"-{k}" for k in a.keys() - b.keys()]
        + [f"~{k}" for k in a.keys() & b.keys() if a[k] != b[k]]
    )


def put(kb: Path, rel: str, data) -> None:
    p = kb / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data.encode("utf-8") if isinstance(data, str) else data)


def concept(title: str, body: str = "", extra: str = "", desc: bool = True) -> str:
    d = f"description: About {title}.\n" if desc else ""
    return f"---\ntype: Concept\ntitle: {title}\n{d}{extra}---\n\n# {title}\n\n{body}\n"


# --- templates -------------------------------------------------------------


def fresh_template(kb: Path) -> None:
    for args in (("init", str(kb)), ("new-finding", str(kb), "--title", "First finding")):
        code, out, err = run("base", "okfkb", *args)
        assert code == 0, (args, out, err)


def updated_template(kb: Path) -> None:
    fresh_template(kb)
    put(kb, "concepts/alpha.md", concept("Alpha"))
    code, out, err = run("base", "okfkb", "update", str(kb))
    assert code == 0, (out, err)


OLD_EXTRA = "status: deprecated\nsuperseded_by: /concepts/new.md\n"


def c_init_only(kb):
    assert run("base", "okfkb", "init", str(kb))[0] == 0


def c_fresh(kb):
    fresh_template(kb)


def c_clean(kb):
    updated_template(kb)


def c_missing(kb):
    updated_template(kb)
    (kb / "findings/index.md").unlink()


def c_stale(kb):
    updated_template(kb)
    put(kb, "concepts/beta.md", concept("Beta"))


def c_index_only(kb):
    updated_template(kb)
    p = kb / "concepts/index.md"
    p.write_bytes(p.read_bytes().replace(b"About Alpha.", b"Old words."))


def c_damaged(kb):
    updated_template(kb)
    p = kb / "concepts/index.md"
    p.write_bytes(p.read_bytes().replace(b"<!-- okf:index:end -->", b""))


def c_nested(kb):
    updated_template(kb)
    put(kb, "concepts/sub/deep/leaf.md", concept("Leaf"))


def c_nested_intro(kb):
    updated_template(kb)
    put(kb, "concepts/sub/x.md", concept("Xray"))
    put(kb, "concepts/sub/y.md", concept("Yankee").replace("type: Concept", "type: Other"))
    put(kb, "concepts/sub/index.md", "# sub\n\nOwn words about sub, see [x](x.md).\n")


def c_superseded(kb):
    updated_template(kb)
    put(kb, "concepts/new.md", concept("New"))
    put(kb, "concepts/old.md", concept("Old", extra=OLD_EXTRA))
    put(kb, "concepts/src.md", concept("Source", "See [old](old.md) and [again](/concepts/old.md#x).", desc=False))


def c_link_only(kb):
    updated_template(kb)
    put(kb, "concepts/new.md", concept("New"))
    put(kb, "concepts/old.md", concept("Old"))
    put(kb, "concepts/src.md", concept("Source", "See [old](old.md)."))
    assert run("base", "okfkb", "update", str(kb), "--no-links")[0] == 0
    p = kb / "concepts/old.md"
    p.write_bytes(p.read_bytes().replace(b"type: Concept\n", ("type: Concept\n" + OLD_EXTRA).encode()))


def c_chain(kb):
    updated_template(kb)
    put(kb, "concepts/c.md", concept("C"))
    put(kb, "concepts/b.md", concept("B", extra="status: deprecated\nsuperseded_by: /concepts/c.md\n"))
    put(kb, "concepts/a.md", concept("A", extra="status: deprecated\nsuperseded_by: /concepts/b.md\n"))
    put(kb, "concepts/src.md", concept("Source", "See [a](a.md)."))


def c_nonutf8_root(kb):
    updated_template(kb)
    put(kb, "index.md", b"# Caf\xe9\n")
    put(kb, "concepts/beta.md", concept("Beta"))


def c_nonutf8_sub(kb):
    updated_template(kb)
    put(kb, "concepts/index.md", b"# Caf\xe9\n")
    put(kb, "concepts/beta.md", concept("Beta"))


def c_crlf(kb):
    updated_template(kb)
    for p in kb.rglob("*.md"):
        p.write_bytes(p.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
    put(kb, "concepts/beta.md", concept("Beta").replace("\n", "\r\n"))


def c_unicode(kb):
    updated_template(kb)
    put(kb, "concepts/u.md", concept("Arrow \u2192 \u65e5\u672c \U0001f600"))


def c_author_links(kb):
    updated_template(kb)
    put(kb, "newdir/leaf.md", concept("Leaf"))
    put(kb, "newdir/index.md", "# newdir\n\n- [Home](../index.md)\n- [Gone](../gone.md)\n- [Later](./z/index.md)\n")
    put(kb, "newdir/z/z.md", concept("Zed"))
    p = kb / "index.md"
    p.write_bytes(p.read_bytes() + b"\n- [Sub](newdir/z/index.md)\n- [Nope](nope/)\n")


CASES = {n[2:]: f for n, f in list(globals().items()) if n.startswith("c_")}
for example in ("ai-llm-knowledge-base", "okfkb-hw-knowledge-base", "specific-hw-knowledge-base"):
    CASES["ex_" + example.split("-")[0]] = (
        lambda kb, example=example: shutil.copytree(HEAD / "examples" / example, kb)
    )


def index_line(out: str) -> str:
    return next((x for x in out.splitlines() if x.startswith("Index: ")), "(none)")


def lines(out: str, prefix: str) -> list[str]:
    return [x for x in out.splitlines() if x.startswith(prefix)]


def warnings(err: str) -> list[str]:
    return lines(err, "Warning: ")


def make(where: Path, name: str) -> Path:
    kb = where / "kb"
    where.mkdir(parents=True)
    CASES[name](kb)
    return kb


def main() -> None:
    for sub in ("c", "d"):
        if (SCRATCH / sub).exists():
            shutil.rmtree(SCRATCH / sub)
    report: dict[str, dict] = {}
    for name in CASES:
        r: dict = {}
        report[name] = r
        kb = make(SCRATCH / "c" / name, name)
        template = SCRATCH / "d" / name / "t" / "kb"
        shutil.copytree(kb, template)

        def clean(text: str, root: Path = kb) -> str:
            return text.replace(str(root.resolve()), "<kb>").replace(root.as_posix(), "<kb>")

        # 1. dry runs write nothing
        dry = {}
        for tool, pre in (("okfkb", ()), ("okf-schema", ("kb",))):
            for opts in (("--check",), ("--diff",), ("--check", "--diff")):
                for extra in ((), ("--no-links",)):
                    before = snap(kb)
                    code, out, err = run("head", tool, *pre, "update", str(kb), *opts, *extra)
                    changed = delta(before, snap(kb))
                    key = " ".join((tool, *pre, "update", *opts, *extra))
                    dry[key] = (code, out, err)
                    r.setdefault("writes", {})[key] = changed
                    r.setdefault("exit", {})[key] = code
                    if "Traceback" in err:
                        r.setdefault("traceback", {})[key] = err.strip().splitlines()[-1]
        code, out, err = dry["okfkb update --check"]
        dcode, dout, derr = dry["okfkb update --diff"]
        r["check_stdout"] = clean(out)
        r["check_stderr"] = clean(err)
        r["kb_update_same_as_okfkb"] = all(
            dry[f"okfkb update {o}"] == dry[f"okf-schema kb update {o}"] for o in ("--check", "--diff")
        )

        # 2. against the real run that follows
        before = snap(kb, times=False)
        rcode, rout, rerr = run("head", "okfkb", "update", str(kb))
        after = snap(kb, times=False)
        root = kb.resolve()
        would = sorted(Path(x[len("Would index: "):]).relative_to(root).as_posix() for x in lines(out, "Would index: "))
        real_idx = sorted(
            d[1:] for d in delta(before, after) if d[0] in "+~" and d.endswith("index.md")
        )
        r["real_exit"] = rcode
        r["index_line"] = {"check": index_line(out), "diff": index_line(dout), "real": index_line(rout)}
        r["index_line_equal"] = index_line(out) == index_line(rout) == index_line(dout)
        r["warnings_equal"] = warnings(err) == warnings(rerr) == warnings(derr)
        r["would_index"] = would
        r["real_changed_index"] = real_idx
        r["would_index_equal"] = would == real_idx
        r["would_lint"] = sorted(clean(x[len("Would lint: "):]) for x in lines(out, "Would lint: "))
        r["real_linted"] = sorted(clean(x[len("Linted: "):]) for x in lines(rout, "Linted: "))
        r["superseded_equal"] = lines(out, "  ") == lines(rout, "  ") if "Superseded" in rout else True
        # --diff holds, for each index the run changed, the diff of old to new text
        missing = []
        norm_diff = dout.replace("\r\n", "\n")
        for rel in real_idx:
            old = before[rel][0].decode("utf-8") if rel in before else ""
            new = after[rel][0].decode("utf-8")
            body = "".join(
                difflib.unified_diff(old.splitlines(True), new.splitlines(True), "x", "x")
            ).replace("\r\n", "\n")
            body = body.split("\n", 2)[2] if body else ""
            if body.rstrip("\n") not in norm_diff:
                missing.append(rel)
        r["diff_lacks_index_patch"] = missing
        r["diff_lacks_rewrite_header"] = [
            line for line in lines(rout, "  ")
            if "\u2192" in line and f"+++ {root / line.strip().split(':')[0]}" not in dout
        ]
        r["diff_exit"] = dcode
        again = run("head", "okfkb", "update", str(kb), "--check")
        r["check_after_real"] = (again[0], clean(again[1]))

        # 4. a real update and okf-schema index: base against head
        diffs = []
        for label, cmds in (
            ("update", [("okfkb", "update"), ("okfkb", "update")]),
            ("update-nolinks", [("okfkb", "update", "--no-links")]),
            ("kbupdate", [("okf-schema", "kb", "update")]),
            ("index", [("okf-schema", "index"), ("okf-schema", "index")]),
        ):
            results = {}
            for rev in ("base", "head"):
                work = SCRATCH / "d" / name / "w" / "kb"
                shutil.rmtree(work, ignore_errors=True)
                shutil.copytree(template, work)
                outs = []
                for tool, *args in cmds:
                    code_, out_, err_ = run(rev, tool, *args, str(work))
                    outs.append((code_, out_, err_))
                results[rev] = (outs, snap(work, times=False))
            if results["base"][0] != results["head"][0]:
                diffs.append(f"{label}: output or exit differs: {results['base'][0]} // {results['head'][0]}")
            if results["base"][1] != results["head"][1]:
                diffs.append(f"{label}: files differ: {delta(results['base'][1], results['head'][1])}")
            r.setdefault("real_exits_base_head", {})[label] = [
                [x[0] for x in results[rev][0]] for rev in ("base", "head")
            ]
        r["base_head_differences"] = diffs

        # the baseline: what --check and --diff write at the base
        for opt in ("--check", "--diff"):
            work = SCRATCH / "d" / name / "w" / "kb"
            shutil.rmtree(work, ignore_errors=True)
            shutil.copytree(template, work)
            b = snap(work, times=False)
            code_, out_, err_ = run("base", "okfkb", "update", str(work), opt)
            r[f"base{opt}"] = {"exit": code_, "writes": delta(b, snap(work, times=False))}

        # 5. the Python API
        work = SCRATCH / "d" / name / "w" / "kb"
        shutil.rmtree(work, ignore_errors=True)
        shutil.copytree(template, work)
        api = (
            "import sys, json\n"
            "from okf_schema.api import update_bundle, index_bundle\n"
            "p = sys.argv[1]\n"
            "for f in (dict(check=True), dict(diff=True), dict(check=True, diff=True)):\n"
            "    update_bundle(p, **f); update_bundle(p, links=True, **f); index_bundle(p, **f)\n"
        )
        b = snap(work)
        p = subprocess.run(
            [str(SCRIPTS / "python.exe"), "-c", api, str(work)], env=env("head"), capture_output=True, cwd=str(SCRATCH)
        )
        r["api"] = {"exit": p.returncode, "writes": delta(b, snap(work)), "err": p.stderr.decode("utf-8", "replace")[-400:]}

    root = str(SCRATCH.resolve())
    text = json.dumps(report, indent=1, ensure_ascii=False)
    for form in (root.replace("\\", "\\\\"), root, SCRATCH.as_posix()):
        text = text.replace(form, "<scratch>")
    (CR / "work/verifier/evidence/okfkb-probe.json").write_text(text, encoding="utf-8")

    for name, r in report.items():
        dirty = {k: v for k, v in r["writes"].items() if v}
        print(
            f"{name}: dry-writes={dirty or 0} exits(check,diff,both)="
            f"{r['exit']['okfkb update --check']},{r['exit']['okfkb update --diff']},{r['exit']['okfkb update --check --diff']}"
            f" kb-same={r['kb_update_same_as_okfkb']} idx-eq={r['index_line_equal']} warn-eq={r['warnings_equal']}"
            f" would-eq={r['would_index_equal']}({len(r['would_index'])}) lint={len(r['would_lint'])}/{len(r['real_linted'])}"
            f" sup-eq={r['superseded_equal']} diff-miss={r['diff_lacks_index_patch']}{r['diff_lacks_rewrite_header']}"
            f" real={r['real_exit']} after={r['check_after_real'][0]} basehead={len(r['base_head_differences'])}"
            f" base-check={r['base--check']['exit']}:{len(r['base--check']['writes'])}w"
            f" base-diff={r['base--diff']['exit']}:{len(r['base--diff']['writes'])}w"
            f" api={r['api']['exit']}:{r['api']['writes'] or 0}"
        )
        if r.get("traceback"):
            print("  TRACEBACK", r["traceback"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
