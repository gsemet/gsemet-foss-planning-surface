"""C3: a batch the BASE CLI recorded with studies (the earlier version), then read and ended with
the HEAD CLI."""

from __future__ import annotations

import json
import shlex
import sys

import probe

sys.stdout.reconfigure(encoding="utf-8")
NAME = "c3"
PR = "https://gitlab.example.com/acme/demo/-/merge_requests/1"


def run(side, *words):
    code, out = probe.chantier(NAME, side, "claude", *words)
    shown = shlex.join([probe.clean(str(w)).replace("\\", "/") for w in words])
    print(f"$ [{side}] chantier {shown}\n{probe.clean(out).rstrip()}\n[exit {code}]")
    return code, out


def record_path():
    return next((repo / ".agents" / "changes").rglob("batch.json"))


def record():
    return json.loads(record_path().read_text(encoding="utf-8"))


def write(data):
    record_path().write_text(json.dumps(data, indent=2), encoding="utf-8")


def cr(cr_id):
    return next(c for c in record()["crs"] if c["id"] == cr_id)


def prepared(title, extra):
    code, out = run("base", "file", title)
    folder = repo / out.splitlines()[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text(f"# {title}\n\n{extra}Measure it.\n", encoding="utf-8")
    return folder


repo = probe.new(NAME)
print("===== the batch as the earlier version (base 98be76df) records it")
folders = [
    prepared("Look into it", "kind: study\n\n"),
    prepared("Measure it", "kind: study\n\n"),
    prepared("Harness it", "kind: study\npr: yes\n\n"),
    prepared("Running study", "kind: study\n\n"),
    prepared("Past study", "kind: study\n\n"),
    prepared("Past PR study", "kind: study\npr: yes\n\n"),
    prepared("Change it", ""),
]
run("base", "open", *folders, "--default-branch", "main", "--slots", "6")
run("base", "foreman", "set", "local_foreman_t", "--epoch", "1")
for cr_id in ("CR-105", "CR-102"):
    run("base", "take", cr_id, "--epoch", "1")
    folder = repo / ".agents" / "changes" / cr(cr_id)["path"].removeprefix(".agents/changes/")
    (folder / "04-study-report.md").write_text("# Report\n\nA finding.\n", encoding="utf-8")
    run("base", "handback", cr_id, "ready", "04-study-report.md", "--no-pr", "--lease", "1")
run("base", "order", "accept", "CR-105", "--note", "kept")
run("base", "take", "CR-104", "--epoch", "1")
run("base", "agents", "set", "CR-104", "agent-study-1", "--epoch", "1")
data = record()
for c in data["crs"]:
    if c["id"] in ("CR-103", "CR-106"):
        c.update(status="ready", study_pr=True, branch=f"b-{c['id']}", pr=PR, pr_draft=False, head="a" * 40)
write(data)
print("-- record edited: CR-103 and CR-106 ready with a PR (no forge here)")
run("base", "order", "merged", "CR-106")
print("record:", [(c["id"], c.get("kind"), c.get("status"), bool(c.get("study_pr"))) for c in record()["crs"]])

print("-- the same two commands of the running study's Driver, with the base CLI")
run("base", "note", "CR-104", "base note")
run("base", "phase", "CR-104", "study", "--note", "base phase")
print("\n===== the same batch with the head CLI (2fcf020a)")
run("head", "status")
for words in (
    ("take", "CR-101", "--epoch", "1"),
    ("round", "CR-101"),
    ("brief", "cr-driver", "CR-101", "--lease", "1"),
    ("next", "CR-101"),
    ("judge", "CR-101", "--epoch", "1"),
    ("next", "--epoch", "1"),
):
    run("head", *words)
print("\n-- CR-104: a study the earlier version left working, its Driver's agent recorded")
for words in (
    ("next", "CR-104"),
    ("take", "CR-104", "--epoch", "1"),
    ("round", "CR-104"),
    ("note", "CR-104", "still here"),
    ("phase", "CR-104", "study", "--note", "measuring"),
):
    run("head", *words)
print("\n-- CR-103: ready with its PR")
for words in (
    ("next", "CR-103"),
    ("take", "CR-103", "--epoch", "1"),
    ("judge", "CR-103", "--epoch", "1"),
    ("order", "merged", "CR-103"),
):
    run("head", *words)
print("\n-- the ways out")
run("head", "order", "accept", "CR-102", "--note", "ok")
run("head", "order", "drop", "CR-101", "--note", "P2")
run("head", "order", "drop", "CR-104", "--note", "P2")
run("head", "cancel", "CR-104", "--epoch", "1")
run("head", "order", "drop", "CR-107", "--note", "P2")
run("head", "status")
print("record:", [(c["id"], c.get("status")) for c in record()["crs"]])
for n in range(1, 9):
    probe.chantier(NAME, "head", "claude", "order", "done", f"O-{n}", "--epoch", "1")
print("-- every order marked done")
run("head", "pause", "--epoch", "1")
run("head", "close", "--unpriced", "--yes")
run("head", "validate")
