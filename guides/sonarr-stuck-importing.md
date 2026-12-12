---
label: Sonarr waiting to import
icon: alert
order: 44
description: "Sonarr says Downloaded - Waiting to Import even though the download finished. Check Docker paths and remote path mappings, then see why a file can still be marked Sample."
---

# Sonarr says Downloaded - Waiting to Import

Open **Activity** → **Queue** and hover over the yellow download icon. Read the message under the title. In our test the progress bar was full, but Sonarr couldn't open the directory the download client reported. Changing the indexer wouldn't have changed that path.

![Sonarr queue with a full progress bar and a warning that no files were eligible in the reported directory](../assets/prowlarr/warning.webp)

## 1. Find the path that Sonarr sees

We saw `No files found are eligible for import in /client/complete/…`. There are several possible causes. Check the directory from inside Sonarr before changing anything.

| Location in our test | Path |
|---|---|
| Directory reported by the download client | `/client/complete/` |
| The same files inside the Sonarr container | `/downloads/` |
| Final library inside Sonarr | `/tv/` |

For Docker, use the container name and service user for your installation. Our LinuxServer image runs Sonarr as `abc`. These commands only read the mounted directories.

```bash
docker exec --user abc sonarr ls -l /client/complete/
docker exec --user abc sonarr ls -l /downloads/
```

Look inside the release directory too. Can that user open the video and write to the destination library? If neither input path contains the file, check the volume mount and the download client first. A path mapping only translates a name. It can't make missing files appear.

## 2. Fix one mismatch

When both containers run on the same host, prefer mounting the same directory at the same path in each. If the two applications must use different paths, open **Settings** → **Download Clients** → **Remote Path Mappings** and press **+**.

| Field | Our example | Your value |
|---|---|---|
| Host | `192.168.0.1` | Select the host used by the download client in Sonarr. |
| Remote Path | `/client/complete/` | The prefix the client reports for completed files. |
| Local Path | `/downloads/` | The prefix where Sonarr sees those same files. |

![A path mapping in Sonarr translating the download client's prefix to the container's downloads directory](../assets/prowlarr/mapped.webp)

Save the mapping. Leave the download in the queue while Sonarr checks the client again. The local path is the input directory. Pointing it at the final `/tv/` library would send Sonarr looking in the wrong place.

## 3. Check what changed

- **The warning still names the old path.** Compare the host and remote prefix with the client configuration. Check for a second download client reporting another path.
- **The warning now says Sample.** Sonarr found a file and rejected it. Check its runtime and that you have the full episode. Our 65-second test clip caused this warning for a 50-minute episode.
- **The queue clears.** Check the episode in the series library and confirm the file plays. An empty queue alone doesn't prove an import succeeded.

If you use zurg, [check the torrent setup](../zurg/guides/sonarr-radarr-torrents.md) before copying any example path. Keep the download path separate from your library root.

## What we verified

On December 12, 2026, we ran Sonarr 4.0.20.3014 in Docker with a simulated qBittorrent client and generated video. We reproduced the missing directory, captured the warning and applied the mapping. After Sonarr identified the short clip as a sample, a 50-minute test video imported into Season 1. We checked the library entry and compared every byte with the input. For a second full-length episode we reproduced the missing directory again. Changing just the mapping cleared the queue and imported a byte-identical file. No provider download was involved.
