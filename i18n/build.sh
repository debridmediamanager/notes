#!/usr/bin/env bash
# Build the whole site into .retype: English at the root, each translation under /<lang>/.
# Translations come from i18n/translate.py (cached in i18n/cache; new or changed sections are sent to
# the Claude API only when ANTHROPIC_TRANSLATE_KEY is set, otherwise they stay English for now).
set -uo pipefail
cd "$(dirname "$0")/.."
retype=$(command -v retype || echo "npx --yes retypeapp@latest")  # CI installs it globally; npx works on a Mac

python3 i18n/translate.py md --src . --out build/i18n
status=$?
[ "$status" -eq 0 ] || [ "$status" -ge 3 ] || exit "$status"  # 3 and 4 still build from the cache

# The Brazilian Portuguese guide has a separately narrated walkthrough.
# Switch only its player so both direct YouTube links remain available.
pt=build/i18n/pt/dmm/index.md
if [ -f "$pt" ]; then
  sed 's@youtube-nocookie.com/embed/B_F9QplC8LI@youtube-nocookie.com/embed/p4YGfweur5s@g' "$pt" > "$pt.tmp" &&
    mv "$pt.tmp" "$pt" || exit 1
fi

# Retype now and then crashes in its parallel file writer ("capacity ('-2') must be a non-negative value",
# "a concurrent update was performed on this collection"); the same build passes when run again.
build() {  # build <dir> <absolute output>
  (cd "$1" && $retype build --output "$2") && return
  echo "Retype crashed building $1, building it again"
  rm -rf "$2"
  (cd "$1" && $retype build --output "$2")
}

rm -rf .retype
build . "$PWD/.retype" || exit 1
for dir in build/i18n/*/; do
  lang=$(basename "$dir")
  # Built on its own and moved in: Retype failed to write files when building into the English output.
  rm -rf "build/site-$lang"
  build "$dir" "$PWD/build/site-$lang" || exit 1
  mv "build/site-$lang" ".retype/$lang"
  # Old URLs keep redirecting in every language.
  awk -v l="/$lang" '!/^#/ && NF >= 2 { to = ($2 ~ /^\//) ? l $2 : $2; print l $1, to, $3 }' _redirects >> .retype/_redirects
done
cp assets/favicon.ico .retype/favicon.ico  # search engines and browsers also ask for /favicon.ico directly
# Retype publishes a Markdown copy of every page (linked as rel=alternate, used by llms.txt). Keep them for
# tools but out of search results, where they showed up as duplicates of the pages.
printf '/*.md\n  X-Robots-Tag: noindex\n' > .retype/_headers
# Every page names its translations (hreflang) and one sitemap lists all languages for search engines.
python3 i18n/translate.py seo --site .retype --host notes.debridmediamanager.com || exit 1
git checkout -q -- retype.manifest 2>/dev/null || true  # retype rewrites the tracked manifest on every build
exit "$status"
