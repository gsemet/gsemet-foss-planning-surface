"""Round 4: every reader of the configuration with the specification's example described, by the real
CLI and a real board, on a scratch surface and on a repository that plans for itself.

`setup <tree>` builds both; `cli <tree>` runs `models`, `models set` and the neighbouring readers;
`board <tree> surface|solo` is the board (host background task); `api surface|solo` calls its
operations. Output goes to `r4-<part>.log`."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flow  # noqa: E402
from flow import EXAMPLE, HERE, SCRATCH, T, check, env_for, log, repo_init, rmtree, run  # noqa: E402

SOLO = SCRATCH / "solo"
CLI = SCRATCH / "cli"
EVIDENCE = HERE / "evidence"


def put(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def show(label: str, path: Path) -> str:
    text = path.read_text("utf-8") if path.is_file() else ""
    log(f"--- {label} ({'absent' if not path.is_file() else f'{len(text)} chars'}):")
    for line in text.splitlines():
        log(f"      {line}")
    return text


def setup(tree: Path) -> None:
    flow.setup(tree)
    surface = T / "surface"
    put(surface / "chantier.yaml", EXAMPLE)
    flow.sh(surface, "git", "add", "chantier.yaml")
    flow.sh(surface, "git", "commit", "-qm", "environments")
    flow.sh(surface, "git", "push", "-q", "origin", "main")

    rmtree(SOLO)
    repo_init(SOLO)
    env = solo_env(tree)
    put(SOLO / "AGENTS.md", "# rules\n")
    code, _, err = run(["init"], SOLO, env, "solo")
    check("own repository: init", code == 0, err)
    code, out, err = run(["file", "Alpha"], SOLO, env, "solo")
    check("own repository: an item filed", code == 0, err)
    put(SOLO / "chantier.yaml", EXAMPLE)
    print("both built")


def solo_env(tree: Path) -> dict:
    env = env_for(tree, SOLO)
    env["CHANTIER_CONFIG_HOME"] = str(SOLO / ".cfg")
    return env


def last(err: str) -> str:
    return str(err.strip().splitlines()[-1:])


def cli(tree: Path) -> None:
    rmtree(CLI)
    shutil.copytree(T, CLI)
    surface = CLI / "surface"
    flow.writer_up(surface)
    env = env_for(tree, CLI)
    root, proj = surface / "chantier.yaml", surface / "projects" / "demo" / "chantier.yaml"
    demo = ["--project", surface / "projects" / "demo"]

    def on(*args: object, label: str = "surface") -> tuple[int, list[str], str]:
        return run([*demo, *args], surface, env, label)

    # what `models` says with nothing described: the control for the described one
    root.unlink()
    none_one = on("models", "coder", "--host", "claude", label="nothing described")
    none_all = on("models", "--host", "claude", label="nothing described")
    put(root, EXAMPLE)
    one = on("models", "coder", "--host", "claude")
    every = on("models", "--host", "claude")
    check("surface: `models coder` exits 0 and says what it says with nothing described",
          one[0] == 0 and one[1] == none_one[1], f"{one[0]} {last(one[2])}")
    check("surface: `models` (every role) exits 0 and says what it says with nothing described",
          every[0] == 0 and every[1] == none_all[1], f"{every[0]} {last(every[2])}")

    # the project's file
    before = show("surface root chantier.yaml before", root)
    code, out, err = on("models", "set", "coder", "claude-sonnet-5", "--host", "claude")
    written = show("projects/demo/chantier.yaml after `models set coder`", proj)
    check("surface: `models set` (the project's file) exits 0 and writes it",
          code == 0 and "claude-sonnet-5" in written and root.read_text("utf-8") == before,
          f"{code} {last(err)}")
    code, out, err = on("models", "coder", "--host", "claude")
    check("surface: `models coder` then reads the model set", code == 0 and "claude-sonnet-5" in "\n".join(out),
          f"{code} {out} {last(err)}")

    # the surface's file, twice: the second write edits a `hosts` block that now follows the list
    for role, model in (("inspector", "claude-opus-5-6"), ("verifier", "claude-sonnet-5")):
        code, out, err = on("models", "set", role, model, "--surface", "--host", "claude")
        after = show(f"surface root chantier.yaml after `models set {role} --surface`", root)
        check(f"surface: `models set {role} --surface` exits 0, writes the root file, keeps the block",
              code == 0 and after.startswith(EXAMPLE) and model in after[len(EXAMPLE):], f"{code} {last(err)}")
        code, out, err = on("models", role, "--host", "claude")
        check(f"surface: `models {role}` then reads it", code == 0 and model in "\n".join(out),
              f"{code} {out} {last(err)}")
    code, out, err = on("environments")
    check("surface: `environments` still lists both after the writes",
          code == 0 and any(x.startswith("Battle Station") for x in out) and any(x.startswith("Mac") for x in out),
          f"{code} {out} {last(err)}")
    for args in (("status",), ("next",), ("help", "config"), ("playbook",), ("rules",)):
        code, out, err = on(*args)
        check(f"surface: `{' '.join(args)}` shows no traceback", "Traceback" not in err and code in (0, 2),
              f"{code} {last(err)}")

    # the refusal of a wrong form is still the message, not a crash, through `models`
    put(root, EXAMPLE.replace("slots: 1", "slots: many"))
    code, out, err = on("models", "coder", "--host", "claude")
    check("surface: a wrong form is refused with its file and line through `models`",
          code != 0 and "chantier.yaml:8:" in err + "\n".join(out) and "Traceback" not in err, f"{code} {err}")
    put(root, EXAMPLE)

    # a repository that plans for itself: `models set` writes the very file that holds the list
    solo, env = CLI / "solo", None
    shutil.copytree(SOLO, solo)
    env = env_for(tree, solo)
    env["CHANTIER_CONFIG_HOME"] = str(solo / ".cfg")
    own = solo / "chantier.yaml"

    def alone(*args: object) -> tuple[int, list[str], str]:
        return run([*args], solo, env, "own repository")

    for args in (("models", "coder", "--host", "claude"), ("models", "--host", "claude")):
        code, out, err = alone(*args)
        check(f"own repository: `{' '.join(args)}` exits 0", code == 0, f"{code} {last(err)}")
    for n, (role, model) in enumerate((("coder", "claude-sonnet-5"), ("inspector", "claude-opus-5-6"),
                                       ("coder", "claude-opus-5-6"))):
        code, out, err = alone("models", "set", role, model, "--host", "claude")
        after = show(f"own repository chantier.yaml after `models set {role} {model}`", own)
        check(f"own repository: `models set {role}` ({n + 1}) exits 0 and keeps the block",
              code == 0 and after.startswith(EXAMPLE) and model in after[len(EXAMPLE):], f"{code} {last(err)}")
        code, out, err = alone("models", role, "--host", "claude")
        check(f"own repository: `models {role}` ({n + 1}) then reads it", code == 0 and model in "\n".join(out),
              f"{code} {out} {last(err)}")
    code, out, err = alone("environments")
    check("own repository: `environments` still lists both",
          code == 0 and any(x.startswith("Battle Station") for x in out) and any(x.startswith("Mac") for x in out),
          f"{code} {out} {last(err)}")

    # the list after a `hosts` block, with a comment in it: the write lands in `hosts`
    later = "hosts:\n  claude:\n    roles:\n      coder:\n        effort: low\n" + EXAMPLE + "  # end\n"
    put(own, later)
    code, out, err = alone("models", "set", "coder", "claude-sonnet-5", "--host", "claude")
    after = show("own repository, list after `hosts`, after `models set`", own)
    check("own repository: list after `hosts`: written inside `hosts`, the list whole",
          code == 0 and EXAMPLE in after and after.index("claude-sonnet-5") < after.index("environments:"),
          f"{code} {last(err)}")
    code, out, err = alone("environments")
    check("own repository: and both machines still listed", code == 0 and len([x for x in out if " held, " in x]) == 2,
          f"{code} {out} {last(err)}")


def board(tree: Path, which: str) -> None:
    if which == "surface":
        cwd, env = T / "surface", env_for(tree, T)
        head = ["--project", str(T / "surface" / "projects" / "demo")]
    else:
        cwd, env, head = SOLO, solo_env(tree), []
    raise SystemExit(subprocess.call(
        [sys.executable, "-u", "-m", "chantier", *head, "board", "--host", "127.0.0.1", "--port", "0",
         "--stop-idle"], cwd=cwd, env=env))


class Api:
    def __init__(self, git_dir: Path) -> None:
        data = json.loads((git_dir / "chantier" / "board.json").read_text("utf-8"))
        entry = data["board"]
        url = entry.get("url") or f"http://127.0.0.1:{entry['port']}"
        self.url, self.key, self.pid = url.split("?")[0].rstrip("/"), data["key"], entry.get("pid")

    def __call__(self, op: str, body: dict | None = None) -> tuple[int, dict | str]:
        req = urllib.request.Request(
            f"{self.url}/api/v1/call/{op}", method="POST", data=json.dumps(body or {}).encode(),
            headers={"X-Chantier-Board-Key": self.key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                status, raw = r.status, r.read().decode()
        except urllib.error.HTTPError as e:
            status, raw = e.code, e.read().decode()
        log(f"$ POST /api/v1/call/{op} {json.dumps(body or {})[:300]} -> {status} ({len(raw)} bytes)")
        try:
            return status, json.loads(raw)
        except ValueError:
            log(f"    {raw[:200]}")
            return status, raw


def keep(name: str, value: object) -> None:
    log(f"    {name}: {json.dumps(value)[:900]}")


def api(which: str) -> None:
    surface_side = which == "surface"
    root = T / "surface" if surface_side else SOLO
    call = Api(root / ".git")
    log(f"board at {call.url}, PID {call.pid}")
    described = root / "chantier.yaml"
    assert described.read_text("utf-8").startswith(EXAMPLE)

    status, board_data = call("board.get")
    projects = [p["id"] for p in board_data["projects"]]
    keep("projects", projects)
    label = "surface" if surface_side else "own repository"
    for project in projects:
        status, view = call("config.get", {"project": project})
        ok = status == 200 and isinstance(view, dict)
        check(f"{label}: `config.get` of {project} answers 200", ok, f"{status} {str(view)[:300]}")
        if ok:
            keep("others", view["others"])
            keep("surface group", view.get("surface"))
            keep("file", view.get("file"))
            check(f"{label}: {project}: no `environments` row in the page's values",
                  not [o for o in view["others"] if "environments" in o["path"]], str(view["others"]))

    home = "demo" if surface_side else projects[0]
    status, tree_ = call("project.state", {"project": home})
    check(f"{label}: `project.state` answers 200", status == 200, f"{status}")

    # the Griller's read of its model
    item = "alpha"
    if surface_side:
        stage = root / "projects" / "demo" / "changes"
        item = next(p.name for p in sorted(stage.rglob("*")) if p.is_dir() and p.name.endswith("-a"))
    else:
        item = next(p.parent.name for p in sorted((root / ".agents").rglob("01-intent.md")))
    status, got = call("griller.get", {"project": home, "item": item})
    keep("griller.get", got)
    check(f"{label}: `griller.get` answers 200, available, with a model",
          status == 200 and got.get("available") is True and bool(got.get("model")), f"{status} {str(got)[:300]}")

    # the page's save: a dry run, then the write
    status, view = call("config.get", {"project": home})
    change = {"host": "claude", "role": "coder", "key": "model", "value": "claude-opus-5-6"}
    file = root / "projects" / "demo" / "chantier.yaml" if surface_side else described
    before = show(f"{label}: the project's file before `config.put`", file)
    for dry in (True, False):
        status, saved = call("config.put", {"project": home, "changes": [change],
                                             "base_sha256": view["sha256"], "dry_run": dry})
        keep("answer", saved if not isinstance(saved, dict) else {k: saved[k] for k in saved if k != "view"})
        after = show(f"{label}: the project's file after `config.put` dry_run={dry}", file)
        if surface_side:
            check(f"{label}: `config.put` of a model, dry_run={dry}, answers 200",
                  status == 200 and "error" not in saved
                  and (after == before if dry else "claude-opus-5-6" in after), f"{status} {str(saved)[:400]}")
        else:
            check(f"{label}: `config.put`, dry_run={dry}, answers without a crash and keeps the block",
                  status != 500 and after.startswith(EXAMPLE), f"{status} {str(saved)[:400]}")

    if surface_side:
        root_before = described.read_text("utf-8")
        status, view = call("config.get", {"project": home})
        for dry in (True, False):
            status, saved = call("config.put", {"project": home, "changes": [{"key": "surface.slots", "value": 4}],
                                                 "base_sha256": view["surface"]["sha256"], "dry_run": dry})
            keep("answer", saved if not isinstance(saved, dict) else {k: saved[k] for k in saved if k != "view"})
            after = show(f"surface root file after `config.put` surface.slots dry_run={dry}", described)
            check(f"surface: `config.put` surface.slots, dry_run={dry}, answers 200 and keeps the block",
                  status == 200 and "error" not in saved and after.startswith(EXAMPLE)
                  and (after == root_before if dry else "slots: 4" in after[len(EXAMPLE):]),
                  f"{status} {str(saved)[:400]}")
        status, view = call("config.get", {"project": home})
        check("surface: `config.get` after the saves answers 200 with slots 4",
              status == 200 and view["surface"]["slots"]["effective"] == 4, f"{status} {str(view)[:300]}")
    status, got = call("griller.get", {"project": home, "item": item})
    check(f"{label}: `griller.get` after the saves answers 200, available",
          status == 200 and got.get("available") is True, f"{status} {str(got)[:300]}")
    status, gone = call("board.stop")
    keep("board.stop", gone)
    check(f"{label}: the scratch board is told to stop", status == 200, f"{status} {gone}")


def main() -> None:
    part, args = sys.argv[1], sys.argv[2:]
    if part == "board":
        board(Path(args[0]), args[1])
    name = f"r4-{part}" + (f"-{args[0]}" if part == "api" else "")
    try:
        if part == "setup":
            setup(Path(args[0]))
        elif part == "cli":
            cli(Path(args[0]))
        else:
            api(args[0])
    finally:
        (HERE / f"{name}.log").write_text("\n".join(flow.LOG) + "\n", encoding="utf-8")
        if flow.RESULTS:
            print(f"{sum(ok for _, ok, _ in flow.RESULTS)}/{len(flow.RESULTS)} passed")


if __name__ == "__main__":
    main()
