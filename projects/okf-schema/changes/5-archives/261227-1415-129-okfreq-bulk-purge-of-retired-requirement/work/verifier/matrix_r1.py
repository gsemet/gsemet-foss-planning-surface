"""Matrix probe of CR-129, round 1: C19 and the Windows half of C20, through the real CLI."""

from __future__ import annotations

import hashlib
import json
import locale
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent / "scratch"
OKFREQ = str(Path(sys.executable).with_name("okfreq.exe"))
SYSTEM_TEMP = Path(tempfile.gettempdir())
#: These commands take PATH as an argument, not as --path.
POSITIONAL = ("update-coverage", "lint", "validate", "trace")

LOG: list[str] = []
FAILS: list[str] = []


def clean(text: str) -> str:
    """Replace every home, scratch and temporary path with a placeholder."""
    projects = sorted((p for p in SCRATCH.glob("*/*") if p.is_dir()), key=lambda p: -len(str(p)))
    pairs = [(p, "<project>") for p in projects]
    pairs += [(SCRATCH, "<scratch>"), (SYSTEM_TEMP, "<temp>"), (Path.home(), "<home>")]
    for path, name in pairs:
        for form in (str(path).replace("\\", "\\\\"), str(path), path.as_posix()):
            text = text.replace(form, name)
    return text


def say(line: str = "") -> None:
    LOG.append(clean(line))


def check(cell: str, label: str, ok: bool) -> None:
    say(f"  check: {label}: {'yes' if ok else 'NO'}")
    if not ok:
        FAILS.append(f"{cell}: {label}")


def cli(*args: str, env: dict[str, str] | None = None):
    return subprocess.run(
        [OKFREQ, *args], capture_output=True, text=True, encoding=locale.getpreferredencoding(False), errors="replace",
        env=env,
    )


def run(project: Path, *args: str, env: dict[str, str] | None = None):
    positional = args[0] in POSITIONAL
    where = [str(project)] if positional else ["--path", str(project)]
    done = cli(*args, *where, env=env)
    say(f"$ okfreq {' '.join(args)} {'' if positional else '--path '}<project>")
    for name, stream in (("", done.stdout), ("stderr| ", done.stderr)):
        for line in stream.rstrip().splitlines():
            say(f"{name}{line}")
    say(f"[exit {done.returncode}]")
    return done


def snapshot(project: Path) -> dict[str, str]:
    """Every file (hash and read-only bit) and every folder of the project."""
    found = {}
    for path in sorted(project.rglob("*")):
        key = path.relative_to(project).as_posix()
        if path.is_dir():
            found[key + "/"] = "dir"
        else:
            readonly = "" if os.access(path, os.W_OK) else " readonly"
            found[key] = hashlib.sha256(path.read_bytes()).hexdigest() + readonly
    return found


def differences(before: dict[str, str], after: dict[str, str]) -> list[str]:
    return sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))


class Base:
    """A project made with the CLI: 001 superseded by 002, 003 deprecated, 004 archived."""

    def __init__(self, folder: Path, field: str, verbs: tuple[str, str, str]) -> None:
        self.folder, self.field, self.verbs = folder, field, verbs
        self.project = folder / "base"
        cell = f"{folder.name}/base"
        self.project.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(self.project)], check=True)
        say(f"## {cell}")
        init = cli("init", str(self.project))
        say("$ okfreq init <project>")
        assert init.returncode == 0, init.stderr
        bundle = self.project / ".agents" / "requirements"
        self.bundle_name = bundle.relative_to(self.project).as_posix()

        # The project's own settings: the field, the keywords and the value "archived".
        config = bundle / "config.yml"
        text = config.read_text(encoding="utf-8")
        for old, new in zip(("@implements_req", "@tests_req", "@accepts_req"), verbs):
            text = text.replace(f"'{old}'", f"'{new}'")
        text = text.replace("field: req_lifecycle", f"field: {field}")
        config.write_bytes(text.encode())
        for schema in (bundle / "tiers" / "_schema").glob("*.yaml"):
            text = schema.read_text(encoding="utf-8").replace("req_lifecycle", field)
            text = text.replace("    - superseded\n", "    - superseded\n    - archived\n")
            line = "      superseded: deprecated" + chr(10)
            text = text.replace(line, line + "      archived: deprecated" + chr(10))
            schema.write_bytes(text.encode())
        for line in config.read_text(encoding="utf-8").splitlines():
            if any(k in line for k in ("field:", "implements:", "tests:", "accepts:")):
                say(f"config.yml| {line}")

        common = ("--description", "The tool SHALL export a report.", "--project", "demo")
        assert run(self.project, "new", "strs", "Export of a report", *common,
                   "--user-need", "A user needs a report.").returncode == 0
        parent = next((bundle / "tiers" / "strs").rglob("StRS-*.md")).stem
        for title in ("Old export", "New export", "Dropped export", "Shelved export"):
            assert run(self.project, "new", "swrs", title, *common,
                       "--derives-from", parent).returncode == 0
        files = sorted((bundle / "tiers" / "swrs").rglob("SwRS-*.md"))
        self.files = {p.stem[-3:]: p.relative_to(self.project).as_posix() for p in files}
        self.ids = {p.stem[-3:]: p.stem for p in files}
        assert run(self.project, "supersede", self.ids["001"], self.ids["002"],
                   "--yes").returncode == 0
        assert run(self.project, "archive", self.ids["003"], "--yes").returncode == 0
        shelved = self.project / self.files["004"]
        data = shelved.read_bytes()
        assert data.count(f"{field}: draft".encode()) == 1
        shelved.write_bytes(data.replace(f"{field}: draft".encode(), f"{field}: archived".encode()))
        say(f"(hand edit: {self.ids['004']} {field}: draft -> archived; no command writes it)")
        for command in ("update-coverage", "lint", "validate"):
            check(cell, f"{command} exits 0", run(self.project, command).returncode == 0)
        for key, name in self.files.items():
            text = (self.project / name).read_text(encoding="utf-8")
            line = next(x for x in text.splitlines() if x.startswith(f"{field}:"))
            say(f"{self.ids[key]}| {line}")
        say()

    def copy(self, name: str) -> Path:
        target = self.folder / name
        shutil.copytree(self.project, target)
        return target


def purged_cell(base: Base) -> None:
    cell = f"{base.folder.name}/p"
    say(f"## {cell}: superseded and deprecated without marker, archived kept")
    project = base.copy("p")
    before = snapshot(project)
    preview = run(project, "purge")
    check(cell, "preview exits 0 and changes nothing",
          preview.returncode == 0 and snapshot(project) == before)
    done = run(project, "purge", "--yes")
    check(cell, "purge --yes exits 0", done.returncode == 0)
    for key in ("001", "002", "003", "004"):
        exists = (project / base.files[key]).exists()
        say(f"  {base.ids[key]} file exists after: {exists}")
        check(cell, f"{key} {'gone' if key in ('001', '003') else 'there'}",
              exists == (key in ("002", "004")))
    after = snapshot(project)
    check(cell, "archived requirement byte-identical",
          before[base.files["004"]] == after.get(base.files["004"]))
    bundle = project / base.bundle_name
    mapping = next((bundle / "mappings").glob("purge-*.yml"))
    say(f"{mapping.name}:")
    for line in mapping.read_text(encoding="utf-8").splitlines():
        say(f"  {line}")
    retired = [x for x in (bundle / "config.yml").read_text(encoding="utf-8").splitlines()
               if "retired_ids" in x or base.ids["001"] in x or base.ids["003"] in x]
    for line in retired:
        say(f"config.yml| {line}")
    check(cell, "both IDs in retired_ids",
          base.ids["001"] in str(retired) and base.ids["003"] in str(retired))
    say("changed paths: " + ", ".join(differences(before, after)))
    for command in ("update-coverage", "lint", "validate"):
        check(cell, f"after the purge, {command} exits 0", run(project, command).returncode == 0)
    say()


def marker_cell(base: Base, name: str, key: str, verb: int, folder: str) -> None:
    cell = f"{base.folder.name}/{name}"
    keyword = base.verbs[verb]
    state = {"001": "superseded", "003": "deprecated"}[key]
    counted = (verb == 0) == (folder == "src")
    say(f"## {cell}: {state}, {keyword} in {folder}/ ({'counted' if counted else 'NOT counted'} there)")
    project = base.copy(name)
    marker = project / folder / ("m.py" if folder == "src" else "test_m.py")
    marker.parent.mkdir(exist_ok=True)
    marker.write_bytes(f"# sample\n\n# {keyword} {base.ids[key]}\n".encode())
    shown = marker.relative_to(project).as_posix()
    trace = cli("trace", "--json", str(project))
    counts = json.loads(trace.stdout)["marker_counts"][base.ids[key]]
    say(f"okfreq trace --json marker_counts[{base.ids[key]}]: {json.dumps(counts, sort_keys=True)}")
    total = sum(n for verb_counts in counts.values() for n in verb_counts["files"].values())
    check(cell, f"the trace counts this marker: {'yes' if counted else 'no'}", total == int(counted))
    before = snapshot(project)
    for args in (("purge",), ("purge", "--yes")):
        done = run(project, *args)
        label = " ".join(args)
        check(cell, f"{label}: exit 1", done.returncode == 1)
        check(cell, f"{label}: names {shown}:3",
              f"cannot purge {base.ids[key]} " in done.stderr
              and f"markers in {shown}:3" in done.stderr)
        changed = differences(before, snapshot(project))
        check(cell, f"{label}: project byte-identical ({len(before)} entries)", not changed)
    say()


def default_keyword_cell(base: Base) -> None:
    cell = f"{base.folder.name}/old-kw"
    say(f"## {cell}: custom keywords; a default @implements_req line is not a marker")
    project = base.copy("old-kw")
    marker = project / "src" / "m.py"
    marker.parent.mkdir(exist_ok=True)
    marker.write_bytes(f"# sample\n\n# @implements_req {base.ids['001']}\n".encode())
    done = run(project, "purge", "--yes")
    check(cell, "purged, the line only listed", done.returncode == 0
          and f"src/m.py:3: {base.ids['001']}" in done.stdout
          and not (project / base.files["001"]).exists())
    say()


def c19(name: str, field: str, verbs: tuple[str, str, str]) -> None:
    base = Base(SCRATCH / name, field, verbs)
    purged_cell(base)
    names = ("i", "t", "a")
    for key, state in (("001", "s"), ("003", "d")):
        for verb, home in enumerate(("src", "tests", "tests")):
            marker_cell(base, f"{state}-{names[verb]}", key, verb, home)
        for verb, home in enumerate(("tests", "src", "src")):
            marker_cell(base, f"{state}-u{names[verb]}", key, verb, home)
    if field != "req_lifecycle":
        default_keyword_cell(base)


def temporary_copies(temp: Path) -> set[str]:
    return {p.name for p in temp.glob("okfreq-purge-*")}


def c20() -> None:
    folder = SCRATCH / "c20-windows"
    base = Base(folder, "req_lifecycle", ("@implements_req", "@tests_req", "@accepts_req"))
    temp = folder / "tmp"
    temp.mkdir()
    env = {**os.environ, "TEMP": str(temp), "TMP": str(temp), "TMPDIR": str(temp)}
    seen = subprocess.run(
        [sys.executable, "-c", "import tempfile; print(tempfile.gettempdir())"],
        capture_output=True, text=True, env=env,
    ).stdout.strip()
    say(f"temporary folder of the CLI runs: {seen}")
    check("c20", "the CLI's temporary folder is the dedicated one", Path(seen) == temp)

    for name, kind, key in (
        ("h1", "held", "001"), ("h3", "held", "003"),
        ("r1", "readonly", "001"), ("r3", "readonly", "003"),
    ):
        cell = f"c20-windows/{name}"
        order = "first" if key == "001" else "after 001"
        say(f"## {cell}: {base.ids[key]} {kind}, deleted {order}")
        project = base.copy(name)
        target = project / base.files[key]
        other = project / base.files["001"]
        holder = None
        if kind == "held":
            holder = open(target, "rb")  # noqa: SIM115 - held while the CLI runs
            say("(this process holds the file with Python open(file, 'rb') during the run)")
        else:
            os.chmod(target, stat.S_IREAD)
            say("(os.chmod(file, stat.S_IREAD) before the run)")
        before = snapshot(project)
        inode = other.stat().st_ino
        system_before = temporary_copies(SYSTEM_TEMP)
        done = run(project, "purge", "--yes", env=env)
        after = snapshot(project)
        say(f"  file ID of {base.ids['001']} changed (deleted, then put back): "
            f"{other.exists() and other.stat().st_ino != inode}")
        say(f"  differences after the run: {differences(before, after) or 'none'}")
        new = sorted(temporary_copies(SYSTEM_TEMP) - system_before)
        say(f"  new okfreq-purge-* in the system temporary folder: {new or 'none'}")
        left = sorted(p.name for p in temp.iterdir())
        say(f"  entries left in the run's temporary folder: {left or 'none'}")
        if kind == "readonly":
            say(f"  {base.ids[key]} still read-only: {not os.access(target, os.W_OK)}")
        check(cell, "exit 1", done.returncode == 1)
        check(cell, "says Nothing was changed.", "Nothing was changed." in done.stderr)
        check(cell, f"same bytes, files, folders, read-only bits ({len(before)} entries)",
              before == after)
        check(cell, "no okfreq-purge-* left", not temporary_copies(temp) and not new)
        if holder:
            holder.close()
        else:
            os.chmod(target, stat.S_IREAD | stat.S_IWRITE)
        say(f"(the file is {'closed' if holder else 'writable again'}; same command)")
        again = run(project, "purge", "--yes", env=env)
        check(cell, "then succeeds, so the failure came from that file",
              again.returncode == 0 and not target.exists())
        say()


def main() -> None:
    wanted = sys.argv[1]
    if wanted == "c19-default":
        c19(wanted, "req_lifecycle", ("@implements_req", "@tests_req", "@accepts_req"))
    elif wanted == "c19-custom":
        c19(wanted, "req_state", ("@realises_need", "@checks_need", "@accepts_need"))
    else:
        c20()
    say(f"FAILED checks: {len(FAILS)}")
    for item in FAILS:
        say(f"  {item}")
    (HERE / f"matrix-r1-{wanted}.log").write_bytes(("\n".join(LOG) + "\n").encode("utf-8"))
    print(f"{wanted}: {sum('  check: ' in x for x in LOG)} checks, {len(FAILS)} failed")
    for item in FAILS:
        print("  " + clean(item))


if __name__ == "__main__":
    main()
