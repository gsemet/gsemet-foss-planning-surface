import re
import shutil

from lib import *

BASE = ["uvx", "--python", "3.12", "--from", str(SCRATCH / "b5"), "okfreq"]


def anonymize(text):
    text = re.sub(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "<uuid>", text)
    return text


for name, mode in (("c9", "linked-swrs"), ("c9a", "linked-swrs-and-acceptance-paths")):
    say(f"## C9 project created with 0.21.0 (5bfe42a), mode {mode}")
    proj = new_project(name)
    run(proj, "init", "requirements", exe=BASE, show=False)
    set_config(proj, "strs_test_coverage_mode: linked-swrs\n", f"strs_test_coverage_mode: {mode}\n")
    # texts that break every rule
    long = "The tool SHALL call `run()` in 20 ms and SHALL " + " ".join(["w"] * 70) + "."
    requirement(proj, "StRS", title="Export " + "x" * 90, description=long, lifecycle="proposed",
                body="## {title}\n\n## User Need\n\nn\n")
    requirement(proj, "SwRS", title="Export `rows` " + "y" * 90, description=long, lifecycle="proposed",
                body="## {title}\n\n### Use case diagram\n\ntext\n\n### Scenario: no kind\n\n- GIVEN a\n\n"
                     "### Normative behavior\n\n{description}\n")
    for folder in ("strs", "swrs"):
        for path in (bundle(proj) / "tiers" / folder).glob("*.md"):
            path.write_text(path.read_text(encoding="utf-8").replace("status: draft", "status: stable"),
                            encoding="utf-8", newline="\n")
    (proj / "src").mkdir(exist_ok=True)
    (proj / "tests").mkdir(exist_ok=True)
    (proj / "src" / "a.py").write_text("# @implements_req SwRS-A-001\n", encoding="utf-8")
    (proj / "tests" / "test_a.py").write_text("# @tests_req SwRS-A-001\n", encoding="utf-8")
    cfg = bundle(proj) / "config.yml"
    check("base config has no wording", "wording" not in cfg.read_text(encoding="utf-8"))
    code_b, out_b = run(proj, "validate", "requirements", exe=BASE)
    code_bp, out_bp = run(proj, "validate", "requirements", "--prose", exe=BASE, show=False)
    before = cfg.read_bytes()
    twin = SCRATCH / (name + "t")
    if twin.exists():
        shutil.rmtree(twin)
    shutil.copytree(proj, twin)
    run(proj, "init", "requirements", "--force")
    check(f"C9 {name} init --force leaves config.yml byte for byte", cfg.read_bytes() == before)
    code_h, out_h = run(proj, "validate", "requirements")
    code_hp, out_hp = run(proj, "validate", "requirements", "--prose", show=False)
    check(f"C9 {name} validate same output as 0.21.0", (code_b, out_b) == (code_h, out_h), out_b + "|||" + out_h)
    check(f"C9 {name} validate --prose same", (code_bp, out_bp) == (code_hp, out_hp), out_bp + "|||" + out_hp)
    check(f"C9 {name} no W006, no W007", "W006" not in out_h and "W007" not in out_h and "wording" not in out_h, out_h)
    # new writes the same text
    texts = {}
    for label, root, exe in (("base", twin, BASE), ("head", proj, None)):
        run(root, "new", "strs", "A reader reads", "--description", "The service SHALL read.",
            "--project", "A", "--user-need", "n", "--path", "requirements", exe=exe, show=False)
        run(root, "new", "swrs", "The export writes", "--description", "The service SHALL write.",
            "--project", "A", "--derives-from", "StRS-A-001", "--path", "requirements", exe=exe, show=False)
        texts[label] = {
            p.name: anonymize(p.read_bytes().decode("utf-8"))
            for p in sorted((bundle(root) / "tiers").rglob("*default*.md"))
        }
    check(f"C9 {name} new writes the same text, UUID apart",
          len(texts["head"]) == 2 and texts["head"] == texts["base"], texts)
    say(sorted(texts["head"]))
    say(next(v for k, v in texts["head"].items() if k.startswith("SwRS")))

say("## C9 init --force without config.yml writes a new one with the rules")
proj = new_project("c9n")
run(proj, "init", "requirements", exe=BASE, show=False)
(bundle(proj) / "config.yml").unlink()
run(proj, "init", "requirements", "--force")
check("C9 new config has wording", "wording:" in (bundle(proj) / "config.yml").read_text(encoding="utf-8"))
save("C9")
