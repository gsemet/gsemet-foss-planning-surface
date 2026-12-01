"""One proof of section 8 in the throwaway clone: plant a change, commit it, run `just ci-security`, undo it.

Usage: python proof.py <clone> <base commit> <log folder> <case>. The clone has no remote: nothing is pushed.
The planted code and the credential-shaped string are built here at run time and exist only in the clone.
"""

import json
import os
import secrets
import string
import subprocess
import sys
import time
from pathlib import Path

CALL = "ev" + "al"
PLANTED_JS = f"export function run(text) {{\n  return {CALL}(text);\n}}\n"


def git(clone: Path, *arguments: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *arguments], check=True, capture_output=True, encoding="utf-8").stdout


def write(clone: Path, name: str, text: str) -> None:
    (clone / name).write_bytes(text.encode("utf-8"))


def edit_json(clone: Path, name: str, change) -> None:
    data = json.loads((clone / name).read_text(encoding="utf-8"))
    change(data)
    write(clone, name, json.dumps(data, indent=2) + "\n")


def plant(clone: Path, case: str) -> None:
    if case == "eval-scripts":
        write(clone, "scripts/zz-planted.js", PLANTED_JS)
    elif case == "eval-test":
        write(clone, "test/zz-planted.js", PLANTED_JS)
    elif case == "token":
        value = "gh" + "p_" + "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(36))
        write(clone, "scripts/zz-planted.js", f'export const token = "{value}";\n')
    elif case == "allowed-cases":
        write(clone, "src/page/modules/zzPlanted.ts",
              "export function put(element: HTMLElement, text: string): void {\n  element.innerHTML = text;\n}\n")
        moved = clone / "test/build/perf547ThreadIndex.test.ts"
        moved.write_bytes(b"// an inserted line moves the allowed entries below it\n" + moved.read_bytes())
        edit_json(clone, ".plugin-scanner-allowed.json", lambda data: data["allowed"].append(
            {"file": "scripts/version.py", "rule": "DANGEROUS_DYNAMIC_EXECUTION", "reason": "Proof of a stale entry."}))
    elif case == "allowance-removed":
        def remove(data):
            kept = [entry for entry in data["allowed"] if entry["file"] != "test/page/modules/vegaChart.test.ts"]
            assert len(kept) == len(data["allowed"]) - 1
            data["allowed"] = kept
        edit_json(clone, ".plugin-scanner-allowed.json", remove)
    elif case == "manifest-field-removed":
        edit_json(clone, ".codex-plugin/plugin.json", lambda data: data["interface"].pop("category"))
    elif case != "offline":
        raise SystemExit(f"unknown case {case}")


def main() -> None:
    clone, base, logs, case = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), sys.argv[4]
    assert (clone / ".git").is_dir() and not git(clone, "remote").strip(), "not the throwaway clone"
    assert not git(clone, "status", "--porcelain").strip(), "the clone has uncommitted changes"
    git(clone, "reset", "--quiet", "--hard", base)
    environment = dict(os.environ)
    if case == "offline":
        for name in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY"):
            environment[name] = "http://127.0.0.1:9"
        environment["NO_PROXY"] = ""
    else:
        plant(clone, case)
        git(clone, "add", "-A")
        git(clone, "commit", "--quiet", "-m", f"proof: {case}",
            "-m", "Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>")
    head = git(clone, "rev-parse", "--short", "HEAD").strip()
    started = time.monotonic()
    with (logs / f"proof-{case}.log").open("wb") as output:
        status = subprocess.run(["just", "ci-security"], cwd=clone, env=environment, stdout=output,
                                stderr=subprocess.STDOUT).returncode
    changed = git(clone, "status", "--porcelain").strip()
    git(clone, "reset", "--quiet", "--hard", base)
    print(f"== {case}: head {head}, exit {status}, {time.monotonic() - started:.0f}s, status after: {changed or 'clean'}")
    report = (logs / f"proof-{case}.log").read_text(encoding="utf-8", errors="replace").splitlines()
    first = next((index for index, line in enumerate(report) if line.startswith("detect-secrets ")), None)
    if first is None:
        print("\n".join(report[-15:]))
    else:
        print("\n".join(report[first:]))


if __name__ == "__main__":
    main()
