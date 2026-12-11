"""Shared by the Verifier's probes of CR-625: the redirected environment, the scratch board's
record and calls to it. Every path comes from the arguments; no key is ever printed."""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

DROP = ("CLAUDE", "T3CODE", "CHANTIER", "COPILOT", "VIRTUAL_ENV", "GH_", "GITHUB_", "GITLAB_")


def env(surface: Path, home: Path) -> dict[str, str]:
    """This machine's environment, with the user's folders and every chantier or session
    variable replaced by the scratch ones."""
    out = {k: v for k, v in os.environ.items() if not k.upper().startswith(DROP)}
    for name in ("no-transcripts", "config", "gh", "glab"):
        (home / name).mkdir(parents=True, exist_ok=True)
    out.update(
        HOME=str(home),
        USERPROFILE=str(home),
        CHANTIER_ROOT=str(surface),
        CHANTIER_CONFIG_HOME=str(home / "config"),
        CHANTIER_CLAUDE_PROJECTS=str(home / "no-transcripts"),
        GH_CONFIG_DIR=str(home / "gh"),
        GLAB_CONFIG_DIR=str(home / "glab"),
        PYTHONUTF8="1",
    )
    return out


def record(surface: Path) -> dict:
    return json.loads((surface / ".git" / "chantier" / "server.json").read_text("utf-8"))


def ready(surface: Path, not_pid: int = 0, within: float = 120) -> dict:
    """The record once a board (another than `not_pid`) answers, waited for at most `within` s."""
    until = time.monotonic() + within
    while True:
        try:
            held = record(surface)
            if held.get("server") and held["server"]["pid"] != not_pid:
                urllib.request.urlopen(base(surface) + "/api/v1/call/board.get", timeout=5)
        except urllib.error.HTTPError:
            return record(surface)  # it answers (401 without a key)
        except (OSError, ValueError, KeyError):
            pass
        assert time.monotonic() < until, "no board answered"
        time.sleep(0.5)


def base(surface: Path) -> str:
    server = record(surface)["server"]
    return f"http://127.0.0.1:{server['port']}"


def call(surface: Path, op: str, args: dict | None = None, who: str = "private", ua: str = "probe"):
    """One HTTP call: (status, body). `who` is private, public or none."""
    held = record(surface)
    headers = {"Content-Type": "application/json", "User-Agent": ua}
    if who != "none":
        headers["X-Chantier-Board-Key"] = held["key" if who == "private" else "read_key"]
    req = urllib.request.Request(
        f"{base(surface)}/api/v1/call/{op}",
        data=json.dumps(args or {}).encode(),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", "replace")
        try:
            return e.code, json.loads(text)
        except ValueError:
            return e.code, text


def said(result) -> str:
    """A call's status and its text, short."""
    status, body = result
    data = body.get("data", body) if isinstance(body, dict) else body
    if status >= 300:
        return f"{status} {json.dumps(body)[:420]}"
    return f"{status} {json.dumps(data)[:150]}"


def newer(surface: Path):
    status, body = call(surface, "board.get")
    assert status == 200, (status, body)
    data = body.get("data", body)
    return data.get("newer", "(no `newer` field)")


def set_version(checkout: Path, version: str) -> str:
    """Write `__version__` by hand in the checkout's package; returns the line written."""
    path = checkout / "skills" / "chantier" / "scripts" / "cli" / "src" / "chantier" / "__init__.py"
    lines = path.read_text("utf-8").split("\n")
    for i, line in enumerate(lines):
        if line.startswith("__version__"):
            lines[i] = f'__version__ = "{version}"'
    path.write_text("\n".join(lines), "utf-8", newline="")
    return f'__version__ = "{version}"'
