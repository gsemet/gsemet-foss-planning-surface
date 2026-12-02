"""Proof 6: remove one guard at a time in the throwaway clone and check that its tests fail.

Usage: python -I mutate.py <clone> <python of the worktree's environment>. Each file is restored after its run.
"""

import subprocess
import sys
from pathlib import Path

MANIFESTS = "test/build/test_plugin_manifests.py"
WORKFLOWS = "test/build/test_workflows.py"
SUMMARY = "scripts/security_scan_summary.py"
SUMMARY_TESTS = "test/build/test_security_scan_summary.py"

# (guard, file mutated, tests, old text, new text, occurrence)
MUTATIONS = [
    ("codex text field", MANIFESTS, MANIFESTS, "if not isinstance(value, str) or not value.strip():", "if False:", 0),
    ("codex https url", MANIFESTS, MANIFESTS, 'if not str(interface.get(field, "")).startswith("https://"):', "if False:", 0),
    ("codex non-empty list", MANIFESTS, MANIFESTS, "if not isinstance(interface.get(field), list) or not interface[field]:", "if False:", 0),
    ("codex capability", MANIFESTS, MANIFESTS, "if value not in CAPABILITIES\n", "if False\n", 0),
    ("asset absolute", MANIFESTS, MANIFESTS, "if PurePosixPath(value).is_absolute() or PureWindowsPath(value).anchor:", "if False:", 0),
    ("asset outside", MANIFESTS, MANIFESTS, 'if ".." in PureWindowsPath(value).parts:', "if False:", 0),
    ("asset without ./", MANIFESTS, MANIFESTS, 'if not value.startswith("./"):', "if False:", 0),
    ("asset untracked", MANIFESTS, MANIFESTS, 'if value.removeprefix("./") not in tracked:', "if False:", 0),
    ("vscodeignore", MANIFESTS, MANIFESTS, "return [pattern for pattern in VSIX_EXCLUDED if pattern not in ignored]", "return []", 0),
    ("split: group in main env", WORKFLOWS, WORKFLOWS, r'if re.search(r"\buv (sync|run)\b", command)', "if False", 0),
    ("split: sync without env", WORKFLOWS, WORKFLOWS, "if f'UV_PROJECT_ENVIRONMENT=\"$root/.venv/{group}\" uv ' not in command:", "if False:", 0),
    ("split: scan run outside envs", WORKFLOWS, WORKFLOWS, 'if not command.startswith("#") and len(', 'if False and len(', 0),
    ("detect-secrets new", SUMMARY, SUMMARY_TESTS, "new = [(key, entry) for key, entry in found if key not in allowed and key not in secrets]", "new = []", 0),
    ("detect-secrets audited secret", SUMMARY, SUMMARY_TESTS, "check.blocking += [\n", "_ = [\n", 0),
    ("semgrep ERROR", SUMMARY, SUMMARY_TESTS, 'if result["extra"]["severity"] in SEMGREP_BLOCKING', "if False", 0),
    ("semgrep no file", SUMMARY, SUMMARY_TESTS, "if scanned == 0:", "if False:", 0),
    ("semgrep scan error", SUMMARY, SUMMARY_TESTS, 'check.failures += [f"scan error:', '_ = [f"scan error:', 0),
    ("allowance list form", SUMMARY, SUMMARY_TESTS, "if not isinstance(entries, list):", "if False:", 0),
    ("allowance entry form", SUMMARY, SUMMARY_TESTS, "if not (\n", "if False and not (\n", 0),
    ("plugin-scanner high", SUMMARY, SUMMARY_TESTS, "if severity in PLUGIN_SCANNER_BLOCKING", "if False", 0),
    ("export LFS pointer", SUMMARY, SUMMARY_TESTS, "if head != LFS_POINTER:", "if False:", 0),
    ("export environment", SUMMARY, SUMMARY_TESTS, 'if (root / EXPORT / ".venv").exists():', "if False:", 0),
    ("tool exit status", SUMMARY, SUMMARY_TESTS, "if status != 0:\n        check.failures.append(f\"exited", "if False:\n        check.failures.append(f\"exited", 0),
    ("manifest status", SUMMARY, SUMMARY_TESTS, "if status != 0:\n        check.failures.append(f\"test/build", "if False:\n        check.failures.append(f\"test/build", 0),
    ("unreadable report", SUMMARY, SUMMARY_TESTS, "except OSError as error:", "except ZeroDivisionError as error:", 0),
    ("invalid JSON report", SUMMARY, SUMMARY_TESTS, "except ValueError as error:", "except ZeroDivisionError as error:", 0),
    ("unexpected report form", SUMMARY, SUMMARY_TESTS, "except (AttributeError, KeyError, TypeError) as error:", "except ZeroDivisionError as error:", 0),
]


def main() -> None:
    clone, python = Path(sys.argv[1]), sys.argv[2]
    assert (clone / ".git").is_dir(), "not the throwaway clone"
    survived = 0
    for guard, mutated, tests, old, new, _ in MUTATIONS:
        file = clone / mutated
        original = file.read_bytes()
        text = original.decode("utf-8")
        newline = "\r\n" if "\r\n" in text else "\n"
        old_text, new_text = old.replace("\n", newline), new.replace("\n", newline)
        assert text.count(old_text) >= 1, f"{guard}: guard text not found"
        file.write_bytes(text.replace(old_text, new_text, 1).encode("utf-8"))
        try:
            run = subprocess.run([python, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", tests], cwd=clone,
                                 capture_output=True, encoding="utf-8", errors="replace")
        finally:
            file.write_bytes(original)
        last = run.stdout.strip().splitlines()[-1]
        survived += run.returncode == 0
        print(f"{'SURVIVED' if run.returncode == 0 else 'caught  '} {guard}: {last}")
    print(f"{len(MUTATIONS)} guards removed one at a time, {survived} not caught")


if __name__ == "__main__":
    main()
