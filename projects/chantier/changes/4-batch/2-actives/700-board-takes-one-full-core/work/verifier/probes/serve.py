"""Runs `chantier board` in this process: `serve.py <trigger file> <chantier argv...>`. While the
trigger file exists, the next accept the proactor posts fails with WinError 64 (once)."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from typing import Any

trigger, argv = Path(sys.argv[1]), sys.argv[2:]
proactor = importlib.import_module("asyncio.windows_events").IocpProactor
real = proactor._register


def gone(*_: Any) -> Any:
    raise OSError(22, "The specified network name is no longer available", None, 64)


def register(self: Any, ov: Any, obj: Any, callback: Any) -> Any:
    if trigger.exists() and callback.__name__ == "finish_accept":
        trigger.unlink()
        callback = gone
    return real(self, ov, obj, callback)


proactor._register = register

from chantier.cli import main  # noqa: E402

sys.exit(main(argv))
