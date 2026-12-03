"""CR-568 verifier: the other claims, on the clones ev.py left. Run with `python -I`."""

import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
HEAD, BASE = "33a8fb0f69a05d7b5b9686a47a96272c65476974", "c5844541237222d0de0d94b7aa250bea019b1c4c"
sys.argv = [sys.argv[0], "unused", HEAD, BASE]
import ev  # noqa: E402

V, run, say, expect = ev.V, ev.run, ev.say, ev.expect
TEST = "skills/chantier/scripts/cli/tests/test_launch_modes.py"

say("## CACHEDIR.TAG: a `.git` source root with the tag on it, or above it, builds a copy")
k = V / "k"
run("git", "-C", k.as_posix(), "status", "--short", "--ignored")
for where in (k, V):
    tag = where / "CACHEDIR.TAG"
    assert not tag.exists()
    tag.write_text("Signature: 8a477f597d28d172789f06886806bc55\n", encoding="ascii")
    try:
        say(f"# CACHEDIR.TAG written in {where.as_posix()} (.git at the root: {(k / '.git').exists()})")
        names = ev.wheel(k, "wk", "--wheel")
    finally:
        tag.unlink()
    pth = [n for n in names if n.endswith(".pth")]
    inside = sum(n.startswith("chantier/") for n in names)
    say(f"package files: {inside}; .pth files: {pth}")
    expect("a copy, no .pth", inside > 500 and not pth)
names = ev.wheel(k, "wk", "--wheel")
expect("tag removed: the path again", "_chantier_checkout.pth" in names
       and not any(n.startswith("chantier/") for n in names))
_, status, _ = run("git", "-C", k.as_posix(), "status", "--short")
expect("the builds changed no file git sees", status == "")

say()
say("## Rebuild only on pyproject.toml: an edit of the hook or of a source file builds nothing")
x = V / "x"
hook = x / "scripts" / "hatch_build.py"
hook.write_bytes(hook.read_bytes() + b"# edited\n")
say("# append a comment to <v>/x/scripts/hatch_build.py")
ev.edit(x, "third!!")
code, out, err = run("uvx", "--from", x.as_posix(), "chantier", "--skill",
                     (x / "skills" / "chantier").as_posix(), "help", lines=1)
say(f"  stderr: {err!r}")
expect("no build, the edit served", code == 0 and "Building" not in err
       and out.startswith("topics third!!: "))

say()
say("## Which build, and where later files come from")
probe = ("from chantier.hub import state; from chantier.declare.serve import SHIPPED_UI; "
         "print(state.build_source()); print(SHIPPED_UI.as_posix())")
_, checkout, _ = run("uvx", "--from", (V / "a").as_posix(), "python", "-c", probe)
_, copy, _ = run("uvx", "--from", (V / "n").as_posix(), "python", "-c", probe)
expect("a checkout's plugin build reads the checkout (build source and web client files); a "
       "plugin copy is another build",
       checkout.splitlines()[0].startswith((V / "a").as_posix())
       and checkout.splitlines()[1].startswith((V / "a").as_posix())
       and copy.splitlines()[0] != checkout.splitlines()[0] and "site-packages" in copy)

say()
say("## The changed test: passes at the head, fails on the previous texts")
a, b = V / "a", V / "b"
c1, _, _ = run("uv", "run", "--no-sync", "--project", a.as_posix(), "pytest", (a / TEST).as_posix(),
               "-q", "-p", "no:cacheprovider", cwd=a, lines=4)
shutil.copyfile(a / TEST, b / TEST)
say("# the head's test_launch_modes.py copied over the base clone's (<v>/b)")
c2, out, _ = run("uv", "run", "--no-sync", "--project", b.as_posix(), "pytest",
                 (b / TEST).as_posix(), "-q", "-p", "no:cacheprovider", cwd=b, lines=0)
for ln in out.splitlines()[-4:]:
    say(f"  {ln[:200]}")
expect("head passes, base fails", c1 == 0 and c2 == 1)

say()
say("## The mechanism sentence only: an `import` .pth line, the hook's own format, on 3.11 with a "
    "space and an accent in the path")
folder, site = V / "é b", V / "sd"
folder.mkdir(exist_ok=True)
site.mkdir(exist_ok=True)
(folder / "probe_mod.py").write_text("WHERE = 'read'\n", encoding="utf-8")
line = f"import sys; sys.path.append({str(folder)!a})\n"
(site / "probe.pth").write_text(line, encoding="ascii")
say(f"  <v>/sd/probe.pth: {line.strip()}")
code, out, err = run("uv", "run", "--no-project", "--python", "3.11", "python", "-I", "-c",
                     "import sys, site; site.addsitedir(sys.argv[1]); import probe_mod; "
                     "print(sys.version.split()[0], probe_mod.WHERE)", site.as_posix(), err_lines=2)
expect("read on 3.11", code == 0 and out.endswith("read") and out.startswith("3.11"))

(V / "claims.log").write_bytes(("\n".join(ev.LOG) + "\n").encode("utf-8"))
