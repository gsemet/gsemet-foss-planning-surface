"""Write the scenario evidence file: the failed checks and the case's transcript, no local path."""
import json, re, subprocess, sys
from pathlib import Path

run = Path(sys.argv[1])
out = Path(sys.argv[2])
when = sys.argv[3]  # "before" or "after"
md = (run / "stack-github.md").read_text(encoding="utf-8")
data = json.loads((run / "stack-github.json").read_text(encoding="utf-8"))
head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
start = md.index("## 13o.")
end = md.index("\n## Timing", start)
case = md[start:end].rstrip()
timing = md[end:].strip()


def clean(text: str) -> str:
    repo = Path.cwd()
    for path, word in ((str(repo), "<worktree>"), (str(Path.home() / "AppData/Local/Temp"), "<temp>"),
                       (str(Path.home()), "<home>")):
        for form in (path, path.replace("\\", "/"), path.replace("\\", "\\\\")):
            text = re.sub(re.escape(form), lambda m: word, text, flags=re.I)
    text = re.sub(r"cs-stack-[A-Za-z0-9_]+", "cs-stack-XXXX", text)
    user = Path.home().name
    assert user.lower() not in text.lower(), "user name left"
    return text


title = md.splitlines()[0].lstrip("# ")
runline = next(x for x in md.splitlines() if x.startswith("- Run:"))
state = ("on the unfixed code (the CLI as at the HEAD below; only the scenario, the fake forge and "
         "tests changed)" if when == "before" else
         "on the fixed code (the HEAD below plus the uncommitted change of this round)")
failed = data.get("failed") or []
lines = [f"# Scenario `stack` unit, {when} the fix", "",
         f"- Command: `uv run --locked python scenario/run_scenario.py --unit stack`, {state}",
         f"- HEAD: `{head}`",
         f"- {title}",
         runline[0:1] + runline[1:],
         "- Unit budget: 750 s",
         "- Paths under the temporary and home folders are replaced (`<temp>`, `<home>`, `<worktree>`)",
         "", "## Failed checks of the unit", ""]
lines += [f"- {x}" for x in failed] or ["- none"]
lines += ["", "## The transcript of the case `study_stack`", "", "```text", case, "```", "", timing, ""]
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(clean("\n".join(lines)), encoding="utf-8", newline="\n")
print(out.name, len(failed), "failed;", runline, out.stat().st_size, "bytes")
