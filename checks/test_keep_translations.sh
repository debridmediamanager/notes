#!/usr/bin/env bash
# Replays the race that failed the publish run of 1b93d75b on 2026-12-12: main
# moves while a build runs, on a runner with no git identity configured.
# The translation commit must still reach main on top of the other push.
#
# Usage: bash checks/test_keep_translations.sh [path/to/keep_translations.sh]
set -euo pipefail

script="$(realpath "${1:-$(dirname "$0")/../i18n/keep_translations.sh}")"

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
# No ~/.gitconfig, as on the runner, and no identity guessed from the user and
# host either: the runner's user has no name, so git refused ("empty ident name").
export HOME="$work/home" GIT_CONFIG_NOSYSTEM=1
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=user.useConfigOnly GIT_CONFIG_VALUE_0=true
mkdir -p "$HOME"
as() { GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t git "$@"; }

git init -q --bare -b main "$work/origin.git"
as clone -q "$work/origin.git" "$work/seed" 2>/dev/null
mkdir -p "$work/seed/i18n/cache"
echo '{}' > "$work/seed/i18n/cache/de.json"
echo base > "$work/seed/page.md"
(cd "$work/seed" && as add -A && as commit -q -m base && as push -q origin HEAD:main)

# The build checks out main and writes a translation.
as clone -q "$work/origin.git" "$work/runner"
echo '{"a":"b"}' > "$work/runner/i18n/cache/de.json"

# Meanwhile someone pushes a page edit.
(cd "$work/seed" && echo edit > page.md && as commit -q -am edit && as push -q origin HEAD:main)

(cd "$work/runner" && KEEP_RETRY_SECONDS=0 GITHUB_SHA=0123456789 bash "$script") || {
  echo "FAIL: the translation commit did not reach main"; exit 1; }

as clone -q "$work/origin.git" "$work/check"
cd "$work/check"
[[ "$(cat page.md)" == edit ]] || { echo "FAIL: the other push was lost"; exit 1; }
[[ "$(cat i18n/cache/de.json)" == '{"a":"b"}' ]] || { echo "FAIL: the translation is not on main"; exit 1; }
git log -1 --format=%s | grep -q "^chore: translations for 01234567$" || { echo "FAIL: unexpected head commit"; exit 1; }
echo "ok: translations reached main on top of a concurrent push"
