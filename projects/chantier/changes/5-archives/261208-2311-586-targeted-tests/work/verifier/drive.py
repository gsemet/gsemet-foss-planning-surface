"""Verifier: change sets in the scratch clone, `just test-changed <head> --list` for real, compared
with `selected(..., "imports")` of CR-580's 02-analyse.py at the same head."""

import importlib.util
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
CR = HERE.parents[1]
CLONE = CR / "work" / "scratch" / "w"
ANALYSE = CR.parent / "580-cr-dev-speed" / "experiments" / "02-analyse.py"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


A = load("analyse", ANALYSE)
T, S = A.TESTS, A.SRC


def git(*args):
    return subprocess.run(
        ["git", "-C", str(CLONE), "-c", "user.name=v", "-c", "user.email=v@invalid", *args],
        capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout.strip()


HEAD = git("rev-parse", "HEAD")


def listed(base):
    done = subprocess.run(
        ["just", "test-changed", base, "--list"],
        cwd=CLONE, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    lines = done.stdout.splitlines()
    return done.returncode, lines[0] if lines else done.stderr, set(lines[1:])


def touch(path, text="\n# verifier\n"):
    with (CLONE / path).open("a", encoding="utf-8", newline="\n") as f:
        f.write(text)


def reset():
    git("reset", "-q", "--hard", HEAD)
    git("clean", "-qfd")


def expected(paths):
    files = A.test_files(CLONE)
    return {f"{T}/{n.split('/', 1)[1]}" for n in A.selected(files, paths, "imports")}


def case(label, paths, make):
    reset()
    make()
    code, line, got = listed(HEAD)
    want = expected(paths)
    print(f"== {label}\n   paths: {paths}\n   exit {code}: {line}")
    print(f"   script {len(got)}, analyse {len(want)}, equal: {got == want}")
    for p in sorted(got - want):
        print(f"   only script: {p.rsplit('/', 1)[1]}")
    for p in sorted(want - got):
        print(f"   only analyse: {p.rsplit('/', 1)[1]}")
    (HERE / "evidence" / f"list-{label.split(':')[0]}.txt").write_text(
        line + "\n" + "".join(p + "\n" for p in sorted(got)), encoding="utf-8", newline="\n")
    return got, want


def commit():
    git("add", "-A")
    git("commit", "-qm", "verifier")


module = f"{S}/near_misses.py"
helper = f"{T}/forge_world.py"
card = "skills/chantier/references/coder.md"
print(f"head {HEAD}")
case("A: one source module (unstaged)", [module], lambda: touch(module))
case("B: one tests helper (staged)", [helper], lambda: (touch(helper), git("add", helper)))
case("C: one card only (committed)", [card], lambda: (touch(card), commit()))

# a deleted module: the one intended difference
gone, _ = case("D: deleted module (committed)", [module], lambda: (git("rm", "-q", module), commit()))
print(f"   importer test_near_misses.py selected by script: {f'{T}/test_near_misses.py' in gone}")

new = f"{S}/near_misses_v.py"
moved, _ = case("E: renamed module (staged), both names", [module, new],
                lambda: git("mv", module, new))
print(f"   importer of the old name selected: {f'{T}/test_near_misses.py' in moved}")

fresh = f"{T}/test_zz_verifier_new.py"
untracked, _ = case("F: untracked test file", [fresh],
                    lambda: touch(fresh, "from chantier import near_misses\n"))
print(f"   the untracked file itself selected: {fresh in untracked}")

# the base moved on after the branch point: its own commits are not the change
reset()
git("checkout", "-q", "-b", "v-base")
touch("uv.lock", "\n# base only\n")
commit()
git("checkout", "-q", "--detach", HEAD)
code, line, got = listed("v-base")
print(f"== G: base ahead by a uv.lock commit, nothing changed here\n   exit {code}: {line}")
git("branch", "-qD", "v-base")

for label, path in (("H: pyproject.toml", "pyproject.toml"), ("I: conftest.py", f"{T}/conftest.py"),
                    ("J: package __init__", f"{S}/__init__.py")):
    case(label, [path], lambda p=path: touch(p))
reset()

# in-process, over every file at head and the file lists of the last 400 commits
C = load("changed", CLONE / "scripts" / "changed_tests.py")
tracked = git("ls-files").splitlines()
history = git("log", "-400", "--no-renames", "--name-only", "--pretty=format:@@").split("@@")
sets = [[p] for p in tracked] + [h.split() for h in history if h.split()]
files = A.test_files(CLONE)
import functools
C.imported = functools.cache(C.imported)  # the tree does not change during the sweep
differ, deleted_only, other = 0, 0, []
for paths in sets:
    got = set(C.select(CLONE, set(paths))[0])
    want = {f"{T}/{n.split('/', 1)[1]}" for n in A.selected(files, paths, "imports")}
    if got == want:
        continue
    differ += 1
    # the script minus the paths that are modules no longer on disk
    kept = {p for p in paths
            if not (p.startswith(S + "/") and p.endswith(".py") and not (CLONE / p).exists())}
    if kept != set(paths) and set(C.select(CLONE, kept)[0]) == want and want <= got:
        deleted_only += 1
    else:
        other.append((paths, sorted(got ^ want)))
print(f"== in-process: {len(sets)} change sets ({len(tracked)} single files, "
      f"{len(sets) - len(tracked)} commits); differ {differ}, explained by a deleted module "
      f"{deleted_only}, other {len(other)}")
for paths, diff in other[:15]:
    print("   other:", paths[:6], "->", len(diff), [d.rsplit('/', 1)[1] for d in diff][:5])
