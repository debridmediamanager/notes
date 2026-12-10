---
label: Mount Real-Debrid as a drive
icon: database
order: 66
description: "How to mount Real-Debrid as a drive with zurg, free for Real-Debrid: your library as a folder on Linux, a Z: drive on Windows, or a Docker mount. Plex, Jellyfin and Infuse read it like any disk and nothing is downloaded first."
---

# How do I mount Real-Debrid as a drive?

Use **zurg**. It shows everything in your Real-Debrid account as a folder. On Windows it is the `Z:` drive. Inside are `movies` and `shows`, already sorted. Plex, Jellyfin, a file manager or any player opens the files like any other disk. Nothing is downloaded first. Each file streams from Real-Debrid while it is read. zurg's public build is **free for Real-Debrid**. It downloads rclone by itself so there is nothing else to set up.

Sponsors get zurg's nightly builds instead. They add TorBox, AllDebrid, Premiumize, Debrid-Link, Offcloud and Usenet to the same folder. They also come with an installer that does every step below. See [Setup](../setup/index.md) and [What a sponsorship gives you](../../guides/sponsorship.md).

## What you need

- A Real-Debrid premium account and its API token. [Your Real-Debrid API token](../../guides/real-debrid-api-token.md) says where to find it.
- A computer that stays on. Linux or Windows 10 and 11 work. So does Linux with Docker.
- FUSE, which lets a program show up as a drive. On Linux it is the `fuse3` package. On Windows it is [WinFsp](https://winfsp.dev/rel/).

+++ Linux

**1. Install FUSE 3.**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

Plex or Jellyfin runs as another user? Let other users read the drive once:

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. Download zurg and run it once.** Take `linux-arm64` instead of `linux-amd64` on an ARM machine.

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

The first run writes `config.yml`, downloads rclone into `bin/` and stops with `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Add your token and turn the mount on.** Open `config.yml` with `nano config.yml`. Replace `YOUR_RD_API_TOKEN_HERE` with your token. Then add these two lines at the end, each on its own line:

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

Make the folder and give it to yourself:

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. Start zurg.**

```bash
./zurg
```

In a second terminal, `ls /mnt/zurg` lists `__all__`, `__downloads__`, `movies`, `shows`, `__unplayable__` and `version.txt`. `ls /mnt/zurg/movies` lists your films. Stop zurg with `Ctrl+C`.

**5. Keep it running.** Make zurg a service that starts with the computer. Create `~/.config/systemd/user/zurg.service`:

```ini
[Unit]
Description=zurg
After=network-online.target

[Service]
WorkingDirectory=%h/zurg
ExecStart=%h/zurg/zurg
Restart=on-failure

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now zurg
sudo loginctl enable-linger "$USER"
```

The last line keeps zurg running when you are logged out.

+++ Windows

**1. Install WinFsp** from [winfsp.dev](https://winfsp.dev/rel/). Reboot if its installer asks.

**2. Download zurg and run it once.** Download `zurg-v1.0.1-windows-amd64.zip` from [zurg's releases](https://github.com/debridmediamanager/zurg-public/releases) and extract it into a folder you own, such as `C:\zurg`. Open PowerShell in that folder:

```powershell
.\zurg.exe
```

The first run writes `config.yml`, downloads `rclone.exe` into `bin\` and stops with `Update ./config.yml with your Real-Debrid token, then rerun zurg.`

**3. Replace `config.yml`** with this, your token in place of `YOUR_RD_API_TOKEN`:

```yaml
zurg: v1
token: YOUR_RD_API_TOKEN

port: 9999
mount_path: "Z:"

rclone_enabled: true
rclone_binary: bin\rclone.exe
ffprobe_binary: bin\ffprobe.exe
rclone_extra_args:
  - "--links"

directories:
  shows:
    group: media
    group_order: 10
    filters:
      - has_episodes: true
  movies:
    group: media
    group_order: 20
    only_show_the_biggest_file: true
    filters:
      - regex: /.*/
```

Keep the quotes around `"Z:"` and keep `--links`. [zurg's Windows notes](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) explain both.

**4. Start zurg** from your own desktop, not from a service or a remote session:

```powershell
.\zurg.exe
```

The `Z:` drive shows up in Explorer with `movies` and `shows`. To start zurg when you log in, follow [Running it in the background](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background).

+++ Docker

On Linux with Docker, zurg's repository has a compose file that runs zurg and rclone side by side.

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

Replace `yourtoken` with your Real-Debrid token and save. Then:

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

The last command lists your films. Another folder than `/mnt/zurg`? Change it on the `/mnt/zurg:/data:rshared` line of `docker-compose.yml` first. A container that reads the drive, such as Plex, needs it with `rslave`, for example `/mnt/zurg:/mnt/zurg:rslave`.

+++

On a Mac, install macFUSE first as [zurg on macOS](../setup/macos.md#step-1-install-macfuse) shows. The drive is then `/Volumes/Zurg`.

## Use the drive

- **Plex or Jellyfin**: add `movies` as a movie library and `shows` as a TV library. [A Real-Debrid library in Plex](../../guides/real-debrid-plex.md) walks through Plex.
- **Infuse, Kodi and other WebDAV players** can skip the drive and read `http://<zurg's IP>:9999/dav/` directly.
- **zurg's dashboard** is at `http://localhost:9999/config/`.

What you add to Real-Debrid from [DMM](../../dmm/index.md) or anywhere else shows up in the folders by itself.

## When something is wrong

| What you see | What to do |
|---|---|
| zurg log: `Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | The token is wrong or cut short. Copy it again from [real-debrid.com/apitoken](https://real-debrid.com/apitoken) into `config.yml`. |
| zurg log: `Config failed to load` | `config.yml` has a typo. A common one is a pasted line stuck to the end of the line before it. Every setting needs its own line. |
| zurg runs, but the folder or drive stays empty | `rclone_enabled: true` is missing. Without it zurg serves WebDAV and mounts nothing. Add it and start zurg again. |
| On Linux, Plex sees an empty folder | Plex runs as another user. Add `user_allow_other` to `/etc/fuse.conf` as in step 1, then restart zurg. |
| In Docker, Plex's container loses the folder after zurg restarts | Give that container the folder with `rslave`, as above. |

### The dashboard never opens and the network test keeps retrying

If the log repeats `No reachable hosts found. Trying again in 5 minutes.`, the public Linux build is waiting for its startup network test. Read `logs/zurg.log` on a native install or `docker compose logs zurg` with Docker. With the network defaults in this guide, you can run the test separately and let zurg use the result. The command uses the system DNS settings and the `PROXY` environment variable. If you set a proxy or DNS servers in `config.yml`, the command can test a different route.

For either setup, wait for `Network test completed!`. In the `Server list tested` line, check the numbered hosts for the IP version you use. The standalone command runs without your account token, so zero reachable geo hosts is expected. If it falls back to a latency check, look for the `Found` host counts instead.

**Native Linux (v1.0.0 or v1.0.1)**

1. Stop zurg. For the Linux service in step 5, run `systemctl --user stop zurg`. If you started it in a terminal, press `Ctrl+C`.
2. From zurg’s usual working directory (`cd ~/zurg` for this guide), run `./zurg network-test` as the same user. It writes the results into `data/`.
3. Start zurg the usual way (`systemctl --user start zurg` for the service, or `./zurg` in the terminal). Check `logs/zurg.log` for `Using cached network test results` and open the dashboard. If it still retries, include the host counts or the fallback message from `logs/network-test.log` when asking for help.

**Docker Compose (public v1.0.1)**

Run these commands from the directory containing the Compose file you used to start zurg.

```bash
docker compose stop zurg
docker compose run --rm --no-deps zurg network-test
docker compose start zurg
docker compose logs --since=2m -f zurg
```

The one-off container prints the numbered host counts in your terminal and writes the results to the service’s `zurgdata` volume at `/app/data`. In the service log, look for `Using cached network test results` at the latest startup. Press `Ctrl+C` to leave the log view and open the dashboard. If startup still retries, include the host counts or fallback message from the one-off command’s terminal output when asking for help.

Leave the default 24-hour test interval in place so the running service can check regional hosts with your account. If a later restart gets stuck again, repeat the steps.

Still stuck? Ask in the **zurg-support** forum on [Discord](https://discord.com/invite/7u4YjMThXP). [Getting help](../../guides/remote-help.md) says what to include.

## Questions

### Is zurg free?

For Real-Debrid, yes. zurg's public build v1.0.1 is free and covers Real-Debrid only. TorBox, the other debrid services and Usenet are in the nightly builds for [sponsors](https://gatekeeper.debridmediamanager.com/).

### Do the files download to my computer?

No. The files stay on Real-Debrid. A player reads only the part it is playing, as it would from a local disk.

### Do I need to install rclone?

No. zurg downloads rclone on its first run and starts it itself.

### Does it work with TorBox?

Yes, in the nightly builds for sponsors. See [TorBox with Jellyfin](torbox-jellyfin.md) or [TorBox with zurg](../providers/torbox.md).

### Can I watch it in Plex without running Plex Media Server?

Yes, with rex. It is a media server that owns no files, and every Plex app sees it as a Plex server. See [Watch your debrid library in Plex on your TV](../../rex/debrid-plex-tv.md).
