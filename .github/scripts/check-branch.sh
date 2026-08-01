#!/usr/bin/env bash
# Check one branch name against the house rules.
#
# The lefthook pre-push hook and the branch-name CI job both call it, so the
# rules live in exactly one place. See CONTRIBUTING.md.
#
# Usage:  check-branch.sh "<branch name>"

set -euo pipefail

TYPES='feat|fix|perf|refactor|docs|test|build|ci|chore|revert'
SLUG_LIMIT=48

branch="${1:-}"

[[ "$branch" == "main" ]] && exit 0

if [[ ! "$branch" =~ ^($TYPES)/[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
  echo "error: '$branch' is not <type>/<slug>" >&2
  echo "  types: ${TYPES//|/, }" >&2
  exit 1
fi

slug="${branch#*/}"
if (( ${#slug} > SLUG_LIMIT )); then
  echo "error: the slug is ${#slug} characters. The limit is $SLUG_LIMIT." >&2
  exit 1
fi
