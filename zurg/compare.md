---
label: Compare media servers
icon: git-compare
order: 75
---

# Comparing zurg, Decypharr, NzbDav, AltMount and Warpbox

## What happens when a file stops playing?

A torrent can still appear in a Real-Debrid account after its file links stop working. zurg checks a sample link before marking the files playable. Its repair worker can re-add a release. When repair is enabled and none of the accounts holding a torrent can recover it, zurg offers its hash to other configured accounts and keeps a copy if one already has it cached. A permanent failure also gives zurg’s Plex trash sweep a reason to remove the missing library entry without waiting out the usual grace period. [Real-Debrid guide](providers/realdebrid.md) · [Repair and cross-account recovery](internals/architecture.md#repair) · [Plex trash sweep](internals/plex-trash-sweep.md)

A Real-Debrid add can return `451 infringing_file` for two different reasons. zurg checks the release name against the provider's known filename rules. Its qBittorrent endpoint can refuse a matching grab immediately so Sonarr or Radarr can try another release. A burst of adds on the account can produce the same response for a clean name. In that case zurg waits before trying again. [Real-Debrid limits](providers/realdebrid.md#limits-worth-knowing)

| Server | Where it fits |
|---|---|
| zurg nightly | Mount files from debrid accounts and Usenet together. Use the qBittorrent-compatible endpoint for torrent grabs and the SABnzbd-compatible endpoint for NZBs. [Provider guides](index.md#providers) |
| Decypharr | Manage debrid and Usenet in one gateway with qBittorrent and SABnzbd APIs for the arrs. Its mount has separate directories for torrent and NZB jobs. [Decypharr](https://github.com/sirrobot01/decypharr) · [Mount layout](migrate/decypharr.md) |
| NzbDav | Browse NZBs over WebDAV and submit them through a SABnzbd-compatible API. Its health checks can trigger replacement of content removed from a news provider. [NzbDav](https://github.com/nzbdav-dev/nzbdav) · [Mount layout](migrate/nzbdav.md) |
| AltMount | Mount a Usenet library as a virtual filesystem. If you already use it for season packs or stored RARs, compare its performance on those archive types in the table below. [AltMount](https://github.com/kipsilabs/altmount) · [Mount layout](migrate/altmount.md) |
| Warpbox | Expose a TorBox library over WebDAV. It caches download links and queues API requests when a scan opens many files. [Warpbox](https://github.com/mainlink0435/warpbox) |

For a TorBox account, zurg also budgets API requests and queues excess connections to each CDN host. Those limits cover different operations. A `429` on link resolution can require waiting for the account’s cooldown. [TorBox limits](providers/torbox.md#limits-worth-knowing)

## Usenet read performance

DMM's round 11 measured builds from September 7–8, 2026 on four dedicated cores with ten NNTP connections per target. Cold open measured time to read the first megabyte. These are the published medians for the five entries served by most targets. Decypharr served four. The table shows the four servers from this comparison that ran in the round. The report also includes InfiniDysk and a direct NNTP reader. Warpbox was outside this test. [Round 11 methods, builds and results](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md)

| September build | Sequential read (MB/s) | Cold open (s) | Stored RAR read (MB/s) |
|---|---:|---:|---:|
| zurg `c88ae981` | 99.18 | 0.125 | 15.09 |
| NzbDav (tested as NZBDav-og) `0c7d8e21` | 74.00 | 0.352 | 9.87 |
| AltMount `b9213522` | 51.41 | 0.296 | 51.41 |
| Decypharr `0dd1cbbd` | 3.49 | 2.127 | 4.12 |

zurg recorded the highest median sequential rate and the shortest median cold open. AltMount was fastest on the stored RAR. For the damaged-file entry, the harness reread a healthy file already in the cache on every mount. That warm read contributes to the published medians. Use the individual release rows to compare workloads similar to your library. [Corrections and raw results](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md#corrections-after-the-fact)

## Public zurg or sponsor nightly?

The public v1.0.1 release maintains zurg's Real-Debrid mount and repair support. Choose the sponsor nightly if you need other debrid providers, direct Usenet, or the qBittorrent and SABnzbd interfaces described above. For password-protected NZBs, the nightly can stream uncompressed files in encrypted RAR5 archives, including ones with encrypted headers, when the NZB includes the password. It also supports uncompressed 7z sets with encrypted headers. It refuses RAR4 encryption and 7z sets with only their contents encrypted. [Public v1.0.1 release notes](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.1) · [Usenet guide](guides/usenet.md)
