---
label: Cached results in Prowlarr
icon: search
order: 59
description: "Add DMM as a Generic Torznab indexer in Prowlarr and sync cached Real-Debrid or TorBox results to Sonarr and Radarr. Check the URL, API key and app connections."
---

# How do I get cached debrid results in Prowlarr?

Add **Generic Torznab** in Prowlarr. For Real-Debrid, paste `https://debridmediamanager.com/api/torznab/rd/cached` into **Url** and your DMM API key into **API Key**. The `/cached` ending limits this feed to releases DMM has recorded as cached.

Prowlarr manages the indexer in Sonarr and Radarr. If you only run one app, you can [add DMM directly](sonarr-radarr-indexer.md). Either way, use a separate download client such as [zurg](../zurg/guides/sonarr-radarr-torrents.md) for grabs.

## Watch the setup

<iframe src="https://www.youtube-nocookie.com/embed/Kol1vlQkDk4" title="DMM · Prowlarr · Sonarr + Radarr" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Watch on YouTube in [English](https://youtu.be/Kol1vlQkDk4) or [Brazilian Portuguese](https://youtu.be/chyWrwBz2yg).

## 1. Add the feed

1. Get your DMM API key from the [Torznab page](https://debridmediamanager.com/torznab). You need an active [sponsorship](../guides/sponsorship.md).
2. In Prowlarr open **Indexers**, press **Add Indexer** and search for **Generic Torznab**. Select the torrent result.

![Prowlarr's Add Indexer window filtered to one Generic Torznab row](../assets/prowlarr/pick.webp)

3. Give the feed a recognizable name like `DMM RD cached`. Leave **Enable** on. Use the **Standard** sync profile and leave **Tags** blank for the first test.
4. Choose one URL. If **API Path** is visible, leave it at `/api`. Prowlarr appends that path to the URL.

| Provider | Url |
|---|---|
| Real-Debrid | `https://debridmediamanager.com/api/torznab/rd/cached` |
| TorBox | `https://debridmediamanager.com/api/torznab/tb/cached` |

For TorBox, first use **Link a provider key** on DMM's Torznab page. The field in Prowlarr still takes your DMM key. [Other providers and feed options](sonarr-radarr-indexer.md#which-feed)

![Generic Torznab settings with a sample name, Real-Debrid feed and placeholder key](../assets/prowlarr/feed.webp)

5. Enter the key, press **Test** and save once the test succeeds. The screenshot uses a placeholder. Keep your real key out of screenshots.
6. In **Search**, search for one title and check which indexer supplied each result. Other enabled indexers can still return uncached releases. [Compare the two DMM feeds](torznab-comparison.md) if you expected a different count.

## 2. Connect Sonarr and Radarr

Open **Settings** → **Apps**. If an app is already connected, check its settings instead of adding it twice. Otherwise press **+** under **Applications** and select the app.

| Field | What goes there |
|---|---|
| Prowlarr Server | The address the other app uses to reach Prowlarr |
| Sonarr Server or Radarr Server | The address Prowlarr uses to reach that app |
| API Key | The receiving app's own key from **Settings** → **General** |

On a shared Docker network with services named `prowlarr`, `sonarr` and `radarr`, we used `http://prowlarr:9696`, `http://sonarr:8989` and `http://radarr:7878`. Use the names and internal ports on your network. In separate containers, `localhost` points back to the calling container.

We used **Full Sync** in fresh apps. It lets Prowlarr overwrite changes you make to its indexers inside Sonarr or Radarr. Review [Prowlarr's sync options](https://wiki.servarr.com/prowlarr/quick-start-guide) before changing an existing installation. Test and save each app.

![Prowlarr showing Sonarr and Radarr under Applications, each using Full Sync](../assets/prowlarr/apps.webp)

## 3. Check both ends

Press **Sync App Indexers** in Prowlarr. Open **Settings** → **Indexers** in Sonarr and Radarr. Look for `DMM RD cached (Prowlarr)` and test that indexer. A successful Prowlarr test alone only checks the first connection.

If the entry is missing, check the app connection and any tags on the app and indexer. If the entry passes its test but a finished download stays in the queue, [check the import path](../guides/sonarr-stuck-importing.md).

**Tested December 12, 2026.** Prowlarr 2.5.2.5491 returned five results for *Sintel*, each marked with 100 seeders. Radarr found the same five through Prowlarr. The synced feed passed tests in Sonarr 4.0.20.3014 and Radarr 6.3.0.10514. The test used the live Real-Debrid feed through a local relay that supplied the test key. Both URLs returned their Torznab capabilities. We didn't run a TorBox search or submit a download.
