"""The verifier's cases, by the real flow on one prepared CR of a scratch repository:
`verdict <cr> VERIFIED` with the base's code, then with the head's, on the same files.

cases.py <head tree> <base tree> <report file>"""

import json
import os
import subprocess
import sys
from pathlib import Path

HEAD_TREE, BASE_TREE, REPORT = (Path(a).resolve() for a in sys.argv[1:4])
ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT / "p"
RUN = Path(__file__).resolve().parent / "run.py"
out: list[str] = []
env = dict(os.environ)
env.pop("CHANTIER_ROOT", None)


def say(line: str = "") -> None:
    out.append(line)


def sh(*args: str, cwd: Path) -> str:
    done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        raise SystemExit(f"{args}: {done.stderr}")
    return done.stdout.strip()


def cli(tree: Path, *args: str) -> tuple[int, str, str]:
    done = subprocess.run(
        [sys.executable, str(RUN), str(tree), *args],
        cwd=PROJECT, env=env, capture_output=True, text=True, encoding="utf-8",
    )
    return done.returncode, done.stdout.strip(), done.stderr.strip()


def clean(text: str) -> str:
    for path, word in ((PROJECT, "<project>"), (ROOT, "<scratch>")):
        for form in (path.as_posix(), str(path)):
            text = text.replace(form, word)
    return text


def need(tree: Path, *args: str) -> str:
    code, stdout, stderr = cli(tree, *args)
    if code:
        raise SystemExit(f"{args}: {code} {stderr}\n{stdout}")
    return stdout


# the prepared CR
PROJECT.mkdir()
sh("git", "init", "--quiet", "-b", "main", cwd=PROJECT)
(PROJECT / "AGENTS.md").write_text("# Project instructions\n\nRun `just check`.\n", "utf-8")
(PROJECT / ".gitignore").write_text(".agents/\n", "utf-8")
sh("git", "add", ".", cwd=PROJECT)
sh("git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init", cwd=PROJECT)
sh("git", "remote", "add", "origin", "git@gitlab.example.com:acme/demo.git", cwd=PROJECT)
filed = need(HEAD_TREE, "file", "Note one").splitlines()[0].removeprefix("filed ").split(";")[0]
folder = PROJECT / filed
(folder / "03-change-spec.md").write_text("# Note one\n\nDo it.\n", "utf-8")
need(HEAD_TREE, "open", str(folder), "--default-branch", "main")
changes = PROJECT / ".agents" / "changes"
record = json.loads((changes / "4-batch" / "batch.json").read_text("utf-8"))
env["CHANTIER_BATCH"] = record["id"]
need(HEAD_TREE, "foreman", "set", "local_foreman_t", "--epoch", "1")
cr = record["crs"][0]["id"]
need(HEAD_TREE, "take", cr, "--epoch", "1")
entry = json.loads((changes / "4-batch" / "batch.json").read_text("utf-8"))["crs"][0]
wt = Path(entry["worktree"])
sh("git", "worktree", "add", "-q", "-b", entry["branch"], str(wt), "HEAD", cwd=PROJECT)
head = sh("git", "rev-parse", "HEAD", cwd=wt)
cr_folder = changes / entry["path"]
spec = cr_folder / entry["specification"]
note = cr_folder / "work" / "verify.md"
note.parent.mkdir(parents=True, exist_ok=True)


def events() -> int:
    log = changes / "4-batch" / "events.jsonl"
    return sum('"verdict"' in ln for ln in log.read_text("utf-8").splitlines())


def case(name: str, spec_text: str | None, note_body: str, word: str = "VERIFIED",
         trees: tuple[str, ...] = ("base", "head")) -> None:
    if spec_text is None:
        spec.unlink(missing_ok=True)
    else:
        spec.write_text(spec_text, "utf-8", newline="\n")
    note.write_text(f"Head: {head}\n{note_body}", "utf-8", newline="\n")
    say(f"=== {name}")
    say(f"--- {entry['specification']}:")
    say("(no file)" if spec_text is None else spec_text.rstrip())
    say("--- work/verify.md (after its Head: line):")
    say(note_body.rstrip() or "(nothing)")
    for side in trees:
        tree = BASE_TREE if side == "base" else HEAD_TREE
        before = events()
        code, stdout, stderr = cli(tree, "verdict", cr, word)
        say(f"--- {side}: verdict {cr} {word} -> exit {code}, verdict events +{events() - before}")
        for text in (stdout, stderr):
            if text:
                say(clean(text))
    say()


def spec_of(evidence: str) -> str:
    return f"# Note one\n\n## Evidence\n\n{evidence}"


THREE = spec_of("- **C1**: one.\n- **C2**: two.\n- **C3**: three.\n")
P = f"proved at {head[:7]}: the output"

say(f"worktree head of the scratch CR: {head}")
say()
case("PR case: one point left out", THREE, f"C1: {P}\nC2: {P}\n")
case("C1: answers one of three", THREE, f"C1: {P}\n")
case("C1: NOT VERIFIED in the same state", THREE, f"C1: {P}\n", "NOT VERIFIED")
case("C2: proved, carried, UNVERIFIED", THREE,
     f"C1: {P}\nC2: carried from 5d6e7f8: not touched\nC3: UNVERIFIED: no macOS here\n")
case("C3a: no ids", spec_of("- the gate passes.\n"), "")
case("C3b: no evidence section", "# Note one\n\n## What changes\n\n- **C1**: a line.\n", "")
case("C3c: no specification file", None, "")
case("C3d: ids only outside the evidence section",
     "# Note one\n\n- C6: before\n\n## Evidence\n\nNone.\n\n## Out of scope\n\n- C11: after\n", "")
case("C3e: ids only in a code block", spec_of("```text\n- C1: a form\n```\n"), "")
C10 = spec_of("- **C1**: one.\n- **C10**: ten.\n")
case("C4a: C10 does not answer C1", C10, f"C10: {P}\n")
case("C4b: mid-line, fenced, then a real line", THREE,
     f"As C1: says, see below\n\n```text\nC2: quoted output\n```\n\nC3: {P}\n")

# the two fence edge cases the review noted
TWO = spec_of("- **C1**: one.\n- **C2**: two.\n")
case("E1a: C2 only inside a fence indented 2 spaces (under a list item)", TWO,
     f"C1: {P}\n- output:\n\n  ```text\n  C2: quoted output\n  ```\n", trees=("head",))
case("E1b: C2 only inside a fence indented 4 spaces (nested list item)", TWO,
     f"C1: {P}\n- output:\n  - nested:\n\n    ```text\n    C2: quoted output\n    ```\n",
     trees=("head",))
case("E1c: C2 only in an indented (4 spaces) code block, no fence", TWO,
     f"C1: {P}\n\nOutput:\n\n    C2: quoted output\n", trees=("head",))
case("E1d: specification, a nested example in a 4-space fence adds a point",
     spec_of("- **C1**: one.\n  - example:\n\n    ```text\n    - C7: an example\n    ```\n"),
     f"C1: {P}\n", trees=("head",))
case("E2a: a ```text line inside an open ``` fence, real C2 line after the block", TWO,
     f"C1: {P}\n\n```\na quoted card:\n```text\nsomething\n```\n\nC2: {P}\n", trees=("head",))
case("E2b: same, C2 only quoted after the inner ```text line", TWO,
     f"C1: {P}\n\n```\na quoted card:\n```text\nC2: quoted, still inside the outer block\n```\n",
     trees=("head",))
case("E2c: same content with a longer outer fence (````)", TWO,
     f"C1: {P}\n\n````\n```text\nC2: quoted\n```\n````\n\nC2: {P}\n", trees=("head",))

REPORT.write_text("\n".join(out) + "\n", "utf-8", newline="\n")
print("\n".join(out))
