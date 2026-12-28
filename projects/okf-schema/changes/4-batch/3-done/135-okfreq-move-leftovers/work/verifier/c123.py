"""C1, C2 (injected W:\\ finding), C3 (marker without fragment under Web/tests/)."""

import json
import re
import subprocess
from pathlib import Path

from lib import BASE_SRC, VENV, WORK, clean, env, fresh, git_init, ok, project, run, show

print("== C1 shared function")
code = r"""
from okf_schema.okfreq.core import is_warning_finding as f
import okf_schema, sys
for s in ['W005 config.yml: x', 'W17 a.yaml: x', r'W:\bundle\tiers\a.md: missing title',
          'Web/tests/test_x.py:3: @accepts_req X', 'I1 a.schema.yaml: x', 'W a', 'W1: x', 'WIP1 x',
          'W5 config.yml: x', 'W18 log.md: x']:
    print(repr(s), f(s))
"""
r = subprocess.run([str(VENV / "python.exe"), "-c", code], env=env("head"), capture_output=True, text=True)
print(r.stdout, r.stderr)

DRIVE = r"W:\bundle\tiers\a.md: missing title"
wrapper = WORK / "verifier" / "inject_drive.py"
print("== C2 injected finding:", DRIVE, "| drive W: exists:", Path("W:/").exists())
for side in ("head", "base"):
    folder = project(f"c2-{side}")
    for args in (["validate"], ["validate", "--json"], ["lint"], ["status"]):
        r = run(side, [*args, str(folder)], wrapper=wrapper)
        if "--json" in args:
            data = json.loads(r.stdout)
            print(f"[{side} validate --json] exit={r.returncode} errors={data['errors']} "
                  f"warnings_with_W:={[w for w in data['warnings'] if w.startswith('W:')]}")
        else:
            show(f"{side} {' '.join(args)}", r)
    out = folder.parent / f"c2-{side}.json"
    r = run(side, ["generate-report", str(folder), "--output-json", str(out)], wrapper=wrapper)
    data = json.loads(out.read_text(encoding="utf-8"))
    print(f"[{side} generate-report] exit={r.returncode} legacy.errors={data['legacy']['errors']} "
          f"schema_health.errors={data['legacy']['schema_health']['errors']}")

print("== C3 marker without fragment under Web/tests/, mode linked-swrs-and-acceptance-paths")
folder = fresh("c3")
git_init(folder)
ok(run("head", ["init", str(folder / "requirements")]))
config = folder / "requirements" / "config.yml"
text = config.read_text(encoding="utf-8")
text, n = re.subn(r"(?m)^strs_test_coverage_mode:.*$", "strs_test_coverage_mode: linked-swrs-and-acceptance-paths", text)
if not n:
    text += "strs_test_coverage_mode: linked-swrs-and-acceptance-paths\n"
text, n = re.subn(r"test_dirs: \[tests\]", "test_dirs: [Web/tests]", text)
if not n:
    text, n = re.subn(r"(?m)^(\s+test_dirs:\s*\n\s+- )tests\s*$", r"\1Web/tests", text)
assert n, text
config.write_text(text, encoding="utf-8")
common = ["--project", "demo", "--path", str(folder)]
ok(run("head", ["new", "strs", "A user exports data", "--description", "The tool SHALL export data.",
                "--user-need", "Users need exports.", *common]))
ok(run("head", ["new", "swrs", "CSV output", "--description", "The tool SHALL write CSV.",
                "--derives-from", "StRS-default-001", *common]))
marked = folder / "Web" / "tests" / "test_x.py"
marked.parent.mkdir(parents=True)
marked.write_text("\n\n# @accepts_req StRS-default-001\ndef test_x():\n    pass\n", encoding="utf-8")
for side in ("head", "base"):
    r = run(side, ["validate", str(folder)])
    show(f"{side} validate", r)
    r = run(side, ["validate", "--json", str(folder)])
    data = json.loads(r.stdout)
    print(f"[{side} validate --json] exit={r.returncode} errors={[e[:60] for e in data['errors']]} "
          f"warnings={[w[:60] for w in data['warnings']]}")
    show(f"{side} status", run(side, ["status", str(folder)]), 20)
    show(f"{side} lint --check", run(side, ["lint", str(folder), "--check"]))
