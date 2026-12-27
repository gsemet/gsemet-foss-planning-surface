#!/usr/bin/env bash
# For each failed or re-run heavy run, list the integration jobs that failed (every attempt)
# and, for a failed stock-coexistence step, its failure line. Read-only.
repo=gsemet/markdown-okf-schema-studio
gh run list -R "$repo" --workflow ci.yml --limit 1000 --json databaseId,event,conclusion,attempt,headBranch \
  -q '.[] | select(.event!="pull_request" and (.conclusion=="failure" or .attempt>1)) | "\(.databaseId) \(.attempt) \(.headBranch)"' |
while read -r id attempts branch; do
  for ((a = 1; a <= attempts; a++)); do
    gh api "repos/$repo/actions/runs/$id/attempts/$a/jobs?per_page=100" \
      -q '.jobs[] | select(.conclusion=="failure" and (.name|startswith("integration"))) | "\(.id) \(.name)"' |
    while read -r job name; do
      step=$(gh api "repos/$repo/actions/jobs/$job/logs" --allow-escape-sequences | grep -m3 -E "STEP failed" | cut -c1-260)
      echo "run=$id attempt=$a branch=$branch job=$name :: ${step:-<no STEP failed line>}"
    done
  done
done
