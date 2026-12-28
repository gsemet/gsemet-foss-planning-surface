"""The head's new help tests over the base's `help` handler and declaration (in one process)."""

import sys
from pathlib import Path

import chantier.commands.help as handler
import chantier.declare.help as declaration
import pytest

HERE = Path(__file__).resolve().parent / "base"
for module, name in ((declaration, "help_decl.py"), (handler, "help_cmd.py")):
    exec(compile((HERE / name).read_text(encoding="utf-8"), module.__file__, "exec"), module.__dict__)

sys.exit(pytest.main(sys.argv[1:]))
