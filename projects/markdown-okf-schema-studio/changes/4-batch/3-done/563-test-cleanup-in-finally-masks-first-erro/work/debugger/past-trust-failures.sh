#!/bin/sh
# Lists every failed `acceptance (trust-security)` job among the last failed ci.yml runs, with the
# assertion line of its log. Read-only calls to GitHub.
repo=gsemet/markdown-okf-schema-studio
for run in $(gh run list -R "$repo" --workflow ci.yml --status failure --limit 150 --json databaseId --jq '.[].databaseId'); do
  gh api "repos/$repo/actions/runs/$run/jobs?per_page=100&filter=all" \
    --jq '.jobs[] | select(.name == "acceptance (trust-security)" and .conclusion == "failure") | "\(.id) \(.head_sha[0:8]) \(.head_branch) \(.started_at)"' |
  while read -r job sha branch at; do
    line=$(gh api "repos/$repo/actions/jobs/$job/logs" | grep -m1 -E 'STEP failed|Timed out|AssertionError' | cut -c1-260)
    printf 'run %s job %s %s %s %s\n    %s\n' "$run" "$job" "$sha" "$branch" "$at" "$line"
  done
done
echo done
