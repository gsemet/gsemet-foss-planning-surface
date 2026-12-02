# CR-536 verification

Head: 691f916c2b240d900ce24828ca41cb784fceecda

Base of the before: `a11c696f` (chantier/batch-33/cr-534-say-take-stack-every-time-a-stack-is-due), a detached worktree under `work/scratch/base`, removed at the end.
Runs: a scratch git project `work/scratch/proj` (removed at the end), the head's code run as
`uv run --no-sync --project <head worktree> chantier brief <role>` with `CHANTIER_HOST=<host>`, in the scratch project as working folder;
the base's code run through the head's venv with `PYTHONPATH=<base worktree>/skills/chantier/scripts/cli/src` (stderr printed `chantier.__file__` under the base worktree).
Brief copies in `verifier/evidence/` (home paths replaced by `<home>`, `<head worktree>`, `<base worktree>`, `<scratch project>`).
Long gate: waived (O-11, stack; validated by CR-548), not run. CI not judged.

## 1. The facts hold one `session title:` line built by the rule (691f916)

This machine: `python -c "import socket;print(socket.gethostname())"` -> `battlestation`; expected code `Battle`.

```text
$ grep -n "session title" griller-<host>.md   (per host)
claude:  64:session title: [Battle] 💬 Proj · Griller   (+ line 10, the card's step 2, not facts)
t3code:  64:session title: [Battle] 💬 Proj · Griller
copilot: 64:session title: [Battle] 💬 Proj · Griller
```

Exactly one `^session title:` line per brief, under `=== facts` (lines 55-64 of the file; project `proj` -> `Proj`).

Faked name (`python -c "import socket,sys;socket.gethostname=lambda:'<m>';from chantier.cli import main;sys.argv=['chantier','brief','griller'];main()"`, claude host):

```text
mac -> session title: [Mac] 💬 Proj · Griller
BattleStation -> session title: [Battle] 💬 Proj · Griller
gaetans-macbook.local -> session title: [Gaetan] 💬 Proj · Griller
```

PASS.

## 2. The card holds Seat, Title, Subject in order and no bare pointer (691f916)

`griller-claude.md` lines 8-12: `## Start`, then `1. **Seat.** Read it: $CHANTIER seat ...`, `2. **Title.** Rename the session to the facts' session title: line by the host's means (the set-own-title row below) ...`, `3. **Subject.** Once the user's subject is known ...`.
`grep -c "Your seat and title" griller-*.md` -> 0 in the three; `griller-claude-base.md` (base) holds it. PASS.

## 3. `set-own-title` in the host rows on t3code, claude, copilot (691f916)

```text
$ awk '/^=== host rows/{p=1} p&&/^set-own-title/' griller-<host>.md
claude:  set-own-title: Set a session's own title (untested)
t3code:  set-own-title: Set a session's own title (proved)
copilot: set-own-title: Set a session's own title (untested)
```

PASS (marks unchanged, as the spec says).

## 4. Chief of Staff and Foreman hold no `session title:` line; CoS facts unchanged (691f916)

```text
$ grep -c "^session title:" foreman-claude-head.md chief-*-head.md
foreman-claude-head.md:0  chief-claude-head.md:0  chief-copilot-head.md:0  chief-t3code-head.md:0
$ diff <(base CoS brief, plugin root -> <ROOT>) <(head CoS brief, plugin root -> <ROOT>)   # claude, t3code
diff exit 0 (both hosts)
```

The whole Chief of Staff brief, facts included, is identical between base and head once the plugin root is normalized. (The Foreman's card line "- Set your prompt's session title." is its own card text, not a facts line.) PASS.

## 5. Byte figure (691f916)

`git diff HEAD~1 -- tests/test_brief_bytes.py`: `"griller": 6_500` -> `"griller": 7_300`.
`pytest -q -s tests/test_brief_bytes.py -k griller` -> `brief-bytes role=griller bytes=7244` (<= 7,300; 7,244 rounded up to the next 100 is 7,300).
Own measure with the test's normalization (paths as one byte): head 7,232 bytes (code `Battle`, 6 characters), base 6,434. PASS.

## 6. Tests (691f916)

```text
$ cd skills/chantier/scripts/cli && uv run --no-sync --project <head worktree> pytest -q tests/test_brief.py tests/test_brief_bytes.py tests/test_card_names.py tests/test_card_homes.py
84 passed in 122.61s (0:02:02)
```

PASS.

## 7. The PR's description (691f916)

`gh pr view 512 --json body,headRefOid` -> head `691f916c2b24...`, draft. Its Deliverables (the steps, `session title: [Battle] 💬 Chantier · Griller`, the t3code `set-own-title` row), the 6,500 -> 7,300 figure and its 7,244 measure match what I ran. Its local-gate lines (`just check` 3102 passed, `just eval-dry-run` 26 of 26) match the brief's notes and gate log; not rerun by me. PASS.

VERIFIED
