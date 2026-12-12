---
label: TorBox with Jellyfin
icon: device-camera-video
order: 85
description: "Connect TorBox to Jellyfin 12 without a mount, or share zurg’s folder through Docker. Check Fire TV playback, local disk use and 429 errors during scans."
---

# What's the best way to use TorBox with Jellyfin?

If you only watch in Jellyfin 12, use the [TB zurg plugin](#way-2-the-tb-zurg-plugin). It runs inside Jellyfin and needs no rclone, mounted folder or separate zurg service. If Plex, Infuse or the arr apps need the same files, choose [zurg’s mounted folder](#way-1-zurgs-folder).

Both routes need a [DMM sponsorship](../../guides/sponsorship.md) and a paid TorBox plan. **TorBox Essential is enough.** For the mounted route use zurg’s sponsor nightly. The free public build supports Real-Debrid only.

| | zurg's folder | TB zurg plugin |
|---|---|---|
| What runs | zurg beside Jellyfin | Only Jellyfin |
| Other apps can read the library (Plex, Infuse, Sonarr and Radarr) | Yes | No |
| New TorBox downloads reach Jellyfin | After zurg detects a change and notifies Jellyfin | At the next sync, every six hours |
| Needs | Jellyfin on the same machine as zurg | Jellyfin 12 |

## Can the plugin find a movie outside my TorBox library?

The plugin syncs your library. To add a film, search in [DMM](../../dmm/torbox.md), choose **Instant TB** on a cached release and check that it appears in TorBox. Then run **Sync TorBox library** in Jellyfin or wait for the next sync. With a mounted folder, zurg can tell Jellyfin when the folder changes.

## Can I use TorBox on a Fire TV Stick with no local downloads?

For a family using the Jellyfin app on a Fire TV Stick, keep the server on your computer or NAS. For example, if you run Jellyfin 12 in Docker on ZimaOS, install TB zurg inside Jellyfin. Set **Server URL** to the address the TV uses for Jellyfin. The TV needs only the Jellyfin app.

The full film stays in TorBox. The plugin sends the video through your server to the TV, so the server must stay on. Leave disk space for Jellyfin’s database, artwork, cache and any temporary transcoding files.

Try one film with your usual audio and subtitles. While it plays, look at [the playback mode in Jellyfin’s dashboard](https://jellyfin.org/docs/general/post-install/transcoding/). **Direct Play** means Jellyfin can send that file unchanged. If it transcodes, try the same scene without subtitles. An older stick may need different [video, audio or subtitle formats](https://jellyfin.org/docs/general/clients/codec-support/). A cached release alone cannot guarantee 4K HDR playback.

## Way 1: zurg's folder

### What you need

- **A sponsorship.** Sponsor on [gatekeeper](https://gatekeeper.debridmediamanager.com/). It gives your GitHub account access to zurg's nightly.
- **A paid TorBox plan** and its API key from [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin on the same machine as zurg**, since Jellyfin reads the files from zurg's folder.

### 1. Install zurg

Each setup page starts with a one-line installer. When it asks `Choose one or more providers in priority order:`, type `2` for TorBox and paste your API key.

| Your computer | Install with | Your library shows up at |
|---|---|---|
| Linux | [zurg on Linux](../setup/linux.md) | `/mnt/zurg/movies` and `/mnt/zurg/shows` |
| Windows | [zurg on Windows](../setup/windows.md) | `Z:\movies` and `Z:\shows` |
| Mac | [zurg on macOS](../setup/macos.md) | `/Volumes/Zurg/movies` and `/Volumes/Zurg/shows` |
| Linux with Docker | [zurg in Docker](../setup/docker.md) | `/zurg_mnt/zurg/movies` and `/zurg_mnt/zurg/shows` |

Open `http://localhost:9999/ready` in a browser. It says `ready` once zurg has read your TorBox library. Then the folders fill.

### 2. Add the folders in Jellyfin

In Jellyfin open **Dashboard**, then **Libraries**, and press **Add Media Library**:

1. Set **Content type** to **Movies**.
2. Next to **Folders** press **+** and pick zurg's `movies` folder from the table above.
3. Press **OK**.

Do the same with **Shows** and the `shows` folder. Jellyfin scans both and fills in posters and titles.

### Which path should Jellyfin use in Docker?

On Linux with both services in Docker, the [zurg Docker setup](../setup/docker.md) mounts at `/zurg_mnt/zurg`. Add the **parent** to Jellyfin’s existing Compose volumes so the mount appears inside the container.

```yaml
- /zurg_mnt:/zurg_mnt:ro,rslave
```

With a Compose service named `jellyfin`, check what Jellyfin sees after applying the change.

```bash
docker compose exec jellyfin ls /zurg_mnt/zurg/movies
docker compose exec jellyfin ls /zurg_mnt/zurg/shows
```

Use these same two paths for the libraries. If the host sees files and the container does not, check the parent’s [mount propagation](https://docs.docker.com/engine/storage/bind-mounts/#configure-bind-propagation) before rescanning. The zurg container shares the mount through `rshared` and Jellyfin receives it through `rslave`. If you installed zurg directly on the host, use the corresponding host paths from the table instead.

### 3. Let zurg tell Jellyfin about new things

1. Open zurg's dashboard at `http://localhost:9999/config/`. Next to **Jellyfin** press **Connect to Jellyfin**.
2. Type Jellyfin's address, such as `http://192.168.1.10:8096`, and press **Check Server**. zurg shows your server's name and `QuickConnect is enabled`.
3. Press **Start QuickConnect**. zurg shows a six-digit code.
4. In Jellyfin press your profile picture at the top right, then **Quick Connect**. Type the code and press **Authorize**. Jellyfin says `You have successfully authenticated your device!`
5. Back in zurg the **Jellyfin** row now says **Connected**.

From then on zurg asks Jellyfin to scan each folder that changes. A film you add to TorBox, from [DMM](../../dmm/torbox.md) or anywhere else, appears in Jellyfin a minute or two later.

## Way 2: the TB zurg plugin

<iframe src="https://www.youtube-nocookie.com/embed/TUP29DolBig" title="TorBox · TB zurg · Jellyfin 12" loading="lazy" style="display:block;width:100%;aspect-ratio:16/9;border:0" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>

Watch on YouTube in [English](https://youtu.be/TUP29DolBig) or [Brazilian Portuguese](https://youtu.be/Xzyi15sDje4).

### What you need

- **A sponsorship** and your DMM API key. Sponsor on [gatekeeper](https://gatekeeper.debridmediamanager.com/), then paste the key in DMM's **Settings**.
- **A paid TorBox plan** and its API key from [torbox.app/settings](https://torbox.app/settings).
- **Jellyfin 12.**

### 1. Add DMM's plugin repository

1. Open DMM's [Jellyfin page](https://debridmediamanager.com/jellyfin) and copy the **Repository URL**. It holds your DMM API key.
2. In Jellyfin open **Dashboard**, then **Plugins**, and press **Manage Repositories**.
3. Press **New Repository**. Name it `zurg for Jellyfin`, paste the URL and save.

### 2. Install TB zurg

On the **Plugins** page press **Available**, open **TB zurg** and install it. Restart Jellyfin.

### 3. Connect it to TorBox

1. On the **Plugins** page open **TB zurg**.
2. Paste your TorBox key into **API key**.
3. Set **Server URL** to the address your apps reach Jellyfin at, such as `http://192.168.1.10:8096`. Not `localhost`: every item points there, so your TV and phone must reach it too.
4. Press **Save**.

### 4. Run the first sync

Open **Dashboard**, then **Scheduled Tasks**, and run **Sync TorBox library**. It creates the **TorBox Movies** and **TorBox Shows** libraries and fills them. A library of about 550 torrents took under two minutes. After that the sync runs by itself every six hours.

The plugin streams every file through your Jellyfin server, because a TorBox download link carries your API key. Your key never reaches a player.

## When something is wrong

| What you see | What to do |
|---|---|
| zurg log: `YOUR torbox ACCOUNT IS NO LONGER PREMIUM. PLEASE RENEW YOUR SUBSCRIPTION.` and `Account torbox refused zurg (the account's plan does not include API access)` | That key is on TorBox's free plan, or your paid plan ran out. Renew it on TorBox. zurg asks again by itself. |
| Jellyfin's libraries are empty | zurg is still reading your TorBox library. Wait until `http://localhost:9999/ready` says `ready`, then press **Scan All Libraries** under **Dashboard**, **Libraries**. |
| zurg log: `No Jellyfin library section found for path(s): ... (check that mount_path matches your Jellyfin library location; ...)` | Jellyfin sees zurg's folder at another path than zurg does. That happens with Jellyfin in Docker. Give its container the folder at the same path, as in step 2. |
| zurg log: `Jellyfin server is busy` | Jellyfin is in the middle of a scan. Nothing to do. zurg tries again when it's done. |
| Jellyfin says `Unknown Quick Connect code` | The code was mistyped or has expired. Press **Start QuickConnect** in zurg again and use the new code. |
| A new TorBox download doesn't show up in **TorBox Movies** | The plugin syncs every six hours. Run **Sync TorBox library** under **Scheduled Tasks** to sync now. |

### Why do I see a 429 during a Jellyfin scan?

Check the host that returned the error. A TorBox API request, a file stream and a request to your own server can fail at different points. Keep API keys and full download links out of support posts.

For a TorBox rate limit, let the retry interval pass. Other clients using the same API key share the budget. Repeating a full scan while the limit is active adds requests. Check [TorBox limits](../providers/torbox-limits.md) and [Jellyfin’s scan settings](jellyfin.md). Chapter and trickplay image extraction can read video even when nobody is watching.

Is TorBox itself down? Check [Is TorBox Down Or Just Me?](https://debridmediamanager.com/is-torbox-down-or-just-me) Still stuck? Ask in the **zurg-support** forum on [Discord](https://discord.com/invite/7u4YjMThXP). [Getting help](../../guides/remote-help.md) says what to include.

## Questions

### Is TorBox in the free zurg?

No. The free public zurg is Real-Debrid only. TorBox is in the nightly builds for sponsors, and so is the TB zurg plugin. [What a sponsorship gives you](../../guides/sponsorship.md) lists the rest.

### Which TorBox plan do I need?

Any paid plan. zurg and the plugin only read your library, so the plan's number of downloads at once doesn't limit them. [TorBox with zurg](../providers/torbox.md) has the details.

### Does anything download to my disk?

Neither setup needs a complete local copy of each movie. Jellyfin still uses space for metadata and can write temporary files during playback.

### Can I use TorBox and Real-Debrid together?

Yes. zurg puts every account in the same `movies` and `shows` folders. With the plugins, install one per service. **RD zurg** is the Real-Debrid one.

### What about Plex?

The same zurg folders work in Plex Media Server: see [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md), and type `2` for TorBox in the installer. Without a Plex server, rex shows the library in every Plex app: see [Watch your debrid library in Plex on your TV](../../rex/debrid-plex-tv.md).
