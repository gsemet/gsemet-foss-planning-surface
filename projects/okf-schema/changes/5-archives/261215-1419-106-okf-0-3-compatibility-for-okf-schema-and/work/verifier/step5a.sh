source "$(dirname "$0")/lib.sh" "$1" step5a
: "${WORKTREE:?set WORKTREE to the CR-106 worktree path}"
SRC="$WORKTREE/examples/ai-llm-knowledge-base"
rm -rf "$RUN/s5a"; mkdir -p "$RUN/s5a"; cd "$RUN/s5a"
cp -r "$SRC" ex
git init -q .; git config user.email v@example.invalid; git config user.name v; git config core.autocrlf false; git config core.safecrlf false
git add -A 2>/dev/null; git commit -qm ex 2>/dev/null
say "## 5a. copy of examples/ai-llm-knowledge-base ($VAR); declared version:"; grep -n okf_version ex/index.md | scrub >> "$LOG"
run okf-schema validate --path ex
say "-- add one Markdown link: function-calling.md -> rag.md"
printf '\nSee also [RAG](rag.md).\n' >> ex/concepts/function-calling.md
git commit -qam link-added -- 2>/dev/null; git reset -q --soft HEAD~1 2>/dev/null; git reset -q 2>/dev/null
git stash list >/dev/null
git diff > before-lint.diff 2>/dev/null
run okf-schema lint --path ex
say "-- git diff --stat after lint, relative to the tree with only the body line appended"
cp ex/concepts/function-calling.md /dev/null
git diff --stat 2>&1 | grep -v "^warning" | scrub >> "$LOG"
say "-- git diff (frontmatter and body hunks), lint only; the appended body line is in the first diff"
git diff -U1 2>&1 | grep -v "^warning" | scrub >> "$LOG"
run okf-schema lint --path ex
