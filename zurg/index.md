---
label: zurg
title: "zurg docs: debrid and Usenet in one folder"
icon: file-directory
order: 80
---

# zurg

zurg puts your debrid accounts and Usenet library in one virtual folder. Your player reads the video as it plays, so a 60 GB movie doesn’t need 60 GB of local disk space.

## Setup

[Choose your setup](../guides/choose-your-setup.md) if you’re deciding where to run zurg. The [installation guide](setup/index.md) covers the installers and what you need for each platform.

- **On a computer** — [Linux](setup/linux.md), [macOS](setup/macos.md) or [Windows](setup/windows.md)
- **In a container** — [Docker on Linux](setup/docker.md) or [Unraid](setup/unraid.md)
- **On a phone or TV** — [zurg+rex for Android and Google TV](guides/android.md)

## Providers

[Add an account](providers/index.md) during setup, in the dashboard or in `config.yml`. Pick your service for the credentials and settings.

- **Debrid** — [Real-Debrid](providers/realdebrid.md), [TorBox](providers/torbox.md), [AllDebrid](providers/alldebrid.md), [Premiumize](providers/premiumize.md), [Debrid-Link](providers/debridlink.md) or [Offcloud](providers/offcloud.md)
- **Usenet** — [Your own news server](providers/usenet.md) or [TorBox hosted Usenet](providers/torbox-nzb.md)

For account limits and bundled news servers, see [TorBox limits](providers/torbox-limits.md), [TorBox news server](providers/torbox-news-server.md) and [ElfHosted news server](providers/elfhosted-news-server.md).

## Guides

[Browse all zurg guides](guides/index.md) or pick a task.

- **Watch** with [Plex Media Server](guides/plex.md), [rex and Plex apps](../rex/with-zurg.md), [Jellyfin](guides/jellyfin.md) or [Stremio](guides/stremio.md).
- **Automate requests** with [Sonarr and Radarr](guides/index.md#automation), [the DMM wanted list](guides/dmm-wanted.md) or [Seerr](guides/acquisition.md).
- **Organize files** in [`__magic__`](guides/magic.md) or [rename a release](guides/renaming.md).

## Migrating

[Compare media servers](compare.md) or [plan a migration to zurg](migrate/index.md). Check what happens to file paths, watch history and custom posters before switching.

## Reference

The [zurg reference](reference/index.md) covers [configuration](reference/config.md), [commands](reference/cli.md), [tags](reference/tags.md), the [MCP server](reference/mcp.md), [outbound identity](reference/outbound-identity.md) and the [changelog](reference/changelog.md).

| Library address | What to use it for |
|---|---|
| `/dav/` | WebDAV clients and rclone mounts |
| `/http/` | Browsing the library in a web browser |
| `/infuse/` | WebDAV for Infuse |
| `/strm/` | Signed URLs inside `.strm` files |

## Internals

[Explore zurg internals](internals/index.md) for architecture, performance measurements, client protocols and tests.

[Download zurg](https://zurg.debridmediamanager.com/download.html) · [Sponsor](https://gatekeeper.debridmediamanager.com/) · [Get help](../guides/remote-help.md)
