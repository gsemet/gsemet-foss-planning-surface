"""C7: the new tests on a scratch copy of the head, green as is and red when broken.

argv: <worktree> <scratch directory> <venv python>
"""

import io
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

WT, COPY, PY = Path(sys.argv[1]), Path(sys.argv[2]) / "copy", sys.argv[3]
shutil.rmtree(COPY, ignore_errors=True)
COPY.mkdir(parents=True)
data = subprocess.run(
    ["git", "-C", str(WT), "archive", "HEAD", "tests", "docs", "skills", "src", "pyproject.toml", "README.md"],
    capture_output=True, check=True,
).stdout
with tarfile.open(fileobj=io.BytesIO(data)) as tar:
    tar.extractall(COPY, filter="data")

PAGE = COPY / "docs/source/reference/okf-schema-vs-spec.md"
original = PAGE.read_bytes().decode("utf-8")


def pytest(*extra):
    result = subprocess.run(
        [PY, "-m", "pytest", "tests/test_public_specs.py", "-p", "no:cacheprovider", "-q",
         "-n", "0", "--no-cov", *extra],
        cwd=COPY, capture_output=True, encoding="utf-8", errors="replace",
    )
    keep = [l for l in result.stdout.split("\n")
            if l.startswith("FAILED") or " passed" in l or " failed" in l or l.startswith("E  ")]
    print("  exit", result.returncode)
    for line in keep[-8:]:
        print("  ", line[:220].replace(str(COPY), "<copy>").replace(COPY.as_posix(), "<copy>"))
    if result.returncode not in (0, 1):
        print(result.stdout[-1500:], result.stderr[-1500:])


print("== unchanged copy, whole file")
pytest()


def mutate(label, old, new):
    text = original.replace("\r\n", "\n")
    assert text.count(old) >= 1, old
    PAGE.write_bytes(text.replace(old, new, 1).encode("utf-8"))
    print(f"== {label}: {old!r} -> {new!r}")
    pytest()
    PAGE.write_bytes(original.encode("utf-8"))


mutate("one word of a quotation", "> OKF does not register type values", "> OKF does not record type values")
mutate("a section number 99", "(§12). `okf_version`", "(§99). `okf_version`")
mutate("one code removed", "W23 (§5.4), W24 (§12).", "W23 (§5.4).")
mutate("extra: one stricter row removed", "| W8 | The legacy", "| x | The legacy")
mutate("extra: quotation under the wrong section", "The text of OKF 0.3 §6.1:", "The text of OKF 0.3 §6.2:")
shutil.rmtree(COPY)
print("copy removed:", not COPY.exists())
