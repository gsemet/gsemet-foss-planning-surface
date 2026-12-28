"""Apply one set of temporary breaks to the Verifier's own detached worktree (never the CR's)."""
import pathlib
import sys

ROOT = pathlib.Path(
    "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-711/out/verify-wt/src"
)

SETS = {
    "a": [
        ("page/modules/codeCopy.ts", '.join("\\n") + "\\n";', '.join("\\n");'),
        ("core/render/bareAddresses.ts", "found.push({ index, text, url: /^www", "void ({ index, text, url: /^www"),
        ("core/render/highlight.ts", 'return "addition";', "return undefined;"),
        ("core/render/mystTables.ts", '"colSpan"] = Number(value);', '"colSpan"] = 1;'),
    ],
    "b": [
        ("core/render/mystGithubAlerts.ts", '["NOTE", "note"]', '["NOTED", "note"]'),
        ("core/render/highlight.ts", "lineHtml = highlightLines(lines.join(\"\\n\"), language);",
         "lineHtml = lines.map((line) => escapeHtml(line, false));"),
    ],
}

for name, old, new in SETS[sys.argv[1]]:
    path = ROOT / name
    text = path.read_bytes().decode("utf-8")
    assert text.count(old) == 1, f"{name}: {old!r} found {text.count(old)} times"
    path.write_bytes(text.replace(old, new).encode("utf-8"))
    print(f"broken: {name}")
