"""Paths of the scratch surfaces."""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKTREE = Path(os.environ["VERIFIED_WORKTREE"])


def surface(name):
    return HERE.parent / "scratch" / name / "s"


def root_file(name):
    return surface(name) / "chantier.yaml"
