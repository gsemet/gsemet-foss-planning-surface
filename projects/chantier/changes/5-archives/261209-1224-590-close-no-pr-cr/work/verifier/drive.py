"""CR-590 Verifier: drive the real CLI (subprocess, the worktree's code) in a throwaway world
built by the scenario's own World helpers, under the CR's work/scratch folder.

usage: python drive.py <scenario dir> <scratch root> phase1|phase2|parts
phase1: a direct batch to the eve of `close` (the world is kept for the board);
phase2: `close`, the archives, the record, validate, a dependency on a done CR;
parts:  a fresh world: triage --done, a stack, a release fix, refusals of triage --done."""

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path

SCENARIO = Path(sys.argv[1]).resolve()
ROOT = Path(sys.argv[2]).resolve()
PHASE = sys.argv[3]
sys.path.insert(0, str(SCENARIO))
import run_scenario as rs  # noqa: E402

rs.ARGS = argparse.Namespace(forge="github", verbose=True, keep=True)
ROOT.mkdir(parents=True, exist_ok=True)
tempfile.tempdir = str(ROOT)


def say(title):
    print(f"\n######## {title}", flush=True)


def world(name: str, build: bool) -> rs.World:
    root = ROOT / name
    if build:
        root.mkdir()
    config = root / "gitconfig"
    config.write_text("[user]\n\tname = scenario\n\temail = scenario@example.com\n", encoding="utf-8")
    os.environ["GIT_CONFIG_GLOBAL"] = str(config)
    w = rs.World(root)
    if build:
        w.build()
    return w


def run(w, *a, **kw):
    return w.chantier(*a, expect=None, **kw)


def phase1():
    w = world("b", True)
    items = [rs.prepare_cr(w, t)[1] for t in ("Findings plain", "Findings with a commit",
                                               "Findings moved after", "Findings with a PR",
                                               "Shipped normally")]
    w.reset()
    w.start(*map(str, items), "--direct", "--slots", 5, *rs.FROM_AGENTS_MD)
    w.env["CHANTIER_BATCH"] = w.name
    w.chantier("foreman", "set", "uuid-chief", "--epoch", 1)
    plain, own, moved, shipped, normal = (c["id"] for c in w.batch()["crs"])
    f = rs.Foreman(w, 1)
    for cr in (plain, own, moved, shipped, normal):
        f.take(cr)
    say("R: refusals of handback --no-pr and order accept")
    before = json.dumps(w.cr(plain))
    run(w, "handback", plain, "ready", "", "--no-pr")
    wt = Path(w.cr(plain)["worktree"])
    (wt / "stray.txt").write_text("x\n")
    run(w, "handback", plain, "ready", "work/findings.md", "--no-pr")
    print("RECORD UNCHANGED after refusals:", json.dumps(w.cr(plain)) == before)
    (wt / "stray.txt").unlink()
    run(w, "order", "accept", plain, "--note", "too early")
    run(w, "order", "accept", plain)
    say("H: hand-backs with no PR")
    rs.findings_back(w, plain, "VERIFIED")
    rs.commit(w, own, "probe.py", "PROBE = 1\n", subject=f"{own}: a probe")
    rs.findings_back(w, own, "NOT VERIFIED")
    rs.findings_back(w, moved, None)
    rs.commit(w, moved, "later.py", "LATER = 1\n")
    rs.driver_round(w, shipped, "shipped.py", "SHIPPED = 1\n")
    rs.findings_back(w, shipped, "VERIFIED")
    rs.driver_round(w, normal, "normal.py", "NORMAL = 1\n")
    w.ready(normal, w.cr(normal)["pr"])
    say("R: order merged on a no-PR CR, order accept on a CR with a PR, a second hand-back")
    run(w, "order", "merged", plain, "--note", "merged it")
    run(w, "order", "accept", normal, "--note", "accept it")
    say("W: wording: status, judge, next, asks, STATUS.md")
    run(w, "status")
    for cr in (plain, own, shipped):
        run(w, "judge", cr, "--epoch", 1)
    run(w, "next", "--epoch", 1)
    run(w, "next", plain)
    run(w, "log", own)
    for cr in (plain, own):
        print(f"--- STATUS.md of {cr}")
        print((w.at(w.cr(cr)["path"]) / "STATUS.md").read_text(encoding="utf-8"))
    print("--- 4-batch/STATUS.md")
    print((w.folder() / "STATUS.md").read_text(encoding="utf-8"))
    say("A: order accept, delivery.md; the last ends the batch")
    for cr in (plain, own, moved):
        run(w, "order", "accept", cr, "--note", f"keep the findings of {cr}")
        print(f"--- {cr} status={w.cr(cr)['status']} path={w.cr(cr)['path']}")
    run(w, "order", "accept", plain, "--note", "again")
    rs.drop_then_cancel(w, normal, 1)
    wts = {cr: Path(w.cr(cr)["worktree"]) for cr in (plain, own, moved, shipped)}
    run(w, "order", "accept", shipped, "--note", "the findings, not the PR")
    for cr in (plain, own, moved, shipped):
        c = w.cr(cr)
        print(f"--- {cr} status={c['status']} worktree exists={wts[cr].is_dir()} "
              f"branch={bool(w.sh('git', 'branch', '--list', c['branch']))}")
        print((w.at(c["path"]) / "delivery.md").read_text(encoding="utf-8"))
    print("batch status:", w.batch()["status"])
    run(w, "status")
    run(w, "interests")
    json.dump({"name": w.name, "crs": [plain, own, moved, shipped]},
              open(ROOT / "b" / "drive.json", "w"))


def phase2():
    w = world("b", False)
    meta = json.load(open(ROOT / "b" / "drive.json"))
    w.name = meta["name"]
    w.env["CHANTIER_BATCH"] = w.name
    say("C: close, archives, record, validate")
    run(w, "close", "--batch", w.name, "--unpriced")
    run(w, "close", "--batch", w.name, "--unpriced", "--yes")
    arch = w.state / "5-archives"
    for d in sorted(arch.iterdir()):
        print("archive:", d.name, sorted(p.name for p in d.iterdir()) if d.is_dir() else "")
    rec = json.loads((arch / "batches" / f"{w.name}.json").read_text(encoding="utf-8"))
    for c in rec["crs"]:
        print("record:", json.dumps(c)[:400])
    print((arch / "batches" / f"{w.name}.md").read_text(encoding="utf-8"))
    run(w, "validate")
    w.env.pop("CHANTIER_BATCH", None)
    run(w, "history") if False else None
    say("D: a dependency on a done CR, read with no STATUS.json")
    done = next(d for d in arch.iterdir() if d.name.endswith("findings-plain"))
    if (done / "STATUS.json").exists():
        (done / "STATUS.json").unlink()
    print("STATUS.json in the archive:", (done / "STATUS.json").exists())
    _, item = rs.prepare_cr(w, "Uses the findings")
    (item / "depends.json").write_text('{"after": ["findings-plain"]}\n')
    _, bad = rs.prepare_cr(w, "Uses nothing real")
    (bad / "depends.json").write_text('{"after": ["no-such-thing"]}\n')
    run(w, "open", str(bad), "--direct", *rs.FROM_AGENTS_MD)
    code, out = w.start(str(item), "--direct", *rs.FROM_AGENTS_MD)
    w.env["CHANTIER_BATCH"] = w.name
    run(w, "status")
    print("after in record:", [c.get("after") for c in w.batch()["crs"]])
    run(w, "status")


def parts():
    w = world("p", True)
    say("T: triage --done refusals, then from the inbox")
    _, out = w.chantier("file", "Answered by the grill")
    inbox = w.work / out[0].removeprefix("filed ").split(";", 1)[0]
    run(w, "triage", inbox, "--done", "--note", "")
    run(w, "triage", inbox, "--done", "--note", "x", "--priority", "P2")
    print("inbox still there:", inbox.is_dir())
    why = w.root / "why-done.md"
    why.write_text("The grill answered it: the setting already exists.\n", encoding="utf-8")
    run(w, "triage", inbox, "--done", "--note", f"@{why}")
    for d in (w.state / "5-archives").iterdir():
        print("archive:", d.name)
        print((d / "delivery.md").read_text(encoding="utf-8"))
    say("T: triage --done of a running batch CR (refused), then of a former batch CR with PR+branch")
    _, item = rs.prepare_cr(w, "Shipped then dropped")
    w.start(str(item), "--direct", *rs.FROM_AGENTS_MD)
    w.env["CHANTIER_BATCH"] = w.name
    w.chantier("foreman", "set", "uuid-chief", "--epoch", 1)
    cr = w.batch()["crs"][0]["id"]
    rs.Foreman(w, 1).take(cr)
    run(w, "triage", w.at(w.cr(cr)["path"]), "--done", "--note", "no")
    rs.driver_round(w, cr, "dropped.py", "DROPPED = 1\n")
    c = w.cr(cr)
    link, branch, worktree = c["pr"], c["branch"], c["worktree"]
    print("PR", link, "branch", branch)
    rs.drop_then_cancel(w, cr, 1)
    backlog = w.at(w.cr(cr)["path"])
    run(w, "triage", backlog, "--done", "--note", "the grill showed it is not needed")
    print("formerly.json in trash:", (backlog / "formerly.json").is_file())
    run(w, "triage", backlog, "--restore")
    backlog = next(p for p in (w.state / "1-inbox").iterdir() if "shipped-then-dropped" in p.name)
    print("restored to:", backlog.relative_to(w.state), sorted(x.name for x in backlog.iterdir()))
    run(w, "triage", backlog, "--done", "--note", "the grill showed it is not needed")
    print("branch left:", bool(w.sh("git", "branch", "--list", branch)),
          "worktree left:", Path(worktree).is_dir())
    a = next(d for d in (w.state / "5-archives").iterdir() if "shipped-then-dropped" in d.name)
    print("archive:", a.name)
    print((a / "delivery.md").read_text(encoding="utf-8"))
    run(w, "validate")
    w.sh("git", "worktree", "remove", "--force", worktree)
    w.sh("git", "branch", "-D", branch)
    w.env.pop("CHANTIER_BATCH", None)
    w.reset()
    say("S: a stack with a no-PR CR in the middle")
    rs.no_pr_stack(w)
    say("F: a release's fix with no PR: release go refused, order accept ends it")
    _, version = rs.prepare_cr(w, "Release v1.4.0")
    w.reset()
    w.start(str(version), "--release", 1, "--slots", 2, *rs.FROM_AGENTS_MD)
    w.env["CHANTIER_BATCH"] = w.name
    w.chantier("foreman", "set", "local_foreman_nopr_rel", "--epoch", 1)
    rel = w.batch()["crs"][0]["id"]
    work = w.state / w.cr(rel)["path"] / "work"
    work.mkdir(exist_ok=True)
    (work / "fix-1.md").write_text("# Fix step 1\n\nExpected: pass. Actual: fails.\n")
    w.chantier("order", "add", "--note", work / "fix-1.md", "--fix-for", rel)
    fix = w.batch()["crs"][1]["id"]
    rs.Foreman(w, 1).take(fix)
    rs.findings_back(w, fix, None)
    before = json.dumps(w.cr(fix))
    run(w, "release", "go", fix, "--note", "merge the fix", "--lease", 1)
    print("FIX RECORD UNCHANGED after release go:", json.dumps(w.cr(fix)) == before)
    run(w, "judge", fix, "--epoch", 1)
    run(w, "order", "accept", fix, "--note", "the defect is in the forge's docs")
    print("fix status:", w.cr(fix)["status"])
    rs.Foreman(w, 1).take(rel)
    rs.findings_back(w, rel, "VERIFIED")
    print("release status:", w.cr(rel)["status"])
    w.env.pop("CHANTIER_BATCH", None)


def dropbk():
    w = world("d", True)
    say("T2: triage --done of a former batch CR dropped to the backlog (PR + branch recorded)")
    _, item = rs.prepare_cr(w, "Shipped then dropped")
    w.start(str(item), "--direct", *rs.FROM_AGENTS_MD)
    w.env["CHANTIER_BATCH"] = w.name
    w.chantier("foreman", "set", "uuid-chief", "--epoch", 1)
    cr = w.batch()["crs"][0]["id"]
    rs.Foreman(w, 1).take(cr)
    rs.driver_round(w, cr, "dropped.py", "DROPPED = 1\n")
    c = w.cr(cr)
    link, branch, worktree = c["pr"], c["branch"], c["worktree"]
    print("PR", link, "branch", branch)
    _, out = w.chantier("order", "drop", cr, "--note", "P2")
    print("\n".join(out))
    order = re.search(r"order (O-\d+)", "\n".join(out))[1]
    w.chantier("order", "done", order, "--epoch", 1)
    w.chantier("cancel", cr, "--epoch", 1)
    backlog = w.at(w.cr(cr)["path"])
    print("item at:", backlog.relative_to(w.state))
    run(w, "triage", backlog, "--done", "--note", "the grill showed it is not needed")
    print("branch left:", bool(w.sh("git", "branch", "--list", branch)),
          "worktree left:", Path(worktree).is_dir())
    a = next(d for d in (w.state / "5-archives").iterdir() if "shipped-then-dropped" in d.name)
    print("archive:", a.name)
    print((a / "delivery.md").read_text(encoding="utf-8"))
    run(w, "validate")
    w.sh("git", "worktree", "remove", "--force", worktree)
    w.sh("git", "branch", "-D", branch)
    w.env.pop("CHANTIER_BATCH", None)


{"phase1": phase1, "phase2": phase2, "parts": parts, "dropbk": dropbk}[PHASE]()
print("\nSCENARIO CHECKS (inside helpers):", rs.CHECKS, rs.FAILED)
