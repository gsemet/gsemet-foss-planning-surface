#!/usr/bin/env bash
# Commits of main with their associated pull requests, as JSON lines. Usage: fetch-prs.sh <out>
cursor=null
: > "$1"
for page in 1 2 3 4 5 6; do
  r="$(gh api graphql -f query="query { repository(owner:\"gsemet\",name:\"markdown-okf-schema-studio\") { object(oid:\"e5a8b1106238beda33164b51673f48d7c02c48f4\") { ... on Commit { history(first:60, after:$cursor) { pageInfo { endCursor hasNextPage } nodes { oid messageHeadline associatedPullRequests(first:3) { nodes { number title body } } } } } } } }")" || exit 1
  printf '%s\n' "$r" >> "$1"
  cursor="\"$(printf '%s' "$r" | python -I -c 'import json,sys;print(json.load(sys.stdin)["data"]["repository"]["object"]["history"]["pageInfo"]["endCursor"])')\""
done
