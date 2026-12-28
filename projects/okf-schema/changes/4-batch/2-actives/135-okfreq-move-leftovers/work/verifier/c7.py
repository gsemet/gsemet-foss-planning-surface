"""C7: folder of copies that cannot be removed, for move and purge, success and rolled back."""

from lib import BASE_SRC, WORK, fresh, project, run, set_lifecycle, show, tree

WRAPPER = WORK / "verifier" / "hold_copies.py"


def prepared(name, command):
    folder = project(name)
    if command == "purge":
        r = run("head", ["supersede", "SwRS-default-002", "SwRS-default-001", "--yes", "--path", str(folder)])
        assert r.returncode == 0, r.stderr
    return folder


def normalise(text, folder):
    return text.replace(str(folder), "<p>").replace(folder.as_posix(), "<p>")


for command, args in (
    ("move", ["move", "SwRS-default-001", "--scope", "export", "--yes"]),
    ("purge", ["purge", "--yes"]),
):
    control = prepared("c7c", command)
    c = run("head", [*args, "--path", str(control)])
    show(f"control head {command} (no hold)", c)
    control_out = normalise(c.stdout, control)
    for side in ("head", "base", "head-raise"):
        for mode, fail in (("success", None), ("rolled back", "requirement" if command == "move" else "log")):
            folder = prepared("c7p", command)
            temporary = fresh("c7t")
            before = tree(folder)
            extra = {"TEMP": str(temporary), "TMP": str(temporary), "TMPDIR": str(temporary)}
            if fail:
                extra["HOLD_FAIL"] = fail
            if side == "base":
                extra["PYTHONPATH"] = str(BASE_SRC)
            if side == "head-raise":
                extra["DISCARD_RAISES"] = "1"
            r = run("head" if side == "head-raise" else side, [*args, "--path", str(folder)], extra=extra, wrapper=WRAPPER)
            left = [p.name for p in temporary.iterdir()]
            show(f"{side} {command} {mode}", r)
            print(f"   folders left in temp: {left}")
            if side != "base":
                (only,) = temporary.iterdir()
                warning = f"Warning: the folder of copies could not be removed: {only}\n"
                print(f"   warning exact and alone on its line: {warning in r.stderr} count={r.stderr.count('Warning:')}")
                if fail:
                    print(f"   stderr == warning + 'Error: disk is full / Nothing was changed.': "
                          f"{r.stderr == warning + chr(10).join(['Error: disk is full', 'Nothing was changed.', ''])} "
                          f"| project unchanged: {tree(folder) == before}")
                else:
                    print(f"   report identical to control: {normalise(r.stdout, folder) == control_out} "
                          f"| stderr is only the warning: {r.stderr == warning}")
