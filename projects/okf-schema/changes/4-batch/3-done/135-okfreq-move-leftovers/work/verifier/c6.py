"""C6: empty `scopes:` key; every command that reads it, head against base."""

import json
import re
import shutil

from jsonschema import Draft202012Validator

from lib import SCRATCH, fresh, project, run, set_lifecycle, show, tree


def emptied(name, value="scopes:\n"):
    folder = project(name)
    config = folder / "requirements" / "config.yml"
    text = config.read_text(encoding="utf-8")
    text, count = re.subn(r"(?m)^scopes:\n(?:(?:[ \t#].*)?\n)*", value + "\n", text)
    assert count == 1
    config.write_text(text, encoding="utf-8")
    return folder


print("== C6 config.yml scopes block after emptying (excerpt)")
folder = emptied("c6")
text = (folder / "requirements" / "config.yml").read_text(encoding="utf-8")
i = text.index("scopes:")
print(repr(text[i - 60 : i + 90]))
before = tree(folder)
config = (folder / "requirements" / "config.yml").read_bytes()
moves = SCRATCH / "moves.yml"
moves.write_text("SwRS-default-001: export\nSwRS-default-002: other\n", encoding="utf-8")
for command in (
    ["move", "SwRS-default-001", "--scope", "export"],
    ["move", "SwRS-default-001", "--scope", "export", "--yes"],
    ["move", "--from", str(moves), "--yes"],
    ["purge"],
    ["purge", "--scope", "export"],
    ["purge", "--scope", "export", "--yes"],
):
    for side in ("head", "base"):
        r = run(side, [*command, "--path", str(folder)])
        show(f"{side} {' '.join(command).replace(str(SCRATCH), '<v>')}", r, 8)
    print(f"   project unchanged: {tree(folder) == before}")

print("== scope")
for side in ("head", "base"):
    show(f"{side} scope", run(side, ["scope", str(folder)]))
print("== JSON report against the schema written beside it")
for side in ("head", "base"):
    out = fresh(f"c6-{side}")
    r = run(side, ["generate-report", str(folder), "--output-json", str(out / "r.json")])
    report = json.loads((out / "r.json").read_text(encoding="utf-8"))
    schema = json.loads((out / "r.schema.json").read_text(encoding="utf-8"))
    errors = [f"{list(e.absolute_path)}: {e.message}" for e in Draft202012Validator(schema).iter_errors(report)]
    print(f"{side} exit={r.returncode} scan={report['scan']} schema-errors={errors}")
print("config.yml not rewritten:", (folder / "requirements" / "config.yml").read_bytes() == config)

for value in ("scopes:\n", "scopes: null\n"):
    print(f"== every other command with {value.strip()!r}: exit and traceback, head | base")
    new = ["--description", "The tool SHALL x.", "--project", "demo"]
    commands = [
        ["validate"], ["validate", "--json"], ["lint"], ["lint", "--check"], ["trace"], ["status"],
        ["scope"], ["index"], ["search", "export"], ["graph"], ["update-coverage", "--check"],
        ["update-coverage"], ["generate-report"],
        ["generate-report", "--html-single", "OUT/r.html"],
        ["generate-report", "--html-site", "OUT/site"],
        ["generate-report", "--html-chunks", "OUT/chunks"],
        ["new", "swrs", "T", *new, "--path"],
        ["new", "swrs", "T", *new, "--scope", "export", "--path"],
        ["archive", "SwRS-default-001", "--yes", "--path"],
        ["supersede", "SwRS-default-001", "SwRS-default-002", "--yes", "--path"],
    ]
    for command in commands:
        results = []
        for side in ("head", "base"):
            made = emptied("c6-all", value)
            out = fresh("c6-all-out")
            args = [a.replace("OUT", str(out)) for a in command]
            r = run(side, [*args, str(made)])
            lines = r.stderr.splitlines()
            tb = "Traceback (most recent call last):" in lines
            results.append(f"{side} exit={r.returncode} tb={tb}" + (f" ({lines[-1][:90]})" if tb or (r.returncode and lines) else ""))
        label = " ".join(command).replace("The tool SHALL x.", "..")
        print(f"{label}: " + " | ".join(results).replace(str(SCRATCH), "<v>").replace(str(SCRATCH).replace(chr(92), chr(92) * 2), "<v>"))
