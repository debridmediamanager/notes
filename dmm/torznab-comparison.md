---
label: Compare Torznab feeds
icon: table
order: 58
description: "Which Torznab feed should I use for Real-Debrid? Compare DMM's full and cached-only results on four open films and repeat the check in Sonarr, Radarr or Prowlarr."
---

# Which Torznab indexer should I use for Real-Debrid?

For Sonarr or Radarr, start with **DMM's cached-only feed** if you only want releases that DMM currently records as available on Real-Debrid. For a rare title with no results, check the full feed before changing the rest of your setup. Both feeds require [sponsorship](../guides/sponsorship.md).

| Your goal | URL to use | Trade-off |
|---|---|---|
| Avoid waiting for a torrent to finish | `https://debridmediamanager.com/api/torznab/rd/cached` | Fewer results. A cache record can go stale. |
| See what else is available | `https://debridmediamanager.com/api/torznab/rd` | Includes uncached releases. A grab may need time to finish or fail if nobody seeds it. |

DMM is the indexer in both cases. Add it [directly to Sonarr or Radarr](sonarr-radarr-indexer.md) or [manage it with Prowlarr](prowlarr.md). If you already use Prowlarr, keep one copy of the feed there so you can change it in one place.

## What changes when you add /cached?

For *Sintel*, the first page of the full Real-Debrid feed contained 100 releases. Five had DMM's cache marker. The filtered feed returned five. For *Tears of Steel*, the full AllDebrid feed returned 69 releases, and the filtered feed returned none. In both cases the indexer was working.

Each cell shows **cached-only results / full feed results** on the first page. We queried DMM on December 12, 2026.

| Film | Real-Debrid | AllDebrid | Debrid-Link |
|---|---:|---:|---:|
| Sintel | 5 / 100 | 2 / 100 | 0 / 100 |
| Big Buck Bunny | 5 / 66 | 4 / 88 | 1 / 88 |
| Tears of Steel | 6 / 56 | 0 / 69 | 0 / 69 |
| Elephants Dream | 1 / 28 | 0 / 35 | 0 / 35 |

## Check your own results

1. Choose one movie. Use one provider for both searches and keep the category and quality filters the same.
2. Run an interactive search using just the cached feed. Record the count and check which indexer supplied the results.
3. Compare it with the same search using the full feed. If you have automatic searches enabled, use a separate test profile so a broader feed can't trigger an unwanted grab.
4. Look for **100 seeders** on DMM results. DMM uses this value as a cache marker. It doesn't count people sharing the file. Other indexers may use that field differently.

A zero on both feeds tells you less. Check the movie ID, categories and [indexer test](sonarr-radarr-indexer.md#when-something-is-wrong) before concluding that the provider has nothing.

## How we counted

We made 24 live Torznab requests. We used `t=movie`, a first-page limit of 100, and IMDb IDs `1727587`, `1254207`, `2285752` and `0807840`, in table order. For each film and provider we counted RSS items on the full feed and then on the cached-only feed. In all 12 pairs the filtered count matched the number of items marked with 100 seeders on the first full page.

These are DMM's records for four films. A page of 100 may have more results beyond it. We didn't request files from the providers, verify playback or measure their overall catalogues. The sample is too small to rank subscriptions.
