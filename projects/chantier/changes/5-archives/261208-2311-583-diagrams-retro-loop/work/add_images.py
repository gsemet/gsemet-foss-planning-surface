import sys
from pathlib import Path

work = Path(sys.argv[1])
body = work / "pr-body.md"
text = body.read_text(encoding="utf-8")
captions = {
    "batch-flow": "retro critic and Debugger",
    "batch-flow-server": "retro critic, Debugger, the server's events",
    "batch-lifecycle": "retro critic at the pause",
    "cr-folder-lifecycle": "kept retro points in the intake",
    "cr-lifecycle": "the whole retro loop",
    "cr-lifecycle-line": "draft PR, CI, then Verifier",
    "cr-lifecycle-simple": "retro points pass the critic and your word",
    "how-chantier-works": "added roles, T3 Code, the Foreman's model",
    "how-chantier-works-simple-direct": "retro critic, direct mode",
    "how-chantier-works-simple-foreman": "retro critic, the Foreman's model",
    "planning-modes": "dashed line clear of the text",
    "release-driver": "release retro through the critic",
    "surface-server": "board's Griller, logged-in client's command",
}
block = "The thirteen changed drawings, rendered at `bdb88ec`:\n\n" + "".join(
    f"`{n}`: {c}\n\n![{n}](verifier/evidence/renders-bdb88ec/{n}.png)\n\n" for n, c in captions.items()
)
text = text.replace("## Blast radius", block + "## Blast radius", 1)
for old, new in [
    ("- [ ] Evidence: renders of the thirteen changed drawings", "- [x] Evidence: renders of the thirteen changed drawings at `bdb88ec`"),
    ("- [ ] Verified at `bdb88ec`", "- [x] Verified at `bdb88ec`"),
    ("the Debugger and the Conflict resolver |", "the Debugger and the Conflict resolver; overlapping texts moved apart |"),
    ("the watcher's and forge hub's exceptions |", "the watcher's and forge hub's exceptions; overlapping texts moved apart |"),
]:
    assert old in text, old
    text = text.replace(old, new, 1)
body.write_text(text, encoding="utf-8", newline="\n")
args = ["gh", "pr", "edit", "588", "--repo", "gsemet/chantier", "--body-file", str(body)]
for n in captions:
    args += ["--attach", str(work / "verifier" / "evidence" / "renders-bdb88ec" / f"{n}.png")]
import subprocess
sys.exit(subprocess.run(args, cwd=sys.argv[2]).returncode)
