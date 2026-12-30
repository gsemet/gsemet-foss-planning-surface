"""Build one project per coverage mode through the okfreq CLI: make_bundles.py SRC OUT.

OUT/<mode>/before holds every requirement in force, OUT/<mode>/after the same project once
some are retired (``supersede`` by the CLI, ``deprecated`` and ``archived`` by frontmatter).
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])

from okf_schema.okfreq.cli import okfreq  # noqa: E402

MODES = {
    "linked": "linked-swrs",
    "validation": "linked-swrs-and-validation-test",
    "acceptance": "linked-swrs-and-acceptance-paths",
}
USE_CASES = {
    "A": "Covered live with retired untested",
    "B": "Every behaviour retired",
    "C": "Use case retired later",
    "D": "Exempt behaviour with a test",
    "E": "Exempt behaviour without a test",
    "F": "Live behaviour untested",
}
# key: (use case, scope, exempt, has test and code markers, retirement)
BEHAVIOURS = {
    "a1": ("A", "default", False, True, None),
    "a2": ("A", "default", False, False, "superseded"),
    "a3": ("A", "default", False, False, "deprecated"),
    "a4": ("A", "legacy", False, False, "archived"),
    "a5": ("A", "default", True, True, "deprecated"),
    "b1": ("B", "default", False, False, "superseded"),
    "b2": ("B", "default", False, True, "deprecated"),
    "b3": ("B", "default", False, True, "archived"),
    "c1": ("C", "default", False, True, None),
    "d1": ("D", "default", True, True, None),
    "e1": ("E", "default", True, False, None),
    "f1": ("F", "default", False, False, None),
}


def run(*args: object) -> None:
    okfreq.main([str(a) for a in args], standalone_mode=False)


def new(bundle: Path, level: str, title: str, scope: str, parent: str | None = None) -> Path:
    before = set(bundle.rglob("*.md"))
    extra = ["--derives-from", parent] if parent else ["--user-need", "Users need it."]
    run("new", level, title, "--description", f"The tool SHALL handle: {title}.",
        "--project", "demo", "--scope", scope, "--path", bundle, *extra)
    (created,) = [p for p in set(bundle.rglob("*.md")) - before if p.stem != "index"
                  and p.stem != "log"]
    return created


def exempt_document(path: Path) -> None:
    content = path.read_text(encoding="utf-8")
    old = "annotation_exemption: false\nexemption_reason:\n"
    assert content.count(old) == 1
    new = "annotation_exemption: true\nexemption_reason: declarative\n"
    path.write_text(content.replace(old, new), encoding="utf-8", newline="\n")


def set_lifecycle(path: Path, value: str) -> None:
    content = path.read_text(encoding="utf-8")
    content, count = re.subn(r"(?m)^req_lifecycle: \S+$", f"req_lifecycle: {value}", content)
    assert count == 1
    path.write_text(content, encoding="utf-8", newline="\n")


def scenarios(path: Path) -> list[str]:
    head = path.read_text(encoding="utf-8").split("\n---", 1)[0]
    return re.findall(r"(?m)^- id: (S\d+)$", head)


def refs(identifier: str, path: Path) -> list[str]:
    return [f"{identifier}#{s}" for s in scenarios(path)] or [identifier]


out = Path(sys.argv[2])
for short, mode in MODES.items():
    project = out / short / "before"
    project.mkdir(parents=True)
    run("init", project)
    bundle = project / ".agents" / "requirements"
    config = bundle / "config.yml"
    text = config.read_text(encoding="utf-8")
    text = text.replace("strs_test_coverage_mode: linked-swrs\n",
                        f"strs_test_coverage_mode: {mode}\n")
    text += "  legacy: {source_dirs: [src], test_dirs: [tests]}\n"
    config.write_text(text, encoding="utf-8", newline="\n")
    docs: dict[str, Path] = {}
    for key, title in USE_CASES.items():
        docs[key] = new(bundle, "strs", title, "default")
    for key, (parent, scope, exempt, _, _) in BEHAVIOURS.items():
        docs[key] = new(bundle, "swrs", f"Behaviour {key}", scope, docs[parent].stem)
        if exempt:
            exempt_document(docs[key])
    code, tests = [], []
    for key, (_, _, _, marked, _) in BEHAVIOURS.items():
        if marked:
            code.append(f"# @implements_req {docs[key].stem}\n")
            tests += [f"# @tests_req {r}\n" for r in refs(docs[key].stem, docs[key])]
    for key in USE_CASES:
        for r in refs(docs[key].stem, docs[key]):
            tests += [f"# @tests_req {r}\n", f"# @accepts_req {r}\n"]
    if mode != MODES["acceptance"]:
        tests = [t for t in tests if not t.startswith("# @accepts_req")]
    for folder, name, lines in (("src", "m.py", code), ("tests", "test_m.py", tests)):
        (project / folder).mkdir()
        (project / folder / name).write_text("".join(lines), encoding="utf-8", newline="\n")
    run("update-coverage", bundle)

    after = out / short / "after"
    shutil.copytree(project, after)
    moved = {key: after / path.relative_to(project) for key, path in docs.items()}
    later = after / ".agents" / "requirements"
    for key, (_, _, _, _, retirement) in BEHAVIOURS.items():
        if retirement == "superseded":
            run("supersede", moved[key].stem, moved["a1"].stem, "--path", later, "--yes")
        elif retirement:
            set_lifecycle(moved[key], retirement)
    set_lifecycle(moved["C"], "deprecated")
    run("update-coverage", later)
    ids = {key: path.stem for key, path in docs.items()}
    (out / short / "ids.json").write_text(json.dumps(ids), encoding="utf-8")
    print(short, "built;", "scenarios of A:", scenarios(docs["A"]), "of a1:", scenarios(docs["a1"]))
