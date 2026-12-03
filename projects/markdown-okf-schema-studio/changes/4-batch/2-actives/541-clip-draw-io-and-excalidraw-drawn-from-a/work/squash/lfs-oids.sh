#!/bin/sh
# Lists every Git LFS pointer a commit adds or changes against its parent:
# "<commit> <oid> <size> <path>". Usage: lfs-oids.sh <repo> <commit>...
repo=$1
shift
for commit in "$@"; do
  git -C "$repo" diff-tree -r --no-commit-id --no-renames "$commit" |
    while read -r _om _nm _old new status path; do
      [ "$status" = D ] && continue
      head=$(git -C "$repo" cat-file blob "$new" | head -c 200 | tr -d '\0')
      case $head in
        "version https://git-lfs.github.com/spec/"*)
          oid=$(git -C "$repo" cat-file blob "$new" | sed -n 's/^oid sha256://p')
          size=$(git -C "$repo" cat-file blob "$new" | sed -n 's/^size //p')
          printf '%s %s %s %s\n' "$(git -C "$repo" rev-parse --short=8 "$commit")" "$oid" "$size" "$path"
          ;;
      esac
    done
done
