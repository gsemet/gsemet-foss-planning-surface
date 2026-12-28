"""C7, C8, C9, C10 (requirements side): every okfreq command on one broken file."""

import json
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor

from lib import HERE, changed, fresh, put, run, snap, tb

seed = HERE / "seed-req"
proj = seed / "proj"
if seed.exists():
    shutil.rmtree(seed)
proj.mkdir(parents=True)


def must(*argv):
    code, out, err = run("head", seed, *argv)
    assert code == 0, (argv, code, out, err)
    return out


must("okfreq", "init", "proj")
root = proj / ".agents" / "requirements"
config = root / "config.yml"
text = config.read_text(encoding="utf-8")
print(text)
must("okfreq", "new", "strs", "Alpha need", "--description", "The tool SHALL print alpha.",
     "--project", "probe", "--user-need", "A user needs alpha.", "--path", "proj")
ids = must("okfreq", "index", "proj").split()
parent = ids[0]
must("okfreq", "new", "swrs", "Beta behaviour", "--description", "The tool SHALL print beta.",
     "--project", "probe", "--derives-from", parent, "--path", "proj")
must("okfreq", "new", "swrs", "Gamma behaviour", "--description", "The tool SHALL print gamma.",
     "--project", "probe", "--derives-from", parent, "--path", "proj")
must("okfreq", "lint", "proj")
must("okfreq", "validate", "proj")
docs = sorted((root / "tiers").rglob("*-*.md"))
rel = [d.relative_to(seed).as_posix() for d in docs]
ids = sorted(d.stem for d in docs)
print(rel)
strs = next(d for d in docs if "STRS" in d.stem.upper())
swrs = sorted(d for d in docs if "SWRS" in d.stem.upper())
beta, gamma = swrs[0], swrs[1]


def commands(beta_id, gamma_id):
    return {
        "new strs": ["new", "strs", "New need", "--description", "The tool SHALL print new.",
                     "--project", "probe", "--user-need", "A user needs new.", "--path", "proj"],
        "new swrs": ["new", "swrs", "New sw", "--description", "The tool SHALL print sw.",
                     "--project", "probe", "--derives-from", strs.stem, "--path", "proj"],
        "validate": ["validate", "proj"],
        "validate --json": ["validate", "proj", "--json"],
        "validate --check-links": ["validate", "proj", "--check-links", "--project-root", "proj"],
        "lint": ["lint", "proj"],
        "lint --check": ["lint", "--check", "proj"],
        "lint --diff": ["lint", "--diff", "proj"],
        "index": ["index", "proj"],
        "search": ["search", "alpha", "proj"],
        "trace": ["trace", "proj"],
        "trace --json": ["trace", "proj", "--json"],
        "move": ["move", gamma_id, "--scope", "other", "--path", "proj"],
        "move --yes": ["move", gamma_id, "--scope", "other", "--path", "proj", "--yes"],
        "purge": ["purge", "--path", "proj"],
        "purge --yes": ["purge", "--path", "proj", "--yes"],
        "status": ["status", "proj"],
        "update-coverage": ["update-coverage", "proj"],
        "update-coverage --check": ["update-coverage", "--check", "proj"],
        "update-coverage --diff": ["update-coverage", "--diff", "proj"],
        "graph": ["graph", "proj"],
        "graph --json": ["graph", "proj", "--json"],
        "generate-report": ["generate-report", "proj", "--output-json", "r.json",
                            "--output-summary-md", "r.md"],
        "generate-report html": ["generate-report", "proj", "--html-single", "r.html"],
        "generate-report site": ["generate-report", "proj", "--html-site", "site"],
        "archive": ["archive", beta_id, "--path", "proj", "--yes"],
        "retire": ["retire", gamma_id, "--path", "proj", "--yes"],
        "supersede": ["supersede", beta_id, gamma_id, "--path", "proj", "--yes"],
        "scope": ["scope", "proj"],
        "init --force": ["init", "--force", "proj"],
    }


CMDS = commands(beta.stem, gamma.stem)

# a second scope so that `move` has somewhere to go
config.write_text(text.replace(
    "scopes:\n", "scopes:\n  other:\n    source_dirs: [src]\n    test_dirs: [tests]\n", 1),
    encoding="utf-8")
(proj / "src").mkdir(exist_ok=True)
(proj / "tests").mkdir(exist_ok=True)
run("head", seed, "okfreq", "lint", "proj")

beta_bytes = beta.read_bytes()
guideline = root / "guidelines" / "requirements.guidelines.md"
log = root / "tiers" / "log.md"
index = root / "tiers" / "index.md"
sub_index = beta.parent / "index.md"
strs_schema = root / "tiers" / "_schema" / "swrs.schema.yaml"
base_schema = root / "tiers" / "_schema" / "base.schema.yaml"


def r(path):
    return path.relative_to(seed)


def add_line(data, line):
    return data.replace(b"\n---\n", b"\n" + line + b"\n---\n", 1)


LATIN = lambda data: data + b"\ncaf\xe9\n"
UTF16 = lambda data: data.decode().replace("\n", "\r\n").encode("utf-16")
YAMLERR = lambda data: data.replace(b"title:", b"title: [unclosed", 1)
DATE = lambda data: add_line(data, b"when: 2026-13-45")
TIME = lambda data: add_line(data, b"when: 2026-01-01T25:00:00")

CASES = {
    "clean": [],
    "doc:yaml": [(beta, YAMLERR)],
    "doc:latin1": [(beta, LATIN)],
    "doc:utf16": [(beta, UTF16)],
    "doc:date": [(beta, DATE)],
    "doc:time": [(beta, TIME)],
    "log:latin1": [(log, LATIN)],
    "log:utf16": [(log, UTF16)],
    "index:latin1": [(index, LATIN)],
    "subindex:latin1": [(sub_index, LATIN)],
    "log:date": [(log, lambda d: b"---\nwhen: 2026-13-45\n---\n" + d)],
    "subindex:date": [(sub_index, lambda d: b"---\nwhen: 2026-13-45\n---\n" + d)],
    "guideline:latin1": [(guideline, LATIN)],
    "config:latin1": [(config, LATIN)],
    "config:utf16": [(config, UTF16)],
    "config:date": [(config, lambda d: d + b"\nwhen: 2026-13-45\n")],
    "config:time": [(config, lambda d: d + b"\nwhen: 2026-01-01T25:00:00\n")],
    "config:syntax": [(config, lambda d: d + b"\nwhen: [\n")],
    "typeschema:syntax": [(strs_schema, lambda d: d + b"\nwhen: [\n")],
    "typeschema:latin1": [(strs_schema, lambda d: d + b"\n# caf\xe9\n")],
    "typeschema:date": [(strs_schema, lambda d: d + b"\nwhen: 2026-13-45\n")],
    "baseschema:syntax": [(base_schema, lambda d: d + b"\nwhen: [\n")],
    "baseschema:latin1": [(base_schema, lambda d: d + b"\n# caf\xe9\n")],
    "baseschema:date": [(base_schema, lambda d: d + b"\nwhen: 2026-13-45\n")],
}


def one(job):
    case, name, side = job
    work = fresh(f"r-{case.replace(':', '-')}-{side}-{re.sub(r'[^a-z]+', '-', name)}",
                 HERE / "b" / f"rtpl-{case.replace(':', '-')}")
    before = snap(work)
    code, out, err = run(side, work, "okfreq", *CMDS[name])
    result = dict(code=code, out=out, err=err, tb=tb(out, err), changed=changed(before, snap(work)))
    shutil.rmtree(work, ignore_errors=True)
    return "|".join(job), result


jobs = []
for case, edits in CASES.items():
    template = HERE / "b" / f"rtpl-{case.replace(':', '-')}"
    if template.exists():
        shutil.rmtree(template)
    shutil.copytree(seed, template)
    for path, edit in edits:
        assert path.is_file(), path
        put(template / r(path), edit(path.read_bytes()))
    for name in CMDS:
        jobs.append((case, name, "head"))
        jobs.append((case, name, "base"))

with ThreadPoolExecutor(8) as pool:
    results = dict(pool.map(one, jobs))
(HERE / "req.json").write_text(json.dumps(results), encoding="utf-8")


def cell(x):
    text = x["out"] + x["err"]
    n = len(re.findall(r"^Error:", text, re.M))
    return f"{'TB ' if x['tb'] else ''}x{x['code']} Err{n} w{len(x['changed'])}"


for case in CASES:
    print(f"\n## {case}")
    for name in CMDS:
        h, b = results[f"{case}|{name}|head"], results[f"{case}|{name}|base"]
        print(f"  {name:26} head {cell(h):20} base {cell(b)}")
