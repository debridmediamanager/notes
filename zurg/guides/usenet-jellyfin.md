---
label: Usenet in Jellyfin
icon: broadcast
order: 84
description: "Stream Usenet in Jellyfin without downloading a whole release. Choose the NZB zurg plugin for Jellyfin 12 or mount a folder for several apps."
---

# How do I stream Usenet in Jellyfin without downloading the whole release?

If you watch only in Jellyfin, the **NZB zurg** plugin reads a folder of NZB files and adds films and episodes to Jellyfin. When someone presses play, the server fetches the parts of the video the player needs. The plugin caches decoded articles in memory. You can skip the mounted drive and the separate downloader.

If you also want Plex, Infuse or the arr apps to use that library, [run zurg alongside Jellyfin](#share-the-library-with-other-apps). Both setups need [sponsor access](../../guides/sponsorship.md), a news provider and NZB files. An NZB tells the server where to find the articles. It contains no video.

## Try one NZB with the Jellyfin plugin

Start with a video you have permission to stream. Pick a plain video or an uncompressed, unencrypted archive. This plugin skips compressed or encrypted archive members and cannot repair missing articles with PAR2.

1. Put the NZB in a folder Jellyfin can read. With Docker, use the path **inside the Jellyfin container**. For example, if you map the host folder to `/nzbs`, enter `/nzbs` in the plugin.
2. On [DMM’s Jellyfin page](https://debridmediamanager.com/jellyfin), copy the **Repository URL**. It contains your DMM API key. Keep it out of screenshots and support posts.
3. In Jellyfin 12 open **Dashboard → Plugins → Manage Repositories → New Repository**. Name it `zurg for Jellyfin`, paste the URL and save. Under **Available**, install **NZB zurg** and restart Jellyfin.
4. Open **Dashboard → Plugins → NZB zurg**. Enter the news host, port, TLS setting, username and password from your provider. Leave enough connections for any other clients using the account.
5. Set **NZB directory** to the folder from step 1. Set **Server URL** to the address your player uses to reach Jellyfin. On a TV, `localhost` points back to the TV. Save the settings.
6. In **Dashboard → Scheduled Tasks**, run **Sync Usenet library**. Look for your title under **Usenet Movies** or **Usenet Shows**, the default library names. Open it, press play and seek forward.

Keep the NZB in the folder. By default the plugin removes an item from the library when its NZB disappears. To pick up another NZB immediately, run the task again. The automatic sync runs every six hours.

## Share the library with other apps

Use [zurg’s Usenet setup](usenet.md) if several apps need the same files or if you need archive repair. Give zurg your news server settings and put the NZB directly in its `nzbs` folder. Once the release appears in the mounted `movies` or `shows` folder, add that folder to the matching Jellyfin library. In Docker, make sure Jellyfin can see the mount. Check [Jellyfin’s scan settings](jellyfin.md) before adding a large collection.

Choose one route for each collection so two libraries do not show the same film. With either route, Jellyfin and the service supplying the video must be available during playback. Jellyfin can still use disk space for artwork or transcoding.

## When should I send an NZB to Real-Debrid?

If you already watch from a Real-Debrid library and want the release there, use [DMM’s Transfers page](https://debridmediamanager.com/transfers) to upload your NZB. Wait for the transfer to finish before looking for the result in that library. If you need a complete copy that plays offline, use a conventional downloader and point Jellyfin at the completed files.

[Usenet for beginners](../../guides/usenet-for-beginners.md) explains the difference between a news provider and an indexer.
