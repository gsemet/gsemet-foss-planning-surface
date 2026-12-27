#!/usr/bin/env bash
# Count stock-coexistence results in every job of the failing run. Read-only.
repo=gsemet/markdown-okf-schema-studio
gh api "repos/$repo/actions/runs/52125631064/jobs?per_page=100&filter=all" -q '.jobs[] | select(.name|test("stress|integration")) | "\(.id) \(.run_attempt) \(.conclusion) \(.name)"' |
while read -r job a c name; do
  echo "== $name attempt $a $c"
  gh api "repos/$repo/actions/jobs/$job/logs" --allow-escape-sequences | grep -oE "STEP (done|failed): stock-coexistence.{0,120}" | sed -E 's/\([0-9]+ ms\)//' | cut -c1-120 | sort | uniq -c
done
