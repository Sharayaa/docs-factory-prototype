#!/usr/bin/env bash
# Publish a rendered draft preview to GitHub Pages (the gh-pages branch).
# Usage: scripts/publish_preview.sh <issue-number> <preview.html>
# Prints the public preview URL. Uses a temporary git worktree, so the
# current branch and working tree are never touched.
set -euo pipefail

n="$1"
html="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
[[ "$n" =~ ^[0-9]+$ ]] || { echo "Issue number must be numeric" >&2; exit 1; }
[[ -f "$html" ]] || { echo "Preview file not found: $2" >&2; exit 1; }

repo_root="$(git rev-parse --show-toplevel)"
tmp="$(mktemp -d)"
trap 'git -C "$repo_root" worktree remove --force "$tmp" >/dev/null 2>&1 || true; rm -rf "$tmp"' EXIT

git -C "$repo_root" fetch -q origin gh-pages
git -C "$repo_root" worktree add -q --detach "$tmp" origin/gh-pages
mkdir -p "$tmp/previews/issue-$n"
cp "$html" "$tmp/previews/issue-$n/index.html"
git -C "$tmp" add "previews/issue-$n/index.html"
if git -C "$tmp" diff --cached --quiet; then
  echo "Preview unchanged." >&2
else
  git -C "$tmp" commit -q -m "Preview for #$n"
  git -C "$tmp" push -q origin HEAD:gh-pages
fi

owner_repo="$(gh repo view --json nameWithOwner --jq .nameWithOwner)"
owner="${owner_repo%%/*}"; name="${owner_repo##*/}"
echo "https://$(echo "$owner" | tr '[:upper:]' '[:lower:]').github.io/$name/previews/issue-$n/"
