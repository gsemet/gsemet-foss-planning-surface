"""The head CLI with the base's `help` handler and declaration put back over it (the only two
source files of the CLI the CR changes)."""

import sys
from pathlib import Path

import chantier.commands.help as handler
import chantier.declare.help as declaration

HERE = Path(__file__).resolve().parent / "base"
for module, name in ((declaration, "help_decl.py"), (handler, "help_cmd.py")):
    exec(compile((HERE / name).read_text(encoding="utf-8"), module.__file__, "exec"), module.__dict__)

from chantier.cli import main  # noqa: E402

sys.exit(main(sys.argv[1:]))
