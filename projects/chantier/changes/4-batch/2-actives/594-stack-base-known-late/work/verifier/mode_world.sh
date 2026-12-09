#!/usr/bin/env bash
# A scratch project <name> with a batch of 2 CRs in mode <mode>: A pushed and shipped, B cut
# from main with one commit (lacking A's head). Usage: mode_world.sh <name> <mode>
V=$(cd "$(dirname "$0")" && pwd); SC=$V/../scratch; name=$1; mode=$2
export SCR=$SC/$name CHANTIER_HOST=claude
git init -q -b main $SCR && cd $SCR && git config user.name v && git config user.email v@e.x \
  && git config core.longpaths true && echo root > root.txt && git add root.txt && git commit -qm root
git init -q --bare -b main ../$name-remote.git
git remote add origin "$(cd .. && pwd -W)/$name-remote.git" && git push -q origin main
for t in "Cr a" "Cr b"; do bash $V/ch.sh file "$t" >/dev/null; done
for x in a b; do printf '# Cr %s\n\nDo it.\n' $x > .agents/changes/1-inbox/cr-$x/03-change-spec.md; done
bash $V/ch.sh open .agents/changes/1-inbox/cr-a .agents/changes/1-inbox/cr-b --default-branch main --mode $mode | head -2
export CHANTIER_BATCH=batch-01
bash $V/ch.sh foreman set local_foreman_t --epoch 1 >/dev/null
for c in CR-101 CR-102; do bash $V/ch.sh take $c --epoch 1 | grep -E "^(took|worktree:)"; done
for x in "101 a" "102 b"; do set -- $x; git worktree add -q -b chantier/batch-01/cr-$1-cr-$2 ../$name.worktrees/batch-01-CR-$1 HEAD; done
cd ../$name.worktrees/batch-01-CR-101 && echo a > a.txt && git add a.txt && git commit -qm A \
  && git push -q origin HEAD:chantier/batch-01/cr-101-cr-a
bash $V/ch.sh ship CR-101 https://forge.invalid/acme/demo/pull/1 --lease 1 | head -1
cd ../batch-01-CR-102 && echo b > b.txt && git add b.txt && git commit -qm B
echo "A head $(git -C ../batch-01-CR-101 rev-parse HEAD); B head $(git rev-parse HEAD); A in B? $(git merge-base --is-ancestor $(git -C ../batch-01-CR-101 rev-parse HEAD) HEAD; echo exit $?)"
