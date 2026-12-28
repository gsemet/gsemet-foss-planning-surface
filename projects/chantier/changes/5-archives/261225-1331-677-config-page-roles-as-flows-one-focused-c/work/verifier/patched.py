"""The head's CLI with a prepared catalogue the shipped file cannot hold: a Claude Opus 5.7 and a
Claude Sonnet 5.7, both generally available. The worktree is not edited: the module's tables are
patched in this process only. Usage (through scratch.py patched): patched.py <cli args...>"""

import sys

from chantier import cli
from chantier.playbook import models

extra = [("claude-opus-5-7", "Claude Opus 5.7", "opus"), ("claude-sonnet-5-7", "Claude Sonnet 5.7", "sonnet")]
models.MODELS["claude"] = (*models.MODELS["claude"], *(models.Model(*m) for m in extra))
catalog = models.copilot_catalog()
more = []
for family in ("opus", "sonnet"):
    like = next(m for m in catalog if m["id"] == f"claude-{family}-5.6")
    more.append(like | {"id": f"claude-{family}-5.7", "name": f"Claude {family.title()} 5.7", "release_status": "GA"})
models.copilot_catalog = lambda: [*catalog, *more]
models.MODELS["copilot"] = (*models.MODELS["copilot"], *(models.Model(m["id"], m["name"], m["id"]) for m in more))

sys.exit(cli.main(sys.argv[1:]))
