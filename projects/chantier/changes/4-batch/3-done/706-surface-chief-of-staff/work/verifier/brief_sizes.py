"""The bytes of each role's brief, made by the real `brief` command at base and at head (C22).

usage: python -I brief_sizes.py <unit> [<unit>...]

Same scratch project and state for both; the run's own paths count as one byte each, as in the
size ceilings' rule. Prints a Markdown table; a role no unit can brief says so.
"""

import re
import subprocess
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import flow  # noqa: E402

ROLES = (
    "cr-driver release-driver stack-driver qa-driver pruning-driver coder conflict-resolver debugger "
    "inspector investigator verifier spec-writer spec-critic board-griller retro-critic study-reviewer "
    "demo-driver issue-griller site-manager griller researcher foreman"
).split()


EXTRA = {
    "retro-critic": ["--points", str(flow.SCRATCH / "points.md")],
    "demo-driver": ["--kind", "batch", "--crs", "CR-103", "--commit", "HEAD", "--record-cr", "CR-103"],
}


def brief(which: str, role: str, units: list[str]) -> tuple[int | None, str]:
    checkout = flow.BASE if which == "base" else flow.HEAD
    name = "chief-of-staff" if which == "base" and role == "site-manager" else role
    why = ""
    for unit in ["", *units]:
        done = subprocess.run(
            [str(flow.PYTHON), "-m", "chantier", "brief", name, *([unit] if unit else []), *EXTRA.get(role, [])],
            cwd=flow.PROJ, env=flow.environment(checkout, "s-old"), capture_output=True, text=True,
            encoding="utf-8", timeout=120,
        )
        found = re.search(r"Read (.+?\.md) whole", done.stdout)
        if done.returncode == 0 and found:
            path = __import__("pathlib").Path(found.group(1))
            text = path.read_text(encoding="utf-8")
            for real in (flow.PROJ.parent, flow.HEAD, flow.BASE):
                for form in sorted((str(real), real.as_posix()), key=len, reverse=True):
                    text = text.replace(form, ".")
            return len(text.encode("utf-8")), unit or "-"
        why = why or (done.stdout + done.stderr).strip().splitlines()[0][:90]
    return None, why


def main() -> int:
    units = sys.argv[1:]
    print("| role | base | head | unit |\n| --- | ---: | ---: | --- |")
    for role in ROLES:
        base, _ = brief("base", role, units)
        head, how = brief("head", role, units)
        print(f"| {role} | {base} | {head} | {how} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
