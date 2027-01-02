"""CR-773: the `wait_for_state` of HEAD against the one of the worktree. Changes nothing in the worktree.

python proof_helper.py <worktree> [race seconds]

- refused: one read of the entry raises PermissionError (any OS, no timing).
- window (Windows): the debugger's held rename handle (repro_window.py), closed after 0.5 s.
- race: the real helper, its poll pause removed, against the real `write_atomic` of watch.py.
"""

from __future__ import annotations

import collections
import importlib.util
import runpy
import subprocess
import sys
import tempfile
import threading
import time
import types
from pathlib import Path

sys.dont_write_bytecode = True
WORKTREE = Path(sys.argv[1]).resolve()
SECONDS = float(sys.argv[2]) if len(sys.argv) > 2 else 15
TEST = "test/build/test_review_skill.py"
OLD, NEW = "# Title\n\nFirst.\n", "# Title\n\nSecond.\n"


def load(name: str, path: Path) -> types.ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def outcome(call) -> str:
    try:
        call()
    except (PermissionError, AssertionError) as error:
        return f"{type(error).__name__}: errno {getattr(error, 'errno', None)}"
    return "returned"


def prepare(module, folder: str) -> tuple[Path, Path, Path]:
    tmp = Path(folder)
    doc, state = tmp / "doc.md", tmp / "state"
    state.mkdir()
    module.write(doc, NEW)
    return doc, state, module.state_of(state, doc)


def refused_once(module) -> str:
    with tempfile.TemporaryDirectory() as folder:
        doc, state, entry = prepare(module, folder)
        module.write(entry, NEW)
        read_bytes, refusals = Path.read_bytes, []

        def refuse_once(path: Path) -> bytes:
            if path == entry and not refusals:
                refusals.append(path)
                raise PermissionError(13, "Permission denied", str(path))
            return read_bytes(path)

        Path.read_bytes = refuse_once
        try:
            result = outcome(lambda: module.wait_for_state(state, doc))
        finally:
            Path.read_bytes = read_bytes
        return f"{result} ({len(refusals)} read refused)"


def window(module, repro) -> str:
    with tempfile.TemporaryDirectory() as folder:
        doc, state, entry = prepare(module, folder)
        module.write(entry, OLD)
        new = state / ".tmp-new"
        module.write(new, NEW)
        held = repro.rename_and_keep_open(new, entry)
        closer = threading.Timer(0.5, repro.k32.CloseHandle, (held,))
        started = time.monotonic()
        closer.start()
        result = outcome(lambda: module.wait_for_state(state, doc))
        closer.join()
        return f"{result} after {time.monotonic() - started:.1f} s (handle closed at 0.5 s)"


def race(module, write_atomic) -> str:
    """Rounds of one replace each, made while the helper polls without a pause."""
    module.time = types.SimpleNamespace(monotonic=time.monotonic, sleep=lambda _: None)
    rounds, reader, writer = 0, collections.Counter(), collections.Counter()
    with tempfile.TemporaryDirectory() as folder:
        doc, state, entry = prepare(module, folder)

        def replace(delay: float) -> None:
            time.sleep(delay)
            try:
                write_atomic(entry, NEW)
            except PermissionError as error:
                writer[f"winerror {error.winerror}"] += 1
                write_atomic_when_free()

        def write_atomic_when_free() -> None:
            while True:
                try:
                    return write_atomic(entry, NEW)
                except PermissionError:
                    time.sleep(0.001)

        end = time.monotonic() + SECONDS
        while time.monotonic() < end:
            entry.write_bytes(OLD.encode())
            thread = threading.Thread(target=replace, args=((rounds % 20) * 0.0001,))
            thread.start()
            try:
                module.wait_for_state(state, doc)
            except OSError as error:
                reader[type(error).__name__] += 1
            thread.join()
            rounds += 1
    return f"{rounds} rounds, errors out of the helper {dict(reader)}, writer PermissionError {dict(writer)}"


def main() -> None:
    head = subprocess.run(
        ["git", "-C", str(WORKTREE), "show", f"HEAD:{TEST}"], capture_output=True, check=True
    ).stdout
    write_atomic = runpy.run_path(str(WORKTREE / "skills" / "review" / "scripts" / "watch.py"))["write_atomic"]
    with tempfile.TemporaryDirectory() as folder:
        old_file = Path(folder) / "test" / "build" / "test_review_skill.py"
        old_file.parent.mkdir(parents=True)
        old_file.write_bytes(head)
        modules = {"HEAD": load("head_tests", old_file), "fixed": load("fixed_tests", WORKTREE / TEST)}
        for name, module in modules.items():
            print(f"refused, {name}: {refused_once(module)}", flush=True)
        if sys.platform == "win32":
            # repro_window.py runs its own reproduction on import: take its two handle helpers only.
            source = (Path(__file__).resolve().parents[1] / "debugger" / "repro_window.py").read_text(encoding="utf-8")
            repro = types.ModuleType("repro")
            sys.modules["test_review_skill"] = modules["fixed"]
            exec(compile(source.split("\nwith tempfile.TemporaryDirectory()")[0], "repro_window.py", "exec"), repro.__dict__)
            for name, module in modules.items():
                print(f"window, {name}: {window(module, repro)}", flush=True)
        for name, module in modules.items():
            print(f"race, {name}: {race(module, write_atomic)}", flush=True)


if __name__ == "__main__":
    main()
