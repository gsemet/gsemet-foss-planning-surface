"""Round 3 edits of evidence/audit.md. Applied once: python -I edit_audit_r3.py <audit.md>."""
import pathlib
import sys

path = pathlib.Path(sys.argv[1])
text = path.read_bytes().decode("utf-8")
newline = "\r\n" if "\r\n" in text else "\n"
text = text.replace("\r\n", "\n")


def sub(old, new):
    global text
    if text.count(old) != 1:
        raise SystemExit(f"{text.count(old)} matches for {old!r}")
    text = text.replace(old, new)


sub(
    "The worktree's head, `4d16ebe1b6f46be5bd08b18b9dfc9b801286bdf7`, holds the same content\n"
    "(`git diff HEAD origin/main` is empty).\n",
    "The change is committed on it at `a00ef33a1f7cdbad4e1fce751ddfa5f6ded7dbc1`; the round 3 layout\n"
    "fixes (\"(L)\" below) were made on top of that commit.\n",
)
sub(
    "where it has one, say what it draws.\n",
    "where it has one, say what it draws. (L) marks a layout-only fix of round 3.\n",
)
sub(
    "(F) two texts that overflowed their boxes shortened or moved; `references/topics/retro-route.md` |",
    "the intake box grew from 278 to 316 high for the new entry and its closing line moved down; "
    "(F) one text overflowed its box on the base, the `5-archives/` subtitle: it is shortened and its "
    "`batches/batch-NN.json, .md` part is a new line of \"The archive, in two places\", a box that grew "
    "from 96 to 114 high; (L) the `6-trash/` box widened from 440 to 460 and its two texts recentred "
    "(its second line fitted on the base, 0.7 px from each border); no other box, line or text moved, "
    "canvas unchanged (1390x1130); `references/topics/retro-route.md` |",
)
sub(
    "`debugger.md`, `conflict-resolver.md`, `skills/chantier/roles.yaml` |",
    "`debugger.md`, `conflict-resolver.md`, `skills/chantier/roles.yaml`; (L) the `close --yes` note no "
    "longer crosses the \"your word\" box (the pause panel 24 higher, the retro loop 24 lower, canvas "
    "1776 high), the release's retro line starts at the edge of `work/retro.md` |",
)
sub(
    "then the Verifier at the pushed head; `references/topics/cr-ship.md` |",
    "then the Verifier at the pushed head; `references/topics/cr-ship.md`; (L) \"pushed head\" on two "
    "lines, off its box's borders |",
)
sub(
    "`retro-route-chantier.md`, `references/retro-critic.md` |\n| `how-chantier-works` |",
    "`retro-route-chantier.md`, `references/retro-critic.md`; (L) a label on the line back to the "
    "intake says that a project point goes there, the GitHub issue being the `chantier` point's way "
    "instead (`<desc>` and texts too) |\n| `how-chantier-works` |",
)
sub(
    "`config/chantier.defaults.yml`, `README.md` |\n| `how-chantier-works-simple-direct` |",
    "`config/chantier.defaults.yml`, `README.md`; (L) the retro critic's \"started by\" arrow leaves the "
    "direct mode box, labelled \"the steering session (either mode)\" (`<desc>` and texts too), the demo "
    "explorer box widened off its title |\n| `how-chantier-works-simple-direct` |",
)
sub(
    "the example is not said to have had a critic; `references/topics/retro-route.md`, "
    "`retro-route-chantier.md`, `references/retro-critic.md` |",
    "the example is not said to have had a critic; `references/topics/retro-route.md`, "
    "`retro-route-chantier.md`, `references/retro-critic.md`; (L) the time gridlines stop around the "
    "labels they crossed, on the base already |",
)
sub(
    "the hub reads with no client under `--forge-always`; `AGENTS.md`, `docs/hosts.md` |",
    "the hub reads with no client under `--forge-always`; `AGENTS.md`, `docs/hosts.md`; (L) \"fetch\" "
    "and \"push\" on two lines, a box border ran through \"fetch · push\" (on the base already), and the "
    "\"events\" label moved off the server box's border |",
)
sub(
    "worktree; each SVG parsed as XML first (`work/render.py`, `work/check.py`). Looked at: no clipped or\n"
    "overlapping text from this change, no username or home folder.\n",
    "worktree; each SVG parsed as XML first (`work/render.py`, `work/check.py`). Looked at: no clipped or\n"
    "overlapping text, no username or home folder.\n"
    "\n"
    "Text, box and line crossings of the 13 drawings were also measured in headless Chrome\n"
    "(`work/crossings.py`, last run `work/scratch/r3-crossings-final.log`). What it still lists was left\n"
    "as drawn: connectors that cross panels and bands, folder tabs and badges over an edge, the\n"
    "\"your go\" box of `cr-lifecycle` straddling a band's edge, a pill on its own line, and curves that\n"
    "pass close to a text or a band's edge without touching it.\n",
)
path.write_bytes(text.replace("\n", newline).encode("utf-8"))
print("done")
