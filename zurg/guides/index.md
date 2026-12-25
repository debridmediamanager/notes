---
label: zurg guides
title: "zurg guides: Plex, Jellyfin, Sonarr, Radarr and Usenet"
icon: book
order: 80
description: "Step by step guides for zurg: mount Real-Debrid, stream Usenet, connect Plex, Jellyfin and Stremio, and use Sonarr and Radarr."
---

# zurg guides {#guides}

New to zurg? [Install it on your host](../setup/index.md) and [add a provider](../providers/index.md) first.

## Set up the library

- [Mount Real-Debrid as a drive](mount-real-debrid.md)
- [Connect your Usenet account and add NZBs](usenet.md)
- [Run zurg, Plex and rex with Docker Compose](docker-compose.md)
- [Run zurg+rex on Android and Google TV](android.md)

## Connect a player

- **Plex** — [Real-Debrid in Plex](../../guides/real-debrid-plex.md), [Usenet in Plex](usenet-plex.md), [Plex settings and scans](plex.md) or [rex with zurg](../../rex/with-zurg.md)
- **Jellyfin and Emby** — [TorBox in Jellyfin](torbox-jellyfin.md), [Usenet in Jellyfin](usenet-jellyfin.md), [Jellyfin settings](jellyfin.md) or [Jellyfin and Emby scan reports](library-scan-report.md)
- **Stremio** — [Search Usenet with the zurg addon](stremio.md)

## Automate searches and imports {#automation}

- **Sonarr and Radarr search.** Set up zurg as the download client for [torrents](sonarr-radarr-torrents.md) or [Usenet](sonarr-radarr.md). [Add DMM as an indexer](../../dmm/sonarr-radarr-indexer.md) or [follow a list](import-lists.md).
- **zurg searches.** [Let zurg find releases](sonarr-radarr-fetch.md) for the titles you track in Sonarr and Radarr.
- [Set up Whisparr](whisparr.md)
- [Troubleshoot a stalled Sonarr import](../../guides/sonarr-stuck-importing.md)

## Follow watchlists and requests

- [Fetch your DMM wanted list](dmm-wanted.md)
- [Connect your Plex watchlist](plex-watchlist.md)
- [Use your own indexers for watchlists and Seerr](acquisition.md) or [send Seerr requests to DMM](../../dmm/seerr.md)

## Organize files and subtitles

- [Arrange files in `__magic__`](magic.md)
- [Rename a release or file](renaming.md)
- [Export and import local libraries](local-libraries.md)
- [Add subtitles with Bazarr](subtitles.md)
