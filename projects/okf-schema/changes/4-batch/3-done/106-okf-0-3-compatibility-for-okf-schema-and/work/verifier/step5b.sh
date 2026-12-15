source "$(dirname "$0")/lib.sh" "$1" step5b
: "${WORKTREE:?set WORKTREE to the CR-106 worktree path}"
rm -rf "$RUN/s5b"; mkdir -p "$RUN/s5b"; cd "$RUN/s5b"
( cd $WORKTREE && git archive 69ac145 requirements src tests skills examples/okfreq-examples/showcase.py ) | tar -x
git init -q .; git config user.email v@example.invalid; git config user.name v; git config core.autocrlf false
git add -A 2>/dev/null; git commit -qm copy 2>/dev/null
say "## 5b. copy of requirements/ with sources and tests ($VAR)"
run okfreq update-coverage requirements --check
F=requirements/tiers/swrs/core/SwRS-OKFSCHEMA-CORE-003.md
sed -i '/^- src\/okf_schema\/cli.py$/d' $F
say "-- made one generated field out of date: removed '- src/okf_schema/cli.py' from implemented_in_files of CORE-003"
git commit -qam stale-field 2>/dev/null
run okfreq update-coverage requirements --check
run okfreq update-coverage requirements
say "-- git diff after update-coverage vs the committed stale copy"
git status --short | scrub >> "$LOG"
git diff --stat 2>&1 | grep -v ^warning | scrub >> "$LOG"
git diff 2>&1 | grep -v ^warning | head -60 | scrub >> "$LOG"
run okfreq update-coverage requirements --check
