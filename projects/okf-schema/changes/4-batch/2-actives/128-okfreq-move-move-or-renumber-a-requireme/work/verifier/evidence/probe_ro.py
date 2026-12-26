"""A write refused by a read-only file (attrib +R), and the "target file exists" refusal."""

import os
import shutil
import stat
import subprocess
import uuid

from probe_lib import CORE, EXPORT, TMP, V, build, changed, commit, leftovers, run, say, snap


def rmtree(folder):
    def writable(function, path, _):
        os.chmod(path, stat.S_IWRITE)
        function(path)

    shutil.rmtree(folder, onexc=writable)


ref = V / "ref2"
if ref.exists():
    rmtree(ref)
ref.mkdir()
subprocess.run(["git", "init", "-q", str(ref)], check=True)
run(ref, "init", "requirements", show=False)
build(ref)
commit(ref)
for folder in TMP.glob("okfreq-move-*"):
    rmtree(folder)
one = ["move", f"{CORE}-001", "--scope", "export", "--path", "requirements"]

say("--- target file exists (a file of another scope's ID at the target path)")
source = ref / f"requirements/tiers/swrs/core/{CORE}-002.md"
target = ref / f"requirements/tiers/swrs/export/{EXPORT}-002.md"
data = source.read_bytes()
old_uuid = next(l for l in data.split(b"\n") if l.startswith(b"uuid: ")).rstrip(b"\r")
target.write_bytes(data.replace(f"id: {CORE}-002".encode(), f"id: {CORE}-009".encode())
                   .replace(old_uuid, f"uuid: {uuid.uuid4()}".encode()))
before = snap(ref)
for extra in ([], ["--yes"]):
    code, out, err = run(ref, *one, *extra, show=False)
    say(f"{extra}: exit {code}, stdout {out!r}, stderr {err!r}, changed {changed(before, snap(ref))}")
target.unlink()

for name in ("src/export.py", "requirements/config.yml", f"requirements/tiers/swrs/core/{CORE}-001.md"):
    say(f"--- read-only {name}")
    path = ref / name
    before = snap(ref)
    os.chmod(path, stat.S_IREAD)
    run(ref, *one, "--yes")
    os.chmod(path, stat.S_IWRITE)
    say(f"changed: {changed(before, snap(ref))}")
    for folder in leftovers():
        kept = [(f.name, "writable" if os.access(f, os.W_OK) else "read-only") for f in sorted((TMP / folder).iterdir())]
        say(f"left in the temporary folder: {folder}: {kept}")
    for folder in TMP.glob("okfreq-move-*"):
        rmtree(folder)
    for extra_name in changed(before, snap(ref)):
        extra_file = ref / extra_name
        if extra_name not in before and extra_file.is_file():
            say(f"{extra_name} is read-only: {not os.access(extra_file, os.W_OK)}")
            os.chmod(extra_file, stat.S_IWRITE)
            extra_file.unlink()
