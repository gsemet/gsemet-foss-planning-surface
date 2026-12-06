#!/usr/bin/env bash
# Verifier probe: union rebase of two entries that share identical lines. Usage: shared_lines.sh <worktree> <scratch dir>
set -u
W="$1"; S="$2"
PY="$W/.venv/Scripts/python.exe"
export GIT_AUTHOR_NAME=Probe GIT_AUTHOR_EMAIL=probe@example.com GIT_COMMITTER_NAME=Probe GIT_COMMITTER_EMAIL=probe@example.com
G="git -c commit.gpgsign=false -c core.autocrlf=false"
mkdir -p "$S/c/requirements/tiers"; cd "$S/c" || exit 1
$G init -q -b main .
git -C "$W" show HEAD:.gitattributes > .gitattributes
git -C "$W" show HEAD:requirements/tiers/log.md > requirements/tiers/log.md
$G add -A; $G commit -qm base

# insert <block file>: above the first date heading
insert() {
  "$PY" -I -c '
import sys,re
p="requirements/tiers/log.md"
s=open(p,encoding="utf-8",newline="").read()
b=sys.stdin.read()
i=re.search(r"^## \d{4}-",s,re.M).start()
open(p,"w",encoding="utf-8",newline="").write(s[:i]+b+"\n"+s[i:])'
}
flow() { # name entryA entryB
  echo "-- flow $1"
  $G checkout -q -b "$1-a" main; printf '%b' "$2" | insert; $G commit -qam a
  $G checkout -q -b "$1-b" main; printf '%b' "$3" | insert; $G commit -qam b
  $G rebase "$1-a" 2>&1; echo; echo "rebase exit $?"
  "$PY" "$W/scripts/requirements_log.py" requirements/tiers/log.md
  sed -n '1,/^## 2026-/p' requirements/tiers/log.md
  $G checkout -q -- .; $G checkout -q main
}
# Entries in the shipped log's style: a Reason line, bullets, with some identical lines.
flow shared-tail \
  '## 2099-01-02\n\n### Split A (CR-A)\n\nReason: CR-A.\n\n- Moved: markers of A.\n- No requirement changes.\n' \
  '## 2099-01-02\n\n### Split B (CR-B)\n\nReason: CR-B.\n\n- Moved: markers of B.\n- No requirement changes.\n'
flow shared-middle \
  '## 2099-01-02\n\n### Fix A\n\nReason: CR-A.\n\n- SwRS-X-001 (proposed, changed): text A.\n\nNo approved requirement is touched.\n\n- Code: src/a.ts.\n' \
  '## 2099-01-02\n\n### Fix B\n\nReason: CR-B.\n\n- SwRS-X-002 (proposed, changed): text B.\n\nNo approved requirement is touched.\n\n- Code: src/b.ts.\n'
