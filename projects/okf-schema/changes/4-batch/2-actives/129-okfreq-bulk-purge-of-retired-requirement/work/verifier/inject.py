"""Run the real `okfreq` command with one fault injected: `python inject.py <fault> <args>...`.

The write is done first, then the fault, so that restoring has something to undo.
"""

from __future__ import annotations

import os
import signal
import sys
from pathlib import Path

from okf_schema.okfreq import move, purge
from okf_schema.okfreq.cli import okfreq

fault, args = sys.argv[1], sys.argv[2:]
real_write, real_create, real_remove, real_put_back = (
    purge._write, purge._create, purge._remove, move._put_back)
removed: list[Path] = []


def note(text: str) -> None:
    print(f"[probe] {text}", file=sys.stderr, flush=True)


def write(step, path, data):
    real_write(step, path, data)
    if fault == step:
        note(f"wrote {path.name}, now failing at step {step}")
        raise OSError(f"injected failure at step {step}")


def create(step, path, data, created):
    real_create(step, path, data, created)
    if fault == step:
        note(f"created {path.name}, now failing at step {step}")
        raise OSError(f"injected failure at step {step}")


def remove(path):
    if fault == "order" and not removed:
        root = path.parents[3]
        config = (root / "config.yml").read_text(encoding="utf-8")
        note("before the first deletion: " + next(
            line for line in config.splitlines() if "retired_ids" in line or line.startswith("- Sw")))
        note("retired_ids block: " + config.split("retired_ids:")[1].split("wording:")[0].strip())
        for mapping in sorted((root / "mappings").glob("*.yml")):
            note(f"{mapping.name} on disk: {mapping.read_text(encoding='utf-8').split(chr(10))}")
    if fault == "left" and len(removed) == 1:
        removed.append(path)
        note(f"left {path.name} on disk")
        return
    real_remove(path)
    removed.append(path)
    note(f"deleted {path.name}")
    if fault == "kill":
        note("process killed here (os._exit), nothing gets to restore")
        os._exit(9)
    if fault in ("deletion", "putback") and len(removed) == 2:
        raise OSError("injected failure at step deletion")
    if fault == "ctrl-c" and len(removed) == 2:
        signal.raise_signal(signal.SIGINT)


def put_back(path, copy):
    if fault == "putback" and path.name == "config.yml":
        raise OSError("cannot put back")
    real_put_back(path, copy)


purge._write, purge._create, purge._remove, move._put_back = write, create, remove, put_back
if fault == "check":
    # The scan after the writing has lost the evidence of one requirement: the real comparison fails.
    real_scan = move.marker_scan

    def scan(root):
        result = real_scan(root)
        result["marker_counts"] = {k: v for k, v in result["marker_counts"].items() if k != "SwRS-DEMO-CORE-003"}
        return result

    move.marker_scan = scan
okfreq(args, prog_name="okfreq")
