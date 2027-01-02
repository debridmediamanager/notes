# notes

Source for **[notes.debridmediamanager.com](https://notes.debridmediamanager.com/)**, the docs and guides for
[Debrid Media Manager](https://debridmediamanager.com/), [zurg](https://zurg.debridmediamanager.com/) and
[rex](https://rex.debridmediamanager.com/).

It is a [Retype](https://retype.com/) site. `npx retype build` must finish with 0 errors. Pushing `main` publishes it.
A page that moves keeps its old URL as a 301 line in `_redirects`. Include its old Markdown alternate and point it directly at the new Markdown file. Section landing pages use `index.md`. The build repeats each rule for every language.

Run `python3 checks/indexing.py .retype` after a multilingual build. It checks canonical URLs, language links, the [Cloudflare Pages rule limit](https://developers.cloudflare.com/pages/configuration/redirects/) and the old Markdown URLs recorded in `checks/fixtures/legacy-markdown.txt`.

`bash i18n/build.sh` builds English and every translation into `.retype/`, the way the workflow does.

## Video guides

The multilingual build runs `i18n/videos.py` after Retype. It adds VideoObject metadata to each guide with a player and creates one watch page per recording. English and Brazilian Portuguese watch pages include a transcript, a playlist and a link back to the full guide. The video sitemap at `/video-sitemap.xml` lists those pages and is linked from robots.txt.

To add a pair, include the English player and both YouTube links in the guide, add its `pt_player` line to `i18n/build.sh`, then record both videos in `i18n/videos.json`. Use the publication timestamp with its time zone and the duration in seconds from the public YouTube page. Verify the cover image and copy the transcript from the matching captions. Keep the slug stable.

Run `uv run --with websocket-client python checks/layout.py --base-url URL --cdp http://127.0.0.1:9222` after changing the header links or `_includes/head.html`. It loads pages at the widths where the header is tightest and fails when one is wider than the window.

Run `python3 checks/videos.py .retype` after a full build and `python3 checks/videos.py --live` after publication.

## Search engines, AI answers and link previews

After Retype, `i18n/metadata.py` gives every page one 1200x630 share card (its section's `assets/social-card-*.png`),
TechArticle and breadcrumb JSON-LD, its language's `og:locale` and the dates git has for its source. It also finishes
`llms.txt`. `python3 checks/metadata.py .retype` checks all of it. The dates need the whole git history, so CI checks
out with `fetch-depth: 0`; a shallow clone publishes no dates.

A page says what it is about in its front matter: `label` is the sidebar name, `title` the name search results and
previews show (add one when the heading alone means nothing elsewhere, like "TorBox") and `description` one or two
sentences of 60 to 170 characters. Without a description Retype takes the first paragraph.

After each publish `i18n/indexnow.py` tells Bing and the other IndexNow search engines which pages changed. It compares
titles, descriptions and text with the site that is live, so a new menu entry does not report every page. The key file
`48332078b64b13f9fcae6073dd384e45.txt` is public on purpose. A failed report is a warning and never stops a publish.

## Translations

Write English only. Every push to `main` translates what changed into Chinese, Spanish, Arabic, Indonesian,
Portuguese, French, Japanese, Russian and German with `i18n/translate.py` (Claude Haiku 5.5 through the Claude API, repository
secret `ANTHROPIC_TRANSLATE_KEY`) and publishes each language under `/<lang>/`. Translations are cached in
`i18n/cache/` by a hash of the English text, so only changed text costs anything; the workflow commits the cache
back as `chore: translations for …`. Do not edit the cache by hand: change the English and the next push
translates it again. Text whose translation fails the checks (code, links, tables, markup or the number of paragraphs changed, or the
model wrote a note of its own) is published in
English and tried again on the next push (a warning on the run). If the Claude API fails (key, credit) the run goes red.

Those checks see structure, not meaning, so a second, stronger model (`TRANSLATE_REVIEW_MODEL`, Claude Opus 5.5)
reads every new translation beside its English and corrects errors of meaning before it is cached: a reversed
statement, a wrong number, a term rendered as something else, a dropped clause. Each correction must still pass
the checks. Translations cached before the review existed are reviewed $2 worth per run
(`TRANSLATE_REVIEW_BUDGET`, counted from the tokens each review used);
`i18n/cache/<lang>.reviewed.json` records what has been reviewed. The run log lists every correction. Fixed
terms (the DMM wanted list, debrid) are in `WANTED`/`TERMS` in `translate.py`.

The same `translate.py` lives in notes, zurg-site and rex-site; change it in one and copy it
to the other two.

---

**More from DMM:** [Debrid Media Manager](https://debridmediamanager.com/) · [zurg](https://zurg.debridmediamanager.com/) · [rex](https://rex.debridmediamanager.com/) · [Docs](https://notes.debridmediamanager.com/) · [Sponsor](https://gatekeeper.debridmediamanager.com/) · [Discord](https://discord.com/invite/7u4YjMThXP) · [Reddit](https://www.reddit.com/r/debridmediamanager/)
