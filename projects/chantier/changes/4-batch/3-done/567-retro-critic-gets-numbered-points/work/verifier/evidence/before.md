# Before, at the base 0abd6260f56d0dfb950978a7dd407309fe5732a6

Same scratch project and the same `4-batch/retro-points.md` as in after.md.

```text
$ (base 0abd6260) chantier brief retro-critic --batch batch-01
chantier retro-critic for the Chief of Staff, in the project <demo>.
Read <demo>/.git/chantier/briefs/p/batch-01/none-retro-critic.md whole, first.
rc=0
points sections in the brief: 0
mentions of the first point: 0
planning folder lines: 0
--- facts
=== facts
CLI ($CHANTIER): uvx --from "<base checkout>" chantier --skill "<base checkout>/skills/chantier" <command> --batch batch-01
Repository: <demo>
batch: batch-01

$ (base) chantier brief retro-critic --points 4-batch/retro-points.md --batch batch-01
usage: chantier [-h] [--version] [--project PROJECT] [--profile PROFILE]
                [--skill SKILL]
                <command> ...
chantier: error: unrecognized arguments: --points
rc=2
$ (base) chantier brief retro-critic 4-batch/retro-points.md --batch batch-01
error: brief: retro-critic has no unit: give none (got '4-batch/retro-points.md')
rc=2
```
