"""Deterministic reproduction of CR-773 on Windows. Changes nothing in the worktree.

python repro_window.py <worktree>

MoveFileExW (os.replace) opens the source with DELETE access, renames it over the target, then closes
the handle. This script does the rename itself and keeps the handle open, which holds that window for
as long as wanted, then calls the real `wait_for_state` of the test file.
"""

from __future__ import annotations

import ctypes
import sys
import tempfile
import traceback
from ctypes import wintypes
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(sys.argv[1]) / "test" / "build"))
import test_review_skill as T  # noqa: E402

k32 = ctypes.WinDLL("kernel32", use_last_error=True)
k32.CreateFileW.restype = wintypes.HANDLE
k32.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p,
                            wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
k32.SetFileInformationByHandle.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
k32.CloseHandle.argtypes = [wintypes.HANDLE]
INVALID = wintypes.HANDLE(-1).value
DELETE, SYNCHRONIZE, GENERIC_READ, SHARE_RW, SHARE_ALL, OPEN_EXISTING = 0x10000, 0x100000, 0x80000000, 3, 7, 3


def open_handle(path: Path, access: int, share: int) -> int:
    handle = k32.CreateFileW(str(path), access, share, None, OPEN_EXISTING, 0x80, None)
    if handle == INVALID:
        raise ctypes.WinError(ctypes.get_last_error())
    return handle


def rename_and_keep_open(source: Path, target: Path) -> int:
    """What os.replace does, stopped before it closes its handle."""
    name = str(target)

    class RenameInfo(ctypes.Structure):
        _fields_ = [("ReplaceIfExists", wintypes.BOOL), ("RootDirectory", wintypes.HANDLE),
                    ("FileNameLength", wintypes.DWORD), ("FileName", wintypes.WCHAR * (len(name) + 1))]

    info = RenameInfo(True, None, len(name) * 2, name)
    handle = open_handle(source, DELETE | SYNCHRONIZE, SHARE_ALL)
    if not k32.SetFileInformationByHandle(handle, 3, ctypes.byref(info), ctypes.sizeof(info)):
        raise ctypes.WinError(ctypes.get_last_error())
    return handle


with tempfile.TemporaryDirectory() as folder:
    tmp = Path(folder)
    doc, state = tmp / "doc.md", tmp / "state"
    state.mkdir()
    T.write(doc, "# Title\n\nSecond.\n")
    entry = T.state_of(state, doc)
    T.write(entry, "# Title\n\nFirst.\n")
    new = state / ".tmp-new"
    T.write(new, "# Title\n\nSecond.\n")

    held = rename_and_keep_open(new, entry)
    print("the writer renamed over the entry and has not closed its handle yet")
    print("entry.stat().st_size =", entry.stat().st_size, "(expected", len(doc.read_bytes()), ")")
    try:
        k32.CloseHandle(open_handle(entry, GENERIC_READ, SHARE_RW))
        print("open for read: succeeded")
    except OSError as error:
        print("open for read, as Python shares it: winerror", error.winerror)
    try:
        T.wait_for_state(state, doc)
        print("wait_for_state: returned (NOT reproduced)")
    except PermissionError as error:
        frame = traceback.extract_tb(error.__traceback__)
        where = [f for f in frame if f.name == "wait_for_state"][0]
        print(f"wait_for_state: PermissionError errno {error.errno} at test_review_skill.py:{where.lineno}: {where.line}")

    k32.CloseHandle(held)
    T.wait_for_state(state, doc)
    print("handle closed: wait_for_state returns")
