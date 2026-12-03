#!/usr/bin/env bash
# Reproduces every figure of diagnosis.md. Run from the CR's worktree, after `just compile` or the
# build of `just check`. Needs PROBE_TMP (a scratch folder) and, for the base figures, BASE: a built
# export of origin/main with a node_modules link. Prints no path of this machine.
set -u
D="$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd)"
WT="$(pwd -W 2>/dev/null || pwd)"
export PROBE_VARIANTS_FILE="$D/variants.cjs"
FIVE=alllines,inplace,widthheld,nofirstrule,nolinecss
SIX=$FIVE,nohoversibling
ALL=save-patch-first,save-post-first,save-patch-only,identical,edit-word,edit-addline
probe() { fnm exec -- node --import ./scripts/register-myst-patches.mjs "$D/probe.cjs" "$WT" "$@" 2>&1; }
totals() { probe "$@" | grep -E '^===|rror' | sed -E 's/^=== [^|]*\| //; s/; largest [0-9]+//'; }

echo "## current change, read mode (shipped = what test/page/commentRestyle.test.ts plays)"; totals "shipped,$ALL" none
echo "## current change, edit mode"; PROBE_EDIT=1 totals "$ALL" none
echo "## each prototype alone, read mode"
for v in endline alllines inplace widthheld nofirstrule nolinecss keepplaced; do totals save-patch-first,edit-word,edit-addline "$v"; done
echo "## five prototypes, read mode"; totals "shipped,$ALL" "$FIVE"
echo "## five prototypes, one left out, read mode"
for v in inplace,widthheld,nofirstrule,nolinecss alllines,widthheld,nofirstrule,nolinecss alllines,inplace,nofirstrule,nolinecss alllines,inplace,widthheld,nolinecss alllines,inplace,widthheld,nofirstrule; do totals save-patch-first,save-post-first,edit-word "$v"; done
echo "## five prototypes, edit mode"; PROBE_EDIT=1 totals "$ALL" "$FIVE"
echo "## six prototypes (and the hover sibling rules off), edit mode"; PROBE_EDIT=1 totals "$ALL" "$SIX"
echo "## six prototypes, read mode"; totals "$ALL" "$SIX"
echo "## steps of one save, current change, read mode (style flushed after each step)"
probe save-patch-first none --steps | grep -E '^ +[0-9]+ ' | sed -E 's/  \[.*//'
echo "## steps of one save, five prototypes, read mode"
probe save-patch-first "$FIVE" --steps | grep -E '^ +[0-9]+ ' | sed -E 's/  \[.*//'
echo "## steps of one save, six prototypes, edit mode"
PROBE_EDIT=1 probe save-patch-first "$SIX" --steps | grep -E '^ +[0-9]+ ' | sed -E 's/  \[.*//'
echo "## ordering: the thread post before the content patch (state of the new thread at that moment)"
probe save-post-first none | grep -oE '"renderMs":[0-9]+|"afterEarlyPost":\{[^}]*\}'
echo "## line attributes of the new render missing from the live page after the patch (0 = none)"
for v in none "$FIVE"; do echo "$v: $(probe save-patch-first "$v" | grep -oE '"staleLineAttributes":[0-9]+')"; PROBE_EDIT=1; export PROBE_EDIT; echo "$v edit: $(probe save-patch-first "$v" | grep -oE '"staleLineAttributes":[0-9]+')"; unset PROBE_EDIT; done
echo "## final page content: lines differing between current and five prototypes (every element and attribute)"
mkdir -p "$PROBE_TMP/dom"; rm -f "$PROBE_TMP"/dom/*.txt
for v in none "$FIVE"; do PROBE_DOM="$PROBE_TMP/dom" probe "$ALL" "$v" >/dev/null; PROBE_EDIT=1 PROBE_DOM="$PROBE_TMP/dom" probe "$ALL" "$v" >/dev/null; done
for f in "$PROBE_TMP"/dom/*.none.txt; do s="${f%.none.txt}"; o="$s.${FIVE//,/+}.txt"; echo "$(basename "$s"): $(diff "$f" "$o" | grep -c '^[<>]') of $(wc -l < "$f")"; done
if [ -n "${BASE:-}" ]; then
  echo "## origin/main, read mode"
  (cd "$BASE" && fnm exec --version-file-strategy recursive -- node --import ./scripts/register-myst-patches.mjs "$D/probe.cjs" "$BASE" identical,edit-word,edit-word-nothreads,edit-addline 2>&1) | grep -E '^===|rror' | sed -E 's/^=== [^|]*\| //; s/; largest [0-9]+//'
  echo "## origin/main, edit mode"
  (cd "$BASE" && PROBE_EDIT=1 fnm exec --version-file-strategy recursive -- node --import ./scripts/register-myst-patches.mjs "$D/probe.cjs" "$BASE" identical,edit-word,edit-addline 2>&1) | grep -E '^===|rror' | sed -E 's/^=== [^|]*\| //; s/; largest [0-9]+//'
fi
echo "## shipped test"
STUDIO_REQUIRE_CHROMIUM=1 fnm exec -- node scripts/node-test.mjs unit "out/test/page/commentRestyle.test.js" 2>&1 | grep -E 'restyled|(pass|fail) [0-9]'
