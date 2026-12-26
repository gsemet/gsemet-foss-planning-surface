"""C9: report and trace JSON of the head against those of 5bfe42a on one project."""

import difflib
import json
import re
import shutil
import subprocess
import tarfile

from common import *  # noqa: F403

base = SCRATCH / "base-5bfe42a"
if not (base / "src").exists():
    base.mkdir(parents=True, exist_ok=True)
    tar = SCRATCH / "base-5bfe42a.tar"
    subprocess.run(["git", "-C", str(WORKTREE), "archive", "-o", str(tar), "5bfe42a", "src"], check=True)
    with tarfile.open(tar) as archive:
        archive.extractall(base, filter="data")
    tar.unlink()
probe = subprocess.run(
    [str(PYTHON), "-c", "import okf_schema,sys; print(okf_schema.__file__)"],
    capture_output=True, text=True, env=dict(os.environ, PYTHONPATH=str(base / "src")), cwd=str(HERE),
).stdout.strip()
say("base import:", probe)

root = project("c9")
strs = new(root, "strs", "A user reads reports")
a = new(root, "swrs", "Read one report", "--derives-from", strs)
b = new(root, "swrs", "Write one report", "--derives-from", strs)
c = new(root, "swrs", "Drop one report", "--derives-from", strs, lifecycle="draft")
write(root / "src/a.py", marker("implements", a) + marker("implements", strs))
write(root / "tests/test_a.py", marker("tests", a) + marker("tests", b) + marker("tests", "SwRS-default-099"))
say("project: missing implementation marker on", b, "| draft without markers", c, "| no missing_markers key:", "missing_markers" not in config(root).read_text())


def normal(text):
    text = re.sub(r"\d{4}-\d{2}-\d{2}(T[0-9:.+Z-]+)?", "<date>", text)
    return re.sub(r"\b\d+\.\d+\.\d+(\.dev\d+)?(\+[A-Za-z0-9.]+)?\b", "<version>", text)


for mode in ["linked-swrs", "linked-swrs-and-validation-test", "linked-swrs-and-acceptance-paths"]:
    set_key(root, "strs_test_coverage_mode", mode)
    outputs = {}
    for label, tree in (("base", base), ("head", None)):
        out_json = SCRATCH / f"c9-{label}.json"
        code, out = run(["generate-report", root, "--output-json", out_json], quiet=True, base=tree)
        assert code == 0, out
        tcode, trace = run(["trace", root, "--json"], quiet=True, base=tree)
        ucode, up = run(["update-coverage", root, "--check"], quiet=True, base=tree)
        outputs[label] = (out_json.read_text(encoding="utf-8"), trace, (tcode, ucode, up))
        out_json.unlink()
    for index, what in ((0, "generate-report JSON"), (1, "trace --json")):
        left, right = outputs["base"][index], outputs["head"][index]
        same = normal(left) == normal(right)
        say(f"mode {mode}: {what}: identical after dates/version = {same}; byte identical = {left == right}; {len(right)} chars")
        if not same:
            for line in list(difflib.unified_diff(normal(left).splitlines(), normal(right).splitlines(), lineterm=""))[:40]:
                say(line)
    say(f"mode {mode}: trace/update-coverage --check exit and text same = {outputs['base'][2] == outputs['head'][2]}", outputs["head"][2][:2])
    data = json.loads(outputs["head"][1])
    say("   trace keys:", sorted(data), "missing_ids:", data["missing_ids"])

set_key(root, "strs_test_coverage_mode", "linked-swrs")
say("-- the two differ where they should (validate --json of each)")
run(["validate", root], base=base)
run(["validate", root])
