---
label: Guides by task
description: "Choose a setup, connect a player, automate requests or troubleshoot your library."
icon: book
order: 95
---

# Guides by task {#guides}

[Players](#players) · [Automation](#automation) · [Migration](#migration) · [Help](#help)

## Start here {#general}

- [Choose your setup](choose-your-setup.md) based on your player and accounts
- [What each piece does](glossary.md) in plain language
- [Usenet for beginners](usenet-for-beginners.md) explains providers, indexers and NZBs
- [Find your Real-Debrid API token](real-debrid-api-token.md) and resolve sign-in errors
- [Check what sponsorship includes](sponsorship.md)

## Find and share releases with DMM {#dmm}

- [Sign in, search and add a release](../dmm/index.md)
- [Use TorBox in DMM](../dmm/torbox.md)
- [Share or import hash lists](../dmm/hashlists.md)
- [Use DMM Mobile on Android and Fire TV](../dmm/android.md)
- [Add DMM buttons to Safari](../dmm/safari.md)

## Set up a library with zurg {#zurg}

- [Install zurg](../zurg/setup/index.md) on [Linux](../zurg/setup/linux.md), [Docker](../zurg/setup/docker.md), [Unraid](../zurg/setup/unraid.md), [macOS](../zurg/setup/macos.md) or [Windows](../zurg/setup/windows.md)
- [Add a provider](../zurg/providers/index.md) or [set up Usenet](../zurg/guides/usenet.md)
- [Mount Real-Debrid as a drive](../zurg/guides/mount-real-debrid.md)
- [Run zurg, Plex Media Server and rex with Docker Compose](../zurg/guides/docker-compose.md)
- [Use a Raspberry Pi as the host and an NVIDIA Shield as the player](raspberry-pi-shield.md)

## Watch in your player {#players}

### Plex

- **With Plex Media Server** — [Real-Debrid](real-debrid-plex.md), [Usenet](../zurg/guides/usenet-plex.md) or [Plex settings and scans](../zurg/guides/plex.md)
- **With rex** — [Watch your debrid library in the Plex app on your TV](../rex/debrid-plex-tv.md)

### Jellyfin and Emby

- [TorBox in Jellyfin](../zurg/guides/torbox-jellyfin.md) or [Usenet in Jellyfin](../zurg/guides/usenet-jellyfin.md)
- [Jellyfin settings](../zurg/guides/jellyfin.md) and [Jellyfin and Emby scan reports](../zurg/guides/library-scan-report.md)

### Stremio

- [Cast a release from DMM](../dmm/stremio.md) or [use DMM Cast alongside Debridio](debridio-to-dmm-cast.md)
- [Search Usenet with zurg’s Stremio addon](../zurg/guides/stremio.md)

## Run rex for Plex apps {#rex}

- [Read the rex FAQ](../rex/faq.md) before installing
- [Explore community addons for IPTV, local media and web video](../rex/community-addons.md)
- Connect [your own app](../rex/any-source.md), [Stremio addons](../rex/stremio.md) or [zurg](../rex/with-zurg.md)
- Run [rex for Android](../rex/android.md) or [zurg+rex for Android and Google TV](../zurg/guides/android.md)
- Add [live TV](../rex/live-tv.md) or [music](../rex/music.md)
- [Share rex](../rex/sharing.md) or [let apps download directly from your provider](../rex/direct-download.md)

## Automate searches and requests {#automation}

### Indexers and download clients

- [Add DMM as an indexer](../dmm/sonarr-radarr-indexer.md), [filter cached results in Prowlarr](../dmm/prowlarr.md) or [compare Torznab feeds](../dmm/torznab-comparison.md)
- Use zurg as the download client for [torrents](../zurg/guides/sonarr-radarr-torrents.md) or [Usenet](../zurg/guides/sonarr-radarr.md)
- [Let zurg search for Sonarr and Radarr](../zurg/guides/sonarr-radarr-fetch.md)
- [Follow lists in Sonarr and Radarr](../zurg/guides/import-lists.md)
- [Set up Whisparr](../zurg/guides/whisparr.md)

### Watchlists and requests

- [Use the DMM wanted list](../zurg/guides/dmm-wanted.md) or [send Seerr requests to DMM](../dmm/seerr.md)
- [Connect your Plex watchlist](../zurg/guides/plex-watchlist.md) or [use your own indexers with Seerr and zurg](../zurg/guides/acquisition.md)

## Organize your library

- [Arrange files in `__magic__`](../zurg/guides/magic.md) or [rename files and releases](../zurg/guides/renaming.md)
- [Export and import local debrid libraries](../zurg/guides/local-libraries.md)
- [Add subtitles with Bazarr](../zurg/guides/subtitles.md) or [build collections with Kometa and rex](../rex/kometa.md)

## Compare tools and move a library {#migration}

- [Compare zurg with other servers](../zurg/compare.md) or [compare NZBDav alternatives for Plex](nzbdav-alternatives.md)
- [Move from plex_debrid](plex-debrid-migration.md)
- [Plan your migration to zurg](../zurg/migrate/index.md) before switching from [AltMount](../zurg/migrate/altmount.md), [decypharr](../zurg/migrate/decypharr.md), [InfiniDysk](../zurg/migrate/infinidysk.md), [nzbdav](../zurg/migrate/nzbdav.md) or [streamnzb](../zurg/migrate/streamnzb.md)
- [Move from Plex to rex](../rex/from-plex.md) and [bring your watch history](../rex/import-watched.md)

## Build a rex addon

- [Learn how addons work](../rex/addons.md)
- Follow a tutorial for [home videos](../rex/addon-home-videos.md), [music](../rex/addon-music.md) or [IPTV](../rex/addon-iptv.md)
- [Add subtitles, chapters and playlists](../rex/addon-more.md)

## Troubleshooting and help {#help}

- [Stremio says “Torrent is being downloaded to debrid”](torrent-being-downloaded-to-debrid.md)
- [Sonarr says “Downloaded - Waiting to Import”](sonarr-stuck-importing.md)
- [Get help with DMM, zurg or rex](remote-help.md)
