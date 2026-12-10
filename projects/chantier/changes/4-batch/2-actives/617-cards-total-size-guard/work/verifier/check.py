"""Verifier of CR-617: measures, help text before and after, and the totals test on scratch copies.

usage: <worktree venv python> -B check.py <worktree> <scratch folder> <evidence folder>
Copies are made with `git archive` under <scratch folder>/v and removed at the end.
"""

import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

wt, scratch, evidence = (Path(a) for a in sys.argv[1:4])
BASE, HEAD, OLD = "a80a694e", "db66052", "511b6e37"
REF = "skills/chantier/references"
TESTS = "skills/chantier/scripts/cli/tests"
work = scratch / "v"
evidence.mkdir(parents=True, exist_ok=True)


def git(*args):
    return subprocess.run(["git", "-C", str(wt), *args], check=True, capture_output=True).stdout


def lf(data):
    return len(data.replace(b"\r\n", b"\n"))


SIZES: dict = {}


def measure(rev, folder):
    entries = [e.split("\t", 1) for e in git("ls-tree", "-r", "-z", rev, "--", folder).decode().split("\0") if e]
    shas = [meta.split()[2] for meta, _ in entries]
    missing = sorted(set(shas) - set(SIZES))
    if missing:
        out = subprocess.run(["git", "-C", str(wt), "cat-file", "--batch"], input="\n".join(missing).encode() + b"\n",
                             check=True, capture_output=True).stdout
        pos = 0
        for sha in missing:
            nl = out.index(b"\n", pos)
            n = int(out[pos:nl].split()[2])
            SIZES[sha] = lf(out[nl + 1 : nl + 1 + n])
            pos = nl + 1 + n + 1
    return sum(SIZES[x] for x in shas), len(shas)


def disk(root, folder):
    files = [p for p in (root / folder).rglob("*") if p.is_file()]
    return sum(lf(p.read_bytes()) for p in files), len(files)


print("== 1. measures (LF bytes, from git blobs)")
m = {}
for rev in ("v0.16.0", OLD, BASE, HEAD):
    t, r = measure(rev, f"{REF}/topics"), measure(rev, REF)
    m[rev] = (t[0], r[0])
    print(f"{rev}: topics {t[0]:,} ({t[1]} files); references {r[0]:,} ({r[1]} files); outside topics {r[0] - t[0]:,}")
t, r = disk(wt, f"{REF}/topics"), disk(wt, REF)
print(f"worktree disk: topics {t[0]:,} ({t[1]} files); references {r[0]:,} ({r[1]} files)")
print(f"larger than at {OLD}: topics +{m[HEAD][0] - m[OLD][0]:,}; references +{m[HEAD][1] - m[OLD][1]:,}")
print(f"margins to 362,000 / 679,900: {362_000 - m[HEAD][0]} / {679_900 - m[HEAD][1]}")

print(f"\n== 2. references delta per commit, {OLD}..{HEAD}")
for line in git("log", "--reverse", "--format=%h %s", f"{OLD}..{HEAD}", "--", REF).decode().splitlines():
    c = line.split()[0]
    d_t = measure(c, f"{REF}/topics")[0] - measure(f"{c}~1", f"{REF}/topics")[0]
    d_r = measure(c, REF)[0] - measure(f"{c}~1", REF)[0]
    print(f"{d_t:+7,} topics {d_r:+7,} references  {line}")

print("\n== 3. topics.json review_by keys")
raw = {}
for rev in (BASE, HEAD):
    raw[rev] = json.loads(git("show", f"{rev}:{REF}/topics.json"))
    marks = [t["review_by"] for t in raw[rev]["topics"].values() if "review_by" in t]
    print(f"{rev}: {len(raw[rev]['topics'])} topics, {len(marks)} with review_by", {v: marks.count(v) for v in set(marks)})
stripped = json.loads(json.dumps(raw[BASE]))
for topic in stripped["topics"].values():
    topic.pop("review_by", None)
print("base minus review_by == head:", stripped == raw[HEAD])


def extract(rev, name):
    dest = work / name
    data = git("archive", "--format=tar", rev, "pyproject.toml", "skills/chantier")
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        tar.extractall(dest, filter="data")
    return dest


def env_for(root):
    env = {k: v for k, v in os.environ.items() if not k.startswith("CHANTIER") and k != "VIRTUAL_ENV"}
    env["PYTHONPATH"] = str(root / "skills/chantier/scripts/cli/src")
    env["PYTHONUTF8"] = "1"
    return env


DUMP = r"""
import contextlib, io, json, sys
import chantier
from chantier.cli import main
from chantier.commands.help import load_topics
out = {"__source__": chantier.__file__}
for host in ("claude", "copilot", "t3code"):
    for args in [["help"]] + [["help", n] for n in load_topics()]:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            code = main(args + ["--host", host])
        out[" ".join(args) + " --host " + host] = [code, buf.getvalue()]
json.dump(out, sys.stdout)
"""


def pytest(root, *select):
    done = subprocess.run(
        [sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "--tb=short", *select],
        cwd=root, capture_output=True, text=True, encoding="utf-8",
        env=env_for(root),
    )
    return done.returncode, done.stdout + done.stderr


try:
    if work.exists():
        shutil.rmtree(work)
    base, head = extract(BASE, "base"), extract(HEAD, "head")

    print(f"\n== 4. help output, {BASE} against {HEAD}")
    dumps = {}
    for label, root in (("base", base), ("head", head)):
        done = subprocess.run([sys.executable, "-B", "-c", DUMP], cwd=root, env=env_for(root),
                              capture_output=True, text=True, encoding="utf-8", check=True)
        dumps[label] = json.loads(done.stdout)
        src = Path(dumps[label].pop("__source__"))
        print(f"{label}: chantier imported from the {label} copy: {src.is_relative_to(root)}")
    b, h = dumps["base"], dumps["head"]
    print("calls:", len(b), len(h), "; same set:", set(b) == set(h))
    print("calls with a non-zero exit:", [k for k in h if h[k][0] != 0])
    print("calls whose exit or text differ:", [k for k in h if b.get(k) != h[k]])
    for host in ("claude", "copilot", "t3code"):
        key = f"help session-shell --host {host}"
        print(f"{key}: exit {h[key][0]}, {len(h[key][1].encode())} bytes, identical: {b[key] == h[key]}")
    (evidence / "help-session-shell-a80a694e.txt").write_text(b["help session-shell --host t3code"][1], encoding="utf-8", newline="\n")
    (evidence / "help-session-shell-db66052.txt").write_text(h["help session-shell --host t3code"][1], encoding="utf-8", newline="\n")
    for host in ("claude", "copilot", "t3code"):
        print(f"help cr-path --host {host}: {len(h[f'help cr-path --host {host}'][1].encode()):,} bytes (under 11,000)")

    topics_test = f"{TESTS}/test_help_topics.py"
    node = f"{topics_test}::test_the_cards_stay_within_their_totals"
    page = head / REF / "topics" / "lease.md"
    original = page.read_bytes()

    def totals(label):
        t, r = disk(head, f"{REF}/topics")[0], disk(head, REF)[0]
        code, out = pytest(head, node)
        keep = [x for x in out.splitlines() if "past its figure" in x and x.startswith("E") and "assert not" not in x
                or " passed" in x or " failed" in x and x.endswith("s")]
        print(f"-- {label}: topics {t:,}, references {r:,}, exit {code}", *keep, sep="\n")
        return out

    def grow(to):
        page.write_bytes(original)
        page.write_bytes(original + b"x" * (to - disk(head, f"{REF}/topics")[0]))

    print("\n== 5. totals test on a copy of the head's tree (topics/lease.md grown)")
    totals("copy as it is")
    grow(361_930 + 1)
    totals("one byte added (inside the margin)")
    grow(362_000)
    totals("topics at its figure (references then past its own)")
    grow(362_001)
    out = totals("topics one byte past TOPICS_TOTAL")
    (evidence / "totals-test-one-byte-past.txt").write_text(out.replace(str(head), "<copy>"), encoding="utf-8", newline="\n")
    page.write_bytes(original + b"x" * 58)
    totals("58 bytes added")
    page.write_bytes(original)
    extra = head / REF / "hosts" / "zz-extra.txt"
    extra.write_bytes(b"x" * 59)
    totals("59 bytes added outside topics/")
    extra.unlink()
    for p in (head / REF).rglob("*"):
        if p.is_file():
            p.write_bytes(p.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
    totals("every file of references/ rewritten with CRLF")
    shutil.rmtree(head)
    head = extract(HEAD, "head")

    print("\n== 6. the mark put back on one topic of the copy")
    path = head / REF / "topics.json"
    data = json.loads(path.read_text("utf-8"))
    data["topics"]["session-shell"]["review_by"] = "0.16.0"
    path.write_text(json.dumps(data), encoding="utf-8")
    code, out = pytest(head, f"{topics_test}::test_a_shipped_topic_holds_its_three_keys_only")
    print("exit", code, *[x for x in out.splitlines() if x.startswith("E ") or " failed" in x or " passed" in x], sep="\n")

    print(f"\n== 7. the head's two new tests on the previous code ({BASE} with the head's test file)")
    shutil.copyfile(wt / topics_test, base / topics_test)
    code, out = pytest(base, node, f"{topics_test}::test_a_shipped_topic_holds_its_three_keys_only")
    print("exit", code, *[x[:200] for x in out.splitlines() if x.startswith("E ") and "assert" not in x or " failed" in x or " passed" in x], sep="\n")
finally:
    shutil.rmtree(work, ignore_errors=True)
    print("\nscratch copies removed:", not work.exists())

print("\n== 8. the head's changed tests, in the worktree")
code, out = pytest(
    wt,
    f"{TESTS}/test_help_topics.py::test_the_cards_stay_within_their_totals",
    f"{TESTS}/test_help_topics.py::test_a_shipped_topic_holds_its_three_keys_only",
    f"{TESTS}/test_help_topics.py::test_the_audit_and_description_pages_are_in_their_cards",
    f"{TESTS}/test_help_topics.py::test_every_topic_resolves_on_every_host",
    f"{TESTS}/test_help_pages.py::test_prepared_topics_are_refused",
    f"{TESTS}/test_help_pages.py::test_prepared_host_map_reading_is_resolved_per_host",
    f"{TESTS}/test_cr_path.py::test_the_driver_path_is_one_page_under_its_ceiling",
    "--durations=0",
)
print("exit", code)
print(out)
