# After, at df020dad3e865c126cbf4835ac9b3eeb245f2c4c

`4-batch/retro-points.md`, in the planning folder of a scratch project:

```text
## 2026-12-03, CR-001

- [chantier] the retro critic was given no point: pass the points file to brief
  evidence: `4-batch/events.jsonl`
  home: skills/chantier/scripts/cli
  count: 2
- [project] two colour tests fail with NO_COLOR set: unset it in the test
  evidence: `4-batch/STATUS.md`
  count: 1
```

`chantier brief retro-critic --points 4-batch/retro-points.md --batch batch-01` (exit 0) prints:

```text
chantier retro-critic for the Chief of Staff, in the project <demo>.
Read <demo>/.git/chantier/briefs/p/batch-01/none-retro-critic.md whole, first.
```

The brief it names, from `=== facts` to the host rows:

```text
=== facts
CLI ($CHANTIER): uvx --from "<head checkout>" chantier --skill "<head checkout>/skills/chantier" <command> --batch batch-01
Repository: <demo>
batch: batch-01
planning folder: <demo>/.agents/changes

=== points
1. [chantier] the retro critic was given no point: pass the points file to brief
  evidence: `4-batch/events.jsonl`
  home: skills/chantier/scripts/cli
  count: 2
2. [project] two colour tests fail with NO_COLOR set: unset it in the test
  evidence: `4-batch/STATUS.md`
  count: 1

=== host rows: t3code
```

`chantier brief retro-critic --batch batch-01`, no `--points` (exit 2, nothing on stdout, no brief written):

```text
error: brief: retro-critic: no point to judge (no --points <file>); start no critic: help retro-critic
```

Every refusal run:

```text
$ brief retro-critic --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: no point to judge (no --points <file>); start no critic: help retro-critic
$ brief retro-critic
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: no point to judge (no --points <file>); start no critic: help retro-critic
$ brief retro-critic --points ../f/empty.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: ../f/empty.md holds no point to judge; start no critic: help retro-critic
$ brief retro-critic --points ../f/headings.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: ../f/headings.md holds no point to judge; start no critic: help retro-critic
$ brief retro-critic --points ../f/bare.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: ../f/bare.md holds no point to judge; start no critic: help retro-critic
$ brief retro-critic --points ../f/prose.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: ../f/prose.md line 2 is not a point: a point is a "- " item, its further lines indented
$ brief retro-critic --points ../f/indent-first.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: ../f/indent-first.md line 1 is not a point: a point is a "- " item, its further lines indented
$ brief retro-critic --points ../f/indent-after-heading.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: ../f/indent-after-heading.md line 4 is not a point: a point is a "- " item, its further lines indented
$ brief retro-critic --points ../f/star.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: ../f/star.md line 2 is not a point: a point is a "- " item, its further lines indented
$ brief retro-critic --points ../f/multicomment.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: retro-critic: ../f/multicomment.md line 2 is not a point: a point is a "- " item, its further lines indented
$ brief retro-critic --points ../f/latin1.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: cannot read ../f/latin1.md: not UTF-8 (invalid continuation byte)
$ brief retro-critic --points ../f/utf16.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: cannot read ../f/utf16.md: not UTF-8 (invalid start byte)
$ brief retro-critic --points ../f/does-not-exist.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: cannot read ../f/does-not-exist.md: No such file or directory
$ brief retro-critic --points ../f --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: cannot read ../f: Permission denied
$ brief retro-critic --points  --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: cannot read .: Permission denied
$ brief coder --points ../f/empty.md --batch batch-01
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: --points is for retro-critic only, not coder
$ brief chief-of-staff --points x.md
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: --points is for retro-critic only, not chief-of-staff
$ brief spec-critic --points x.md
rc=2 stdout_bytes=0 stderr_lines=1 briefs=0 state_unchanged=yes
error: brief: --points is for retro-critic only, not spec-critic
```

An external planning surface, no batch open, `--points 4-batch/retro-points.md` run from the code repository:

```text
=== facts
CLI ($CHANTIER): uvx --from "<head checkout>" chantier --skill "<head checkout>/skills/chantier" --project "<surface>/projects/q" <command>
Repository: <surface>/projects/q/.repo
planning folder: <surface>/projects/q/changes

=== points
1. [chantier] external surface point
  evidence: `5-archives/batches/batch-00.md`

```
