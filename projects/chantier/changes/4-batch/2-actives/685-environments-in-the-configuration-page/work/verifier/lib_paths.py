"""Paths of the scratch surfaces."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKTREE = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-685")


def surface(name):
    return HERE.parent / "scratch" / name / "s"


def root_file(name):
    return surface(name) / "chantier.yaml"
