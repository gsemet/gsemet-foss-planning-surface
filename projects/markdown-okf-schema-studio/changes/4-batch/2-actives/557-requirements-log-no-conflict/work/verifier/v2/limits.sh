#!/usr/bin/env bash
# Second verification of CR-557, F1: union rebases of entries with identical lines. Usage: limits.sh <worktree> <scratch dir>
set -u
W="$1"; S="$2"
PY="$W/.venv/Scripts/python.exe"
export GIT_AUTHOR_NAME=Probe GIT_AUTHOR_EMAIL=probe@example.com GIT_COMMITTER_NAME=Probe GIT_COMMITTER_EMAIL=probe@example.com
G="git -c commit.gpgsign=false -c core.autocrlf=false"
L=requirements/tiers/log.md
mkdir -p "$S/l/requirements/tiers"; cd "$S/l" || exit 1
$G init -q -b main .
git -C "$W" show HEAD:.gitattributes > .gitattributes
git -C "$W" show HEAD:$L > $L
$G add -A; $G commit -qm base
echo "head $(git -C "$W" rev-parse HEAD); $(git check-attr merge -- $L)"
insert() {
  "$PY" -I -c '
import sys,re
p="requirements/tiers/log.md"
s=open(p,encoding="utf-8",newline="").read()
b=sys.stdin.read()
i=re.search(r"^## \d{4}-",s,re.M).start()
open(p,"w",encoding="utf-8",newline="").write(s[:i]+b+"\n"+s[i:])'
}
flow() {
  echo "-- flow $1"
  $G checkout -q -b "$1-a" main; printf '%b' "$2" | insert; $G commit -qam a
  $G checkout -q -b "$1-b" main; printf '%b' "$3" | insert; $G commit -qam b
  $G rebase "$1-a" >/dev/null 2>&1; echo "rebase exit $?"
  "$PY" "$W/scripts/requirements_log.py" $L
  "$PY" "$W/scripts/requirements_log.py" --check $L
  awk 'NR>1 && /^## 2026-/{exit} {print}' $L
  $G checkout -q -- .; $G checkout -q main
}
flow shared-tail \
  '## 2099-01-02\n\n### Split A (CR-A)\n\n- Moved: markers of A.\n- No requirement changes.\n' \
  '## 2099-01-02\n\n### Split B (CR-B)\n\n- Moved: markers of B.\n- No requirement changes.\n'
flow shared-block-in-the-middle \
  '## 2099-01-02\n\n### Fix A\n\nReason: A.\n\n- Common 1.\n- Common 2.\n- Common 3.\n- Common 4.\n- Common 5.\n\n- Code: src/a.ts.\n' \
  '## 2099-01-02\n\n### Fix B\n\nReason: B.\n\n- Common 1.\n- Common 2.\n- Common 3.\n- Common 4.\n- Common 5.\n\n- Code: src/b.ts.\n'
