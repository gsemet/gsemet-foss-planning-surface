"""C5: a chantier.yaml naming `study-driver` warns and names `researcher`; one naming
`researcher` changes the start block of its brief. The three hosts."""

from __future__ import annotations

import shlex
import sys

import probe

sys.stdout.reconfigure(encoding="utf-8")
NAME = "c5"
MODEL = {"claude": "claude-sonnet-5-6", "copilot": "claude-sonnet-5.6", "t3code": "claude-sonnet-5-6"}


def run(side, host, *words, keep=None):
    code, out = probe.chantier(NAME, side, host, *words)
    lines = probe.clean(out).rstrip().splitlines()
    if keep:
        lines = [ln for ln in lines if any(k in ln for k in keep)]
    print(f"$ [{side}/{host}] chantier {shlex.join(words)}\n" + "\n".join(lines) + f"\n[exit {code}]")


repo = probe.new(NAME)
keep = ("=== start", "model:", "effort:", "gone", "study-driver", "researcher", "warn", "error")
for host, model in MODEL.items():
    effort = "" if host == "copilot" else "\n        effort: low"
    print(f"\n===== {host}: no chantier.yaml")
    (repo / "chantier.yaml").unlink(missing_ok=True)
    run("head", host, "brief", "researcher", keep=keep)
    for role in ("study-driver", "researcher"):
        text = f"hosts:\n  {host}:\n    roles:\n      {role}:\n        model: {model}{effort}\n"
        (repo / "chantier.yaml").write_text(text, encoding="utf-8")
        print(f"\n===== {host}: chantier.yaml sets {role}\n{text}")
        run("head", host, "brief", "researcher", keep=keep)
        run("head", host, "playbook", keep=("study-driver", "researcher", "gone", "warn", "error"))
    run("head", host, "models", keep=("study-driver", "researcher", "gone", "warn", "error"))
