# CR-663: `just release`, what was run (round 1, Windows 11)

## `just --dry-run release`

The same nine commands from PowerShell and with `--shell sh --shell-arg -cu`:

```
uv run --script scripts/version.py check-claims patch
uv run --script scripts/release_notes.py --check --version "$(uv run --script scripts/version.py next patch)"
uvx ruff@0.17.5 format --check skills scripts
uvx ruff@0.17.5 check skills scripts
uv run --locked --group dev --with mypy==1.20.0 --with types-psutil mypy
uv lock --check
uvx --from nodejs-wheel==24.19.0 npx --yes @biomejs/biome@2.6.7 check skills/chantier/scripts/cli/src/chantier/clients/web
uv run --locked --group dev pytest -q -n auto --dist worksteal
uv run --script scripts/version.py commit-release patch
```

The `notes-file` line was also run for real under `sh` (`just --shell sh --shell-arg -cu notes-file`): exit 0.

## `just release` in a disposable clone (HEAD 0.19.0, next 0.19.1)

The clone held the change uncommitted, a claims file for 0.19.1 and a notes folder for it.

Invalid notes (no title): exit 1, before `lint`.

```
uv run --script scripts/version.py check-claims patch
uv run --script scripts/release_notes.py --check --version "$(uv run --script scripts/version.py next patch)"
release-notes: The notes must start with a title naming version 0.19
error: recipe `notes-file` failed on line 120 with exit code 1
```

Valid notes, the process tree killed by its id during `test`:

```
uv run --locked --group dev pytest -q -n auto --dist worksteal
bringing up nodes...
.............................[gw0] node down: Not properly terminated
```

For both runs `git status --porcelain` and `version.py show` (0.19.0) were the same after as before.

## Release Driver's brief

7,734 bytes before (the specification's measure at 1c951531), 7,960 after: the card's line is 226
bytes. `BRIEF_BYTES["release-driver"]`: 7,750 to 8,000.
