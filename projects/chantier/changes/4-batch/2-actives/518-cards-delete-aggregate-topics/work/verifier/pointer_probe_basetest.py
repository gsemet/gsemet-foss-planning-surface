"""Read the base's cards with the head's pointer test against the head's topics (argv: base, head)."""
import sys, importlib.util
from pathlib import Path
base, head = Path(sys.argv[1]), Path(sys.argv[2])
sys.path[:0] = [str(head / "skills/chantier/scripts/cli/tests")]
spec = importlib.util.spec_from_file_location("t", base / "skills/chantier/scripts/cli/tests/test_help_topics.py")
t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
from chantier.commands.help import load_topics
topics = set(load_topics(head / "skills/chantier/references/topics.json"))
for root, label in ((base, "base cards"), (head, "head cards")):
    paths = [*(root / "skills/chantier/references").rglob("*.md"), *root.glob("skills/*/SKILL.md")]
    files = {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8") for p in paths}
    dead = t._dead_pointers(files, topics)
    print(f"{label} vs head topics: {len(dead)} dead")
    for d in dead: print("  " + d)
