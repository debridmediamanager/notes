#!/usr/bin/env bash
# Commits the translation cache this build wrote and pushes it to main.
#
# Another push can land on main while a build runs. The pull that replays this
# commit on top of it is a rebase, and a rebase commits too, so it needs the
# bot's identity as much as the first commit does. On 2026-12-12 only the commit
# had it: the pull failed with "empty ident name", left the rebase half done,
# and every retry then failed on "Your index contains uncommitted changes".
set -u

export GIT_AUTHOR_NAME="github-actions[bot]" GIT_COMMITTER_NAME="github-actions[bot]"
export GIT_AUTHOR_EMAIL="41898282+github-actions[bot]@users.noreply.github.com"
export GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
sha="${GITHUB_SHA:-$(git rev-parse HEAD)}"

git add i18n/cache
git diff --cached --quiet && exit 0
git commit -q -m "chore: translations for ${sha::8}" || exit 1

for _ in 1 2 3; do
  if git pull -q --rebase origin main && git push -q origin HEAD:main; then
    exit 0
  fi
  # A rebase that stopped part way blocks the next pull; start the next try clean.
  git rebase --abort 2>/dev/null
  sleep "${KEEP_RETRY_SECONDS:-5}"
done
exit 1
