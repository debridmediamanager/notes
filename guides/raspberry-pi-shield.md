---
label: Raspberry Pi and NVIDIA Shield
icon: device-desktop
order: 70
description: "Check the ARM64 zurg download on a 64-bit Raspberry Pi and choose where Plex should run when you watch on an NVIDIA Shield."
---

# Real-Debrid with a Raspberry Pi and an NVIDIA Shield

If your **Pi already runs Plex Media Server**, run zurg on that Pi. Plex scans its mounted folder. The Shield runs the Plex player. Leave the Pi running while you watch.

If **the Shield runs Plex Media Server**, pause here. A path such as `/mnt/zurg/movies` on your Pi belongs to the Pi. It won't automatically appear in the Shield's folder picker. [Plex's Shield guide](https://support.plex.tv/articles/221099988-setting-up-and-managing-plex-media-server-on-nvidia-shield/) explains the server role. The steps below cover the Pi as the host and the Shield as a player.

## Check the Pi before entering a token

Use a fresh directory on a machine running [64-bit Raspberry Pi OS](https://www.raspberrypi.com/news/raspberry-pi-os-64-bit/). These commands assume you have `curl` and `unzip`. Check the system first.

```bash
uname -m
getconf LONG_BIT
```

Continue with this download if you see `aarch64` and `64`. A 32-bit system needs a different build. [All public builds](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.2)

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.2/zurg-v1.0.2-linux-arm64.zip
sha256sum zurg-v1.0.2-linux-arm64.zip
```

The SHA-256 for this exact archive is `7d812218e611c22943baa8e886cb2b2c25932951c520fcc6fc847a78604e973e`. Stop if it differs.

```bash
unzip zurg-v1.0.2-linux-arm64.zip
./zurg version
./zurg
```

The version should be `v1.0.2`. On first startup, zurg creates `config.yml`, downloads rclone and stops at `Update ./config.yml with your Real-Debrid token, then rerun zurg.` This is a setup prompt.

## Finish the server setup

1. Open [Mount Real-Debrid as a drive](../zurg/guides/mount-real-debrid.md) and choose Linux. Do step 1 for FUSE. You already have the ARM64 build, so skip the download in step 2 and continue at step 3. Keep your Real-Debrid token on the Pi.
2. Before adding a library, check that the user running Plex can open a movie under `/mnt/zurg/movies`. If the folder is empty, check the mount first.
3. [Add the movies and shows folders to Plex](real-debrid-plex.md#3-add-the-folders-in-plex). On the Shield, select that server in the Plex player. Try one movie with your usual audio and subtitle tracks.

**Test coverage, December 12, 2026.** We verified the release checksum and ran the ARM64 binary under Linux ARM emulation through first startup. It wrote the sample configuration and downloaded an ARM64 rclone binary. The Plex folder test used a separate Linux machine. We did not test a physical Pi, a Shield, or 4K playback. This check covers installation up to the token prompt.
