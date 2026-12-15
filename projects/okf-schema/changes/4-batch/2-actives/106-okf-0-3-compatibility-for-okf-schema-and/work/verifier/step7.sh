source "$(dirname "$0")/lib.sh" "$1" step7
: "${WORKTREE:?set WORKTREE to the CR-106 worktree path}"
REPO="$WORKTREE"
SHA=$([ "$VAR" = head ] && echo 69ac145 || echo 867ad5b)
rm -rf "$RUN/s7"; mkdir -p "$RUN/s7"; cd "$RUN/s7"
( cd "$REPO" && git archive $SHA requirements examples src tests skills ) | tar -x 2>/dev/null
say "## 7. validation of the repo's own requirements and each example, tool $VAR on tree $SHA"
run okf-schema validate --path requirements/tiers
run okf-schema validate --path examples/ai-llm-knowledge-base
run okf-schema validate --path examples/okfkb-hw-knowledge-base
run okf-schema validate --path examples/okfreq-examples/requirements/tiers
run okfkb validate examples/okfkb-hw-knowledge-base
run okfreq validate requirements --prose --check-links --project-root .
run okfreq lint requirements --check --prose --check-links --project-root .
run okfreq update-coverage requirements --check
run okfreq trace requirements --json
run okfreq validate examples/okfreq-examples/requirements --check-links --project-root examples/okfreq-examples
