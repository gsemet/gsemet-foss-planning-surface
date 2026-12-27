#!/usr/bin/env bash
# stock-coexistence lines, VS Code and runner image of integration (1), passing and failing runs. Read-only.
repo=gsemet/markdown-okf-schema-studio
for spec in 52125631064:1 52125631064:2 52126139332:1 52129319714:1 52118579560:1 52095894346:1 52094088039:1 49003770071:1 48379955854:1 48424221920:1 47695277946:1; do
  id=${spec%:*}; a=${spec#*:}
  job=$(gh api "repos/$repo/actions/runs/$id/attempts/$a/jobs?per_page=100" -q '.jobs[] | select(.name=="integration (1)") | .id')
  echo "== run $id attempt $a job $job"
  gh api "repos/$repo/actions/jobs/$job/logs" --allow-escape-sequences |
    grep -E "STEP (done|failed): stock-coexistence|vscode-linux-x64-[0-9.]+ *$|Downloaded VS Code|Image: ubuntu|Version: 20[0-9]{6}|^.{29}(actual|expected|  actual|  expected)|actual: |expected: |stockCoexistence\.test\.js:[0-9]+" | cut -c30-330 | head -12
done
