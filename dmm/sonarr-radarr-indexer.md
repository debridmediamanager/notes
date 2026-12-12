---
label: Indexer for Sonarr and Radarr
icon: search
order: 60
description: "Which indexer to use in Sonarr, Radarr and Prowlarr with a debrid service: DMM's Torznab feeds list only what Real-Debrid, AllDebrid, TorBox and the others already have cached, and zurg is the download client. DMM's Newznab does the same for Usenet. For DMM sponsors."
---

# What indexer should I use in Sonarr and Radarr for debrid?

Use **DMM as the indexer** and **zurg as the download client**. DMM searches for releases. zurg receives a grab, adds it to your provider and makes the files available for import. Both features need a [sponsorship](../guides/sponsorship.md).

For example, a Radarr search with `/rd/cached` returns releases DMM has recorded as cached on Real-Debrid. With `/rd` you also see uncached releases. A cache hit describes what DMM knows at search time. The provider still has to accept the grab.

## Which feed

Each feed is a URL. Put the one for your service in Sonarr, Radarr or Prowlarr:

| Your service | URL |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| AllDebrid | `https://debridmediamanager.com/api/torznab/ad/cached` |
| Debrid-Link | `https://debridmediamanager.com/api/torznab/dl/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |
| Premiumize | `https://debridmediamanager.com/api/torznab/pm/cached` |
| Offcloud | `https://debridmediamanager.com/api/torznab/oc/cached` |
| Usenet | `https://debridmediamanager.com/api/newznab` |

The Real-Debrid, AllDebrid and Debrid-Link feeds come from DMM's own records. TorBox, Premiumize and Offcloud need your key for that service linked first: on DMM's [Torznab page](https://debridmediamanager.com/torznab) use **Link a provider key**.

Every cached release shows **100 seeders**. Leave `/cached` off the URL to get every release DMM knows, cached ones first. A release that isn't cached then has to download on your debrid service before it plays. DMM's [Torznab page](https://debridmediamanager.com/torznab) lists more combinations.

## What you need

- **A sponsorship.** Sponsor on [gatekeeper](https://gatekeeper.debridmediamanager.com/). It gives you your DMM API key. The same 64-character key works for Torznab and Newznab.
- **zurg as the download client.** zurg answers Sonarr and Radarr as a qBittorrent for torrents and as a SABnzbd for Usenet. Both are in zurg's nightly builds, which come with the same sponsorship.

## Add the feed to Sonarr or Radarr

1. In Sonarr or Radarr open **Settings**, then **Indexers**, and press **+**.
2. Pick **Torznab**.
3. Fill in:
   - **Name**: `DMM`
   - **URL**: the feed for your service from the table above
   - **API Path**: `/api`
   - **API Key**: your DMM API key
4. Press **Test**. A green check means DMM answered. Press **Save**.

For Usenet pick **Newznab** in step 2 and use `https://debridmediamanager.com/api/newznab` as the URL. The rest is the same.

**Using Prowlarr?** [Add the feed and connect each app](prowlarr.md). Once it syncs, test the entry in Sonarr and Radarr. [Compare the full and cached feeds](torznab-comparison.md) if some results look missing.

## Add zurg as the download client

The indexer finds releases. zurg is what puts them in your debrid account and lets Sonarr and Radarr import them without copying anything.

- Torrents: [Sonarr and Radarr with torrents](../zurg/guides/sonarr-radarr-torrents.md). zurg answers as a qBittorrent.
- Usenet: [Sonarr and Radarr for Usenet](../zurg/guides/sonarr-radarr.md). zurg answers as a SABnzbd.

With both set up, a grab from the Real-Debrid feed was in Radarr's library 10 seconds after it was sent.

## Where did the request stop?

1. **Search.** Check the indexer history in the app that sent the request. A DMM Torznab `429` means a request limit was reached. The [Torznab limits](https://debridmediamanager.com/torznab) normally allow 20 searches per minute per sponsorship. A key shared by Sonarr and Radarr has one budget. Pause repeated searches and let the window clear before retrying one title.
2. **Cache.** If the search succeeded but came back empty, compare the same title with and without `/cached`. A result only on the broader feed means the cached filter excluded it. Check the title, provider and other filters if both are empty.
3. **Grab.** If the release appeared but the client refused it, compare the download client history and zurg log at the time of the request. Check which service reported the error before changing indexer settings.
4. **Import.** If the client finished, look at the path reported in the Sonarr or Radarr queue. The importing process needs to see and read that path. In Docker, check the path inside the importing container. If Sonarr says [Downloaded - Waiting to Import](../guides/sonarr-stuck-importing.md), compare both paths. See [the torrent import walkthrough](../zurg/guides/sonarr-radarr-torrents.md).

## When something is wrong

| What you see | What to do |
|---|---|
| **Test** says `Invalid API Key` | The DMM API key is wrong or cut short. Copy it again from DMM's [Torznab page](https://debridmediamanager.com/torznab) or [gatekeeper](https://gatekeeper.debridmediamanager.com/). DMM also refuses a key whose sponsorship has lapsed. Renew it on gatekeeper. |
| `Invalid API Key` on the TorBox, Premiumize or Offcloud feed, though the key works on the others | Your key for that service isn't linked. DMM answers `No TorBox key linked. Link one on DMM's Torznab page (debridmediamanager.com/torznab) to use this feed.` Link it under **Link a provider key** on the [Torznab page](https://debridmediamanager.com/torznab). |
| `Unable to connect to indexer: Torznab error detected: No such function.` | The URL ends in `/api`. Sonarr and Radarr add the **API Path** themselves. Remove `/api` from the URL. |

Still stuck? Ask in the **dmm-support** forum on [Discord](https://discord.com/invite/7u4YjMThXP). [Getting help](../guides/remote-help.md) says what to include.

## Questions

### Do I need Prowlarr?

No. Add the feed straight to Sonarr and Radarr. Prowlarr only saves typing it twice.

### Do I need other indexers?

Not to start. You can add your own torrent indexers beside DMM later. A release from them goes through zurg the same way.

### Does Seerr work with this?

Yes. Seerr, Overseerr and Jellyseerr can also use DMM in place of Sonarr and Radarr. See [Seerr through DMM](seerr.md).

### Is there a free indexer from DMM?

The feeds are a sponsor perk. Without one, search on [DMM](https://debridmediamanager.com) itself and add releases to your debrid account from there. With Real-Debrid, zurg's free public build then [mounts them as a drive](../zurg/guides/mount-real-debrid.md) for Plex.
