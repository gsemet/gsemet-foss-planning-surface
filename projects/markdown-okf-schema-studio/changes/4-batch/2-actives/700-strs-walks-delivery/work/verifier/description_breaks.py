"""Rerun the breaks the PR body states and verify.md did not rerun.

Patches build output only (out/, ignored by git), runs one test by name, restores the file.
Usage: python -I description_breaks.py <worktree> <log folder> <evidence file>
"""
import os
import re
import subprocess
import sys
from pathlib import Path

repo, logs, evidence = (Path(a) for a in sys.argv[1:4])
env = dict(os.environ, STUDIO_REQUIRE_CHROMIUM="1", STUDIO_REQUIRE_REQUIREMENTS_REPORT="1")
canvas = "out/reports/package/copilot-plugin/com.github.copilot/extensions/markdown-studio/"
walks = "out/test/embed/copilotCanvasWalks.test.js"

# name, test file, test name, [(file, old, new)]
CASES = [
    ("unit test of the reply, refusal line removed (as before the fix)", "out/test/node-services/copilotCanvas.test.js",
     "a resolved thread takes no new reply",
     [("out/src/node-services/copilotCanvas/document.js", "if (thread.resolved)", "if (false)")]),
    ("Published site: the path map's class renamed", "out/test/site/siteLayout.browser.test.js",
     "a reviewer opens the site",
     [("out/requirements-chunks/delivery/StRS-MDOKFSTUDIO-DELIV-003/index.html", '<svg class="metro"', '<svg class="metro-renamed"')]),
    ("CFM specification: the social card title tag renamed", "out/test/site/cfmSpec.browser.test.js",
     "a tool author reads an example",
     [("out/test/site/socialCard.js", '"twitter:title"', '"twitter:heading"')]),
    ("Canvas, open a file: the server reads another file for the include", walks,
     "a writer asks the agent to open a document",
     [(canvas + "build/host.cjs", "async read(relative6, limit = MAX_RESOURCE_BYTES) {",
       'async read(relative6, limit = MAX_RESOURCE_BYTES) {\n    if (relative6 === "part.md") relative6 = "other.md";')]),
    ("Canvas, refusals: the panel reuse check disabled", walks,
     "the agent asks for a path it must not open",
     [(canvas + "extension.mjs", "if (existing && (await existing).key !== key)", "if (false)")]),
    ("Canvas, edit: the recovery folder renamed", walks,
     "the writer edits a block",
     [(canvas + "build/host.cjs", '".studio-recovery"', '".studio-kept"')]),
    ("Canvas, competing save: the competing save overwritten", walks,
     "another editor saves the line",
     [(canvas + "build/host.cjs", "replaced === expected ? text5 : base3 === void 0 ? void 0 : await applyAgain(base3, text5, disk)", "text5")]),
    ("Canvas, notify: the reply author renamed", walks,
     "the writer saves a comment with notifications on",
     [(canvas + "build/host.cjs", 'author: "Copilot"', 'author: "Assistant"')]),
    ("Canvas, silence: the notification switch ignored", walks,
     "a comment sends nothing until notifications",
     [(canvas + "build/host.cjs", "if (notify && this.notifyComments)", "if (notify)")]),
    ("Canvas, silence, other reading: a reply's own no-notify flag ignored", walks,
     "a comment sends nothing until notifications",
     [(canvas + "build/host.cjs", "if (notify && this.notifyComments)", "if (this.notifyComments)")]),
]


def clean(text):
    home = str(Path.home())
    for form in (home, home.replace("\\", "/"), home.replace("\\", "\\\\")):
        text = text.replace(form, "<home>")
    return re.sub(re.escape(Path.home().name), "<user>", text, flags=re.I)


def run(test, name):
    command = ["node", "--import", "./scripts/register-myst-patches.mjs", "--test", "--test-reporter=spec", f"--test-name-pattern={name}", test]
    try:
        done = subprocess.run(command, cwd=repo, env=env, capture_output=True, timeout=300)
    except subprocess.TimeoutExpired:
        return "timeout", ""
    return done.returncode, (done.stdout + done.stderr).decode("utf-8", "replace")


def summary(text):
    counts = " ".join(f"{k}={v}" for k, v in re.findall(r"(tests|pass|fail|skipped) (\d+)", text))
    failure = text.split("failing tests:", 1)[-1] if "failing tests:" in text else ""
    lines = [l.strip() for l in failure.splitlines()
             if l.strip() and not l.strip().startswith(("at ", "test at"))]
    return counts, [l[:220] for l in lines[:6]]


only = {int(n) for n in sys.argv[4:]}
if not only:
    evidence.write_text("", encoding="utf-8")
for number, (label, test, name, patches) in enumerate(CASES, 1):
    if only and number not in only:
        continue
    saved = {}
    report = [f"{number}. {label}"]
    code, out = run(test, name)
    (logs / f"v-desc-break-{number}-base.log").write_text(out, encoding="utf-8")
    report.append(f"   unbroken: exit {code}; {summary(out)[0]}")
    try:
        for file, old, new in patches:
            path = repo / file
            saved.setdefault(path, path.read_bytes())
            text = path.read_bytes().decode("utf-8")
            count = text.count(old)
            assert count, f"{label}: {old!r} not in {file}"
            report.append(f"   patch: {file.split('/')[-1]}: {count} x {old!r}")
            path.write_bytes(text.replace(old, new).encode("utf-8"))
        code, out = run(test, name)
    finally:
        for path, content in saved.items():
            path.write_bytes(content)
    assert all(p.read_bytes() == c for p, c in saved.items())
    (logs / f"v-desc-break-{number}.log").write_text(out, encoding="utf-8")
    counts, lines = summary(out)
    report.append(f"   broken: exit {code}; {counts}")
    report.extend(f"     {line}" for line in lines)
    report.append("   restored: yes")
    block = clean("\n".join(report)) + "\n"
    with evidence.open("a", encoding="utf-8") as handle:
        handle.write(block)
    print(block, flush=True)
