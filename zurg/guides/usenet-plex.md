---
label: Usenet in Plex
icon: broadcast
order: 87
description: "How to stream Usenet in Plex without downloading: zurg reads each release straight from your Usenet provider while Plex plays it. Drop NZBs into zurg's nzbs folder, or get them from DMM's Usenet tab and Newznab feed. For DMM sponsors."
---

# How can I stream Usenet in Plex without downloading?

Use **zurg**. Put an NZB file in zurg's `nzbs` folder. Within a second or two the release shows up in zurg's `movies` or `shows` folder. Plex reads it from there like a file on disk. When you press play zurg fetches only the pieces for that part of the film from your Usenet provider. Nothing waits for a download. You need no downloader like SABnzbd or NZBGet and a 60 GB release needs no 60 GB of disk. Usenet is in zurg's nightly builds for [DMM sponsors](../../guides/sponsorship.md).

You need two things besides zurg. A **Usenet provider** account, which holds the files. And **NZBs**, which say where each release is. DMM's **Usenet** tab finds NZBs for any movie or show, so an indexer is optional. New to all of this? [Usenet for beginners](../../guides/usenet-for-beginners.md) explains the pieces.

No Usenet account? DMM's **Usenet** tab can also **Send** a release to your Real-Debrid account. It then plays like the rest of your Real-Debrid library, with [zurg's free build](mount-real-debrid.md) or [in Plex](../../guides/real-debrid-plex.md).

[Compare NZBDav and other Usenet readers](../../guides/nzbdav-alternatives.md) for first reads, seeks and sustained speeds.

## Watch the setup

<iframe src="https://www.youtube-nocookie.com/embed/VMk6CyNWWF0" title="Usenet · zurg + Plex" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Watch on YouTube in [English](https://youtu.be/VMk6CyNWWF0) or [Brazilian Portuguese](https://youtu.be/Xk5gSjRNwxk).

## What you need

- **A sponsorship.** Sponsor on [gatekeeper](https://gatekeeper.debridmediamanager.com/). It gives your GitHub account access to zurg's nightly.
- **A Usenet provider account**: its server address, username, password and how many connections your plan allows.
- **Plex Media Server on the same machine as zurg**, since Plex reads the files from zurg's folders.

## 1. Install zurg with your Usenet account

Each setup page starts with a one-line installer: [Linux](../setup/linux.md), [Windows](../setup/windows.md), [macOS](../setup/macos.md) or [Docker](../setup/docker.md). When it asks `Choose one or more providers in priority order:`, type `4` for **Usenet (NZB)**. It then asks for:

| It asks | You type |
|---|---|
| `Usenet server host:` | Your provider's server, such as `news.example.com` |
| `Usenet username:` | Your Usenet username |
| `Usenet password` | Your password. It stays hidden as you type. |
| `Usenet port [563]:` | Press Enter. `563` is the encrypted port. |
| `Usenet connections [8]:` | The number of connections your plan allows. zurg reads at that number, so a low one makes playback slow. |

Already have a debrid account in zurg? Type both, such as `1,4` for Real-Debrid and Usenet. Both end up in the same `movies` and `shows` folders.

When zurg starts it checks your Usenet account. If it can't sign in, the log says `Cannot reach the news server for nzb:` and why.

## 2. Add an NZB

1. On [DMM](https://debridmediamanager.com) open a movie or show and press the **Usenet** tab.
2. Press the file icon at the end of a row. It saves the NZB named after the release.
3. Copy the file into the `nzbs` folder in zurg's folder. With Docker it is `nzbs` beside the compose file.

zurg's log says `Loaded NZB <name>: <n> files` and the release appears under `movies` or `shows`.

Keep NZBs directly in `nzbs`. zurg skips subfolders and `.nzb.gz` files. More on naming and odd releases: [Add NZB files](usenet.md#3-add-nzb-files).

## 3. Add the folders in Plex

Add zurg's `movies` folder to Plex as a **Movies** library and `shows` as a **TV Shows** library, and let zurg tell Plex about new releases. [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md#3-add-the-folders-in-plex) has both steps. They are the same for Usenet.

## 4. Let Sonarr and Radarr fetch it (optional)

- **zurg acts as SABnzbd.** Sonarr and Radarr send it the NZB and import the release with nothing downloaded. See [Sonarr & Radarr for Usenet](sonarr-radarr.md).
- **DMM is the indexer.** DMM's Newznab feed searches Usenet for Sonarr, Radarr and Prowlarr with your DMM API key. See [What indexer should I use in Sonarr and Radarr](../../dmm/sonarr-radarr-indexer.md).
- **Or zurg searches by itself.** With your DMM API key in zurg's config, zurg fetches what you press **Want** on in DMM. See [DMM wanted list](dmm-wanted.md).

## When something is wrong

| What you see | What to do |
|---|---|
| zurg log: `Cannot reach the news server for nzb: ...` | zurg can't sign in to your provider. Check the server address, username and password. Port `563` goes with TLS, port `119` without. |
| zurg log: `Holding nzb releases back: the news server cannot be reached, so nothing can be read through them yet` | The NZB was read, but zurg can't reach your provider to play it. Fix the account as in the row above. |
| Your provider refuses connections, for example `502 Too many connections` | zurg's connections are set higher than your plan allows, or another app uses the same login. Lower `connections` in `config.yml` to your plan's number. |
| No `Loaded NZB` line after you copy a file | The file is in a subfolder, ends in `.nzb.gz`, or isn't in zurg's `nzbs` folder. Move it straight into `nzbs`. |
| A release shows up with a random name, like a string of letters and digits | zurg names a release after its NZB file. Rename the `.nzb` to the release name. DMM's Usenet tab saves it under the right name. |
| Playback stutters or a gap plays silent | Pieces of the release are gone from your provider. zurg rebuilds them when the post has repair files. A second provider fixes most of these: see [a second news server](../providers/usenet.md#a-second-news-server-is-worth-more-than-it-looks). |
| Plex finds nothing | Check that the release is in zurg's `movies` or `shows` folder, then press **Scan Library Files** in Plex. |

The full table is in [Usenet with zurg](usenet.md#troubleshooting). Still stuck? Ask in the **zurg-support** forum on [Discord](https://discord.com/invite/7u4YjMThXP). [Getting help](../../guides/remote-help.md) says what to include.

## Questions

### Do I need SABnzbd or NZBGet?

No. zurg plays the release straight from your provider. For Sonarr and Radarr, zurg answers as a SABnzbd itself.

### How much disk does it need?

Very little. zurg keeps a small cache of recently read pieces, 512 MB by default. It never stores whole releases.

### Do I need an indexer?

Not to start. DMM's **Usenet** tab finds NZBs for any movie or show. Any Newznab indexer of your own works too.

### Does it work in Jellyfin, Emby or Infuse?

Yes. They read the same `movies` and `shows` folders. For Jellyfin alone, [set up the NZB zurg plugin](usenet-jellyfin.md) without a mount.

### Can I watch it without a Plex server?

Yes, with rex. Every Plex app sees it as a Plex server, and zurg sends it your Usenet library. See [Watch your debrid library in Plex on your TV](../../rex/debrid-plex-tv.md).
