---
label: Windows
title: "Install zurg on Windows"
icon: terminal
order: 70
description: "Install zurg on Windows from PowerShell or by hand: WinFsp, the binary, the first setup and how to fix the errors you may see."
---

# Windows, the binary, from scratch

## One-line option

Run the optional sponsor bootstrap from PowerShell. It installs WinFsp through UAC downloads zurg and runs the
provider chooser and diagnostics:

```powershell
irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

It uses GitHub browser sign-in and installs into `$HOME\zurg`. Existing binaries and configs stay in place. Continue
below for the manual route.

No Docker, no WSL: the zurg `.exe` in a folder, a `config.yml` you write once, and a `Z:` drive in Explorer.
This page walks the whole thing in two passes — first **RealDebrid with the qBittorrent endpoint**, then a full reset and **Usenet with the SABnzbd endpoint** — because those are the two installs people actually make, and they exercise different halves of zurg.

Everything below was captured on a live install: Windows 11 Pro 23H2 (build 22631), PowerShell 5.1, WinFsp 2.0.23075, zurg `2026.08.30.0459-nightly-73-g5b4c9790`, and a Real-Debrid account plus a Usenet news account. User names have been changed. API keys and library counts are illustrative. So are any credentials.

## What you need

- **zurg.exe** — from the [sponsor releases](https://github.com/debridmediamanager/zurg/releases). Sponsor on [gatekeeper](https://gatekeeper.debridmediamanager.com/) to give your GitHub account access. This page assumes you have downloaded it.
- **WinFsp** — zurg mounts the library through rclone, and rclone needs WinFsp for a drive letter on Windows. Install it silently, or from the [installer](https://github.com/winfsp/winfsp/releases):

  ```powershell
  $url = "https://github.com/winfsp/winfsp/releases/download/v2.1/winfsp-2.1.25156.msi"
  Invoke-WebRequest -Uri $url -OutFile "$env:TEMP\winfsp.msi" -UseBasicParsing
  Start-Process msiexec.exe -ArgumentList "/i", "$env:TEMP\winfsp.msi", "/qn", "/norestart" -Wait
  ```

- **An account** — a Real-Debrid API token for the first pass, a news server for the second.

Nothing else. The built-in installer downloads rclone, and ffprobe too unless one is already on your PATH.

## Recommended: let zurg finish the setup

Make a folder, put `zurg.exe` in it and run the installer from PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\zurg" | Out-Null
Set-Location "$HOME\zurg"
# Copy the downloaded zurg.exe here, then:
.\zurg.exe setup
.\zurg.exe doctor
```

`setup` asks which providers to configure. Choose one or several of Real-Debrid, TorBox, AllDebrid, Usenet, Premiumize, Debrid-Link and Offcloud in priority order. It asks only for the selected credentials. It then:

1. Creates and validates `config.yml`.
2. Restricts its ACL to your user, SYSTEM and Administrators.
3. Downloads `bin\rclone.exe`, and `bin\ffprobe.exe` unless an ffprobe is already on your PATH (then `config.yml` says `ffprobe_binary: ffprobe`).
4. Enables the rclone mount at `Z:`.
5. Registers `\Zurg\zurg` as an interactive logon task and starts it when a desktop user is logged in.

Choose another unused drive when needed:

```powershell
.\zurg.exe setup --mount-path "Y:"
```

Setup is safe to run again. It updates the generated task but does not replace an existing `config.yml`.

The interactive task is deliberate. WinFsp drive mounts belong to the Windows logon session that creates them. A normal Windows service runs in session 0 and its drive is invisible to Plex and Explorer on the desktop. This installer behavior was verified on Windows 11 on 4 September 2026.

From nightly 2026.12.10 the task also starts zurg again within 5 minutes whenever it stops, for example when its window is closed. `.\zurg.exe service stop` switches that off until `.\zurg.exe service start`; run `.\zurg.exe setup` again to add it to a task made by an older build.

The walkthrough below shows the files and configuration behind the installer and then builds Real-Debrid and Usenet download-client setups. The manual first run and scheduled-task recipe are useful when you want to assemble those pieces yourself.

## 1. Manual first run: zurg builds its own home

Make a folder, put the binary in it, run it once with no config file:

```powershell
PS C:\Users\you> mkdir C:\Users\you\zurg
PS C:\Users\you\zurg> .\zurg.exe
```

zurg creates a provider-neutral default config, tells you what to do next and exits:

```
INFO  setup  Config file not found, creating default from config.simple.yml
INFO  zurg   Default config created at config.yml
INFO  zurg   Run zurg setup to choose provider(s), or add a providers block to config.yml, then rerun zurg.
```

Run `.\zurg.exe setup` to select providers and download the helpers. After setup the folder looks like:

```
C:\Users\you\zurg\
├── bin\                rclone.exe, and ffprobe.exe unless ffprobe was on your PATH
├── data\               library cache, keys, the __magic__ table
├── dump\
├── logs\               zurg.log, rclone.log
├── nzbs\               the Usenet watch directory (second pass)
├── strm\
├── config.yml
└── zurg.exe
```

The generated `config.yml` starts with an empty provider list and two directory filters. Setup fills the list from your choices. The manual examples below replace it with the config for each walkthrough.

## 2. The RealDebrid pass

### The config

Overwrite `config.yml` with this — a Real-Debrid token, the qBittorrent endpoint on, and the mount as `Z:`:

```yaml
zurg: v1
providers:
  - type: realdebrid
    token: YOUR_RD_API_TOKEN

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

ffprobe_binary: bin\ffprobe.exe   # or ffprobe, if that is what setup wrote
rclone_binary: bin\rclone.exe

rclone_enabled: true
mount_path: "Z:"
rclone_extra_args:
  - "--links"

magic:
  enabled: true

qbittorrent:
  enabled: true
  api_key: ""          # empty = zurg generates one and keeps it
  categories: [tv-sonarr, radarr]
```

Three Windows specifics in there:

- **`--links` is optional, and worth keeping anyway.** zurg serves the library as an rclone union of a local and a remote half, and WinFsp asks the mount root whether it is a symlink the moment the drive appears. Without the flag rclone answers that one probe with `ERROR : symlinks not supported without the --links flag: /` and mounts regardless — measured 2026-08-31 on zurg `2026.08.31.0443-nightly` against rclone 1.74.2 and 1.75.0, the drive, both halves of the union and a `__magic__` write behaved identically with and without it. With the flag the same probe logs `NOTICE: union root '': Symlinks support enabled` instead, and rclone will carry real symlinks if you ever put any under `data\local`. Keep it and the log stays clean.
- **`mount_path: "Z:"`** is a drive letter here, not a POSIX path. Any free letter works.
- **Keep `magic.enabled: true`** if you ever want Sonarr or Radarr importing from this machine — an import is a rename inside `__magic__`, and without it every import becomes a full download. The same applies to the Usenet pass below.

### Start it and read the log

Start zurg the plain way for now — a PowerShell window in the folder:

```powershell
PS C:\Users\you\zurg> .\zurg.exe --config config.yml
```

The first thing it does is Real-Debrid's network test — it unrestricts test links at every download region and measures latency, taking about twenty seconds. Then the lines that matter:

```
INFO  network_test  Network test completed!
INFO  zurg          Provider realdebrid ready (type=realdebrid)
INFO  router        __magic__ serves sidecar files from data\local\__magic__
INFO  router.qbittorrent  qBittorrent API on /api/v2 and /qbittorrent/api/v2, save path Z:/__magic__/__all__, categories tv-sonarr, radarr
INFO  router.qbittorrent  qBittorrent: generated an API key in data/qbittorrent-apikey — paste it into Sonarr or Radarr's API Key field, or pin one as qbittorrent.api_key in config.yml
INFO  zurg          Starting server on http://[::]:9999
INFO  rclone        rclone started with mount Z:, union local C:\Users\you\zurg\data\local
```

The log never prints the key itself. It is in `data\qbittorrent-apikey`. Then the library walk begins — the first start reads every torrent on the account, and on a large account that takes a while. The walk shares the provider's API budget with everything else on the account. **While it walks, `__magic__` answers *Library is still loading*** — that is expected, not a fault.

One warning you may see, known and not fatal:

| Warning | What it is |
|---|---|
| `Debug logging is enabled` | The generated config is verbose by default. Add `log_level: INFO` to quiet it. |

![zurg running in a PowerShell window](../../assets/windows-setup/20-console-rd.webp)

### The dashboard

`http://localhost:9999/` — library size climbing as the walk proceeds, traffic served, memory. The **Quick Links** are the whole UI: Torrent Manager, Config, Directories, Magic, Logs.

![The zurg dashboard on Windows](../../assets/windows-setup/10-dashboard-home.webp)

**Config** is where everything lives after the first run. The providers block shows the one account:

![The providers block with the Real-Debrid row](../../assets/windows-setup/12-config-providers.webp)

The download-client block — the same toggles you set in `config.yml`, editable here, every change stamped **Restart Required**, which is literal: both endpoints register their routes once at startup.

![The __magic__ and download clients block with the qBittorrent endpoint on](../../assets/windows-setup/13-config-magic-qbittorrent.webp)

And the mount block, showing the drive letter and the rclone supervision:

![The rclone mount block with Z: configured](../../assets/windows-setup/14-config-rclone.webp)

### The Z: drive

When zurg runs, `Z:` is a petabyte-scale filesystem in Explorer:

![File Explorer at the Z: drive](../../assets/windows-setup/21-explorer-z.webp)

**But only if zurg runs where Explorer can see it — and that is the one genuinely Windows-shaped rule in this setup.** A drive-letter mount belongs to the *logon session* that created it. Start zurg from an SSH connection or from a service and the mount exists, works, and is invisible to your desktop. This is not a bug in WinFsp or rclone; it is how Windows scopes drive letters. [The last section](#keeping-it-running-the-session-rules) has the working recipe — an interactive scheduled task — and what was measured trying the alternatives.

### Prove the qBittorrent endpoint

Same probes as on any platform, from any PowerShell:

```powershell
PS> $KEY = Get-Content data\qbittorrent-apikey
PS> Invoke-WebRequest "http://localhost:9999/api/v2/app/webapiVersion"

# the healthy unauthenticated answer is a 403 — "the API is here, log in"
PS> Invoke-RestMethod "http://localhost:9999/api/v2/app/version" -Headers @{ Authorization = "Bearer $KEY" }
v5.0.4
PS> (Invoke-RestMethod "http://localhost:9999/api/v2/app/preferences" -Headers @{ Authorization = "Bearer $KEY" }).save_path
Z:/__magic__/__all__
```

And add a torrent to it. A `.torrent` file goes up with `curl.exe -F` (plain `curl` in Windows PowerShell is `Invoke-WebRequest`, which has no `-F`), or any client does it for you:

```
INFO  router.qbittorrent  qBittorrent: added op1176 (dc98af37…) to realdebrid as W7FRRMVJWUOMS
```

The release this install grabbed was not cached on the account, so the \*arr-style queue showed a real download — progress climbing 2% → 10% → 50% → 75% → 99% over about six minutes with the rate Real-Debrid reported — and then:

```
INFO  router.qbittorrent  qBittorrent: op1176 (dc98af37…) finished on realdebrid
```

with the torrent reporting finished and a folder to import from:

```
"content_path": "Z:/__magic__/__all__/[NanakoRaws] One Piece S01E1176 (THK TV 1080p HEVC AAC)"
```

Reading the file through `Z:` pulled a megabyte in milliseconds — rclone's VFS read-ahead fronts the provider, so warm reads are local-disk fast and the articles stream in behind them.

One refusal worth knowing: the first release this install tried was named `…WEBRip…`, and Real-Debrid blocks some release names outright. zurg knows the patterns and refuses before spending an add slot:

```
WARN  router.qbittorrent  qBittorrent: realdebrid will not take op1176: it refuses that name outright, so the next account is tried
```

Pick a differently-named release and it goes through. The [torrent walkthrough](../guides/sonarr-radarr-torrents.md) covers the whole endpoint in depth — timeouts, cached-only mode, failure semantics — and the client settings are the same as there, with two Windows notes: **Host** `localhost` when the \*arr runs on the same machine, and the \*arr must run in the same logon session as zurg for it to see `Z:` — see [the session rules](#keeping-it-running-the-session-rules).

## 3. Reset

Switching the install from Real-Debrid to Usenet is a wipe: stop zurg, delete everything the first pass created, keep the binary and `bin\` so the helper downloads do not repeat.

```powershell
PS> cd C:\Users\you\zurg
PS> .\zurg.exe service uninstall      # removes the task setup made; or Unregister-ScheduledTask zurg for the manual one, or close the console window
PS> taskkill /IM zurg.exe /F ; taskkill /IM rclone.exe /F
PS> Get-ChildItem -Exclude zurg.exe, bin | Remove-Item -Recurse -Force
PS> Get-ChildItem

bin
zurg.exe
```

That `Get-ChildItem -Exclude … | Remove-Item` is the whole reset — `config.yml`, `data\`, `logs\`, `nzbs\`, all of it. What survives is exactly what a fresh install needs.

## 4. The Usenet pass

### The config

Same skeleton, different provider — a news account instead of a debrid token, and the SABnzbd endpoint instead of the qBittorrent one:

```yaml
zurg: v1
providers:
  - type: nzb
    nntp:
      host: news.example.usenet.com
      port: 563
      tls: true
      username: YOUR_NEWS_USERNAME
      password: YOUR_NEWS_PASSWORD
      connections: 8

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

ffprobe_binary: bin\ffprobe.exe   # or ffprobe, if that is what setup wrote
rclone_binary: bin\rclone.exe

rclone_enabled: true
mount_path: "Z:"
rclone_extra_args:
  - "--links"

magic:
  enabled: true

sabnzbd:
  enabled: true
  api_key: ""          # empty = zurg generates one and keeps it
  categories: [tv, movies]
```

Eight connections is plenty for streaming; the account's plan states its own cap.

### Start it

```powershell
PS C:\Users\you\zurg> .\zurg.exe --config config.yml
```

The contrast with the first pass is immediate: no walk. An NZB library starts empty — there is nothing to fetch from anywhere until you put an NZB in it — so startup is the network test, the endpoint lines, and the news connection:

```
INFO  nzb       NZB articles are kept in memory for the life of the process (nzb_segments: resident)
INFO  zurg      Provider nzb ready (type=nzb)
INFO  router    __magic__ serves sidecar files from data\local\__magic__
INFO  router.sabnzbd  SABnzbd API on /api and /sabnzbd/api, completed directory Z:/__magic__/__all__, categories tv, movies
INFO  router.sabnzbd  SABnzbd: generated an API key in data/sabnzbd-apikey — paste it into Sonarr or Radarr, or pin one as sabnzbd.api_key in config.yml
INFO  zurg      Starting server on http://[::]:9999
INFO  rclone    rclone started with mount Z:, union local C:\Users\you\zurg\data\local
INFO  zurg      Usenet account nzb connected: nntps://news.example.com:563 (8 connections)
```

zurg dials the news server the moment it starts and keeps the connections warm, TLS and all. The SABnzbd key lands in `data\sabnzbd-apikey`.

![zurg serving Usenet in a PowerShell window](../../assets/windows-setup/50-console-usenet.webp)

The dashboard now shows a library of nothing, which is correct:

![The dashboard with the Usenet provider, one item after the NZB below](../../assets/windows-setup/40-dashboard-usenet.webp)

The providers block carries the news account, and the download-client block now shows the SABnzbd half:

![The providers block with the nzb row](../../assets/windows-setup/41-config-providers-nzb.webp)

![The __magic__ and download clients block with the SABnzbd endpoint on](../../assets/windows-setup/42-config-magic-sabnzbd.webp)

### Drop an NZB in

The `nzbs\` directory is the whole intake. Put one NZB there — downloaded from any indexer — and zurg picks it up:

```powershell
PS> Copy-Item .\lanterns.nzb C:\Users\you\zurg\nzbs\
```

```
INFO  nzb  Loaded NZB lanterns.nzb: 8 files
```

That is the line that says the NZB parsed. The release appears as a folder under `__magic__\__all__` on the mount, and because a Usenet release names its files however the poster felt like, the inner file may look like `J8AZfuVQCD4yPpRIF566Bv0xKoEpYa3M.mkv` — the release folder carries the NZB's name, the files carry the poster's:

![File Explorer inside the library folder, showing the release folder](../../assets/windows-setup/51-explorer-magic-lanterns.webp)

Nothing has been downloaded at this point, and nothing will be until something reads a file. The first read of the episode — 162 MB — fetched exactly the articles covering the requested range, yEnc-decoded them, and answered; later reads were instant because the VFS had read ahead around them. A 60 GB remux costs 60 GB of disk nowhere, Usenet or debrid.

The SABnzbd endpoint answers the same probes as always:

```powershell
PS> $KEY = Get-Content data\sabnzbd-apikey
PS> Invoke-RestMethod "http://localhost:9999/api?mode=version&apikey=$KEY&output=json"
{"version":"4.5.1"}
PS> (Invoke-RestMethod "http://localhost:9999/api?mode=get_config&apikey=$KEY&output=json").config.misc.complete_dir
Z:/__magic__/__all__
```

A wrong key is refused in the body, with an HTTP 200 — that is how SABnzbd itself behaves, and zurg copies it:

```powershell
PS> Invoke-RestMethod "http://localhost:9999/api?mode=queue&apikey=wrong&output=json"
{"status":false,"error":"API Key Incorrect"}
```

For the client side — Sonarr, Radarr, categories, root folders under `Z:\__magic__` — the [Usenet walkthrough](../guides/sonarr-radarr.md) is the step-by-step, and every path in it maps by replacing `/mnt/zurg/__magic__` with `Z:\__magic__`. The [Usenet guide](../guides/usenet.md) covers block accounts, retention and repair.

## Keeping it running: the session rules

A drive letter belongs to the logon session that mounted it. In practice, on the machine this page was captured on:

| How zurg was started | The mount |
|---|---|
| A PowerShell window you opened | `Z:` on your desktop |
| SSH (`ssh you@machine … zurg.exe`) | Works, serves, **invisible on the desktop** — the SSH logon session is not yours |
| `Invoke-CimMethod Win32_Process Create` from SSH | Same — the new process inherits the caller's logon session |
| PsExec `-i 1` | Process on the interactive session, but in its **own** logon session — mount still invisible to the desktop |
| **An interactive scheduled task** | **`Z:` on your desktop** |

`zurg setup` creates the working interactive task automatically. Manage it from the zurg directory:

```powershell
.\zurg.exe service status
.\zurg.exe service restart
.\zurg.exe service stop
.\zurg.exe service start
.\zurg.exe service uninstall
```

Stop and restart ask zurg to shut down gracefully first so its rclone child releases the drive. `uninstall` removes the task but leaves the binary, config, data, logs and cache.

The manual equivalent is a scheduled task that runs as you only when you are logged on:

```powershell
$wdir = "C:\Users\you\zurg"
Set-Content "$wdir\start-zurg.cmd" "@echo off`ncd /d $wdir`nzurg.exe --config config.yml"

$action    = New-ScheduledTaskAction -Execute "cmd.exe" -Argument "/c $wdir\start-zurg.cmd"
$trigger   = New-ScheduledTaskTrigger -Once -At (Get-Date).AddSeconds(5)
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive
$settings  = New-ScheduledTaskSettingsSet -Priority 4 -AllowStartIfOnBatteries -ExecutionTimeLimit ([TimeSpan]::Zero)
Register-ScheduledTask -TaskName "zurg" -Action $action -Trigger $trigger `
  -Principal $principal -Settings $settings -Force
Start-ScheduledTask -TaskName "zurg"
```

A **logon trigger** (`New-ScheduledTaskTrigger -AtLogOn`) instead of `-Once` makes it come back on reboot. `ExecutionTimeLimit ([TimeSpan]::Zero)` matters — without it the Task Scheduler kills the task after 72 hours.

Two traps measured on this box:

- **A console with `-NoExit` wedges the task slot.** If the launcher leaves a window open after zurg stops, the scheduler considers the task still running and every later `Start-ScheduledTask` is refused with `0x800710E0`. `Stop-ScheduledTask zurg` before starting it again, or run the binary directly as above so the task ends when zurg ends.
- **`Get-PSDrive` in one window does not falsify the mount.** The drive is visible to processes in the *same logon session* — your desktop apps — not to every PowerShell you happen to open. If `Z:` is missing in a window, check where that window's session came from before concluding the mount died.

If you do not need Explorer at all — a headless box, or clients that speak HTTP — none of this matters: run zurg however you like and point things at `http://localhost:9999/dav/` or the endpoints. The session rule only governs the drive letter.

### Raise the priority of an older task

`-Priority 4` runs zurg and its rclone as normal programs. Without it Windows gives a task low priority and takes its memory away first, and playback can then stall while the PC still has memory free. A task you made from an older version of this page, or that `zurg setup` made with a zurg older than nightly 2026.12.25, lacks it. Updating zurg does not change the task. Set it once, in PowerShell as administrator:

```powershell
Get-ScheduledTask zurg | ForEach-Object { $_.Settings.Priority = 4; Set-ScheduledTask -InputObject $_ }
```

It takes effect the next time zurg starts, so restart zurg when nothing is playing.

## Reaching zurg from another machine

Programs on this PC reach zurg at `localhost`. Windows Firewall keeps everything else on your network out until you let it in. For Sonarr, Radarr, a media server or a browser on another machine, run this once in PowerShell as administrator (with another `port:` in `config.yml`, use that number):

```powershell
New-NetFirewallRule -DisplayName zurg -Protocol TCP -LocalPort 9999
```

The other machine then uses this PC's IPv4 address, which `ipconfig` prints, in place of `localhost`.

If it still gets no answer, look for a rule that blocks zurg. Clicking Cancel on Windows' prompt to allow zurg.exe saves one, and a block rule wins over the rule above. This removes those for `zurg.exe` in `$HOME\zurg`, also as administrator (change the path if zurg is elsewhere):

```powershell
Get-NetFirewallApplicationFilter -Program "$HOME\zurg\zurg.exe" | Get-NetFirewallRule | Where-Object Action -eq Block | Remove-NetFirewallRule
```

## Keeping the cache small

The mount saves what it reads, which for a film played to the end is the whole file, to `data\rclone-cache` inside the zurg folder (`$HOME\zurg\data\rclone-cache` if you used the one-line install). It keeps it after playback ends and grows up to 20G by default, and stops caching when the drive is down to 30G free (rclone 1.64 or newer).

Don't count on the 72h age limit to clean it up. Plex's scheduled tasks read the cached files every night, which resets their age, so nothing ever expires. The size cap is the limit that actually holds.

To change either limit, set both in `config.yml`. `rclone_extra_args` is one list, so add the new lines under the `--links` you already have instead of writing a second `rclone_extra_args:`:

```yaml
rclone_extra_args:
  - "--links"
  - "--vfs-cache-max-size"
  - "50G"
  - "--vfs-cache-min-free-space"
  - "20G"
```

`--vfs-cache-min-free-space` makes rclone stop caching when the drive gets that close to full. Then restart zurg:

```powershell
.\zurg.exe service restart
```

rclone trims the cache down to the new cap after the restart. To empty it right away, stop zurg first:

```powershell
.\zurg.exe service stop
Remove-Item -Recurse -Force .\data\rclone-cache\vfs\*, .\data\rclone-cache\vfsMeta\* -ErrorAction SilentlyContinue
.\zurg.exe service start
```

To check how much space it really takes, open the `rclone-cache` folder's Properties and read **Size on disk**. Partly downloaded files are sparse, so **Size** reports far more than the drive actually holds.

More detail is in [Disk the mount uses](../reference/config.md#disk-the-mount-uses).

## Running a script when the library changes

`on_library_update` runs in PowerShell on Windows. Each changed path is one
element of `$args`, spaces and all. Hand them on with `@args`:

```yaml
on_library_update: '& C:\zurg\my_update.ps1 @args'
```

Inside `my_update.ps1`, `$args[0]` is the first path. zurg already refreshes
Plex, Jellyfin and Emby itself, so you only need this for anything else, such
as a filebot run. The old `plex_update.ps1 --% "$args"` example passed the
text `$args` and every path split at its spaces. Replace it with the line above.

## Updating zurg

A sponsor build replaces itself:

```powershell
cd $HOME\zurg
.\zurg.exe update
.\zurg.exe service restart
```

`update` takes the newest nightly, checks the download reports the version it expected before replacing anything, and moves the running `zurg.exe` aside so Windows will let the new one land. When the installed build is already the newest it says so and changes nothing. The restart runs the new build.

On a build too old to carry the command, the installer does the same job:

```powershell
$env:ZURG_INSTALL_MODE = "update"; irm https://raw.githubusercontent.com/debridmediamanager/zurg-site/main/public/install.ps1 | iex
```

## When something is wrong

Start with `.\zurg.exe doctor` in the zurg folder (`cd $HOME\zurg`). It checks the install and prints a `PASS`, `WARN` or `FAIL` line for each part. The rows below were checked on Windows 11 Pro with PowerShell 5.1 and zurg `2026.11.14.1134-nightly` on 14 November 2026.

| What you see | What to do |
|---|---|
| `iex : The property 'OSArchitecture' cannot be found on this object.` right after the install command | A bug in the installer, fixed on 12 September 2026. Run the same command again. If you saved a copy of `install.ps1` before then, download it again. |
| The installer stops with `zurg doctor found a failed check.` | The installer runs `zurg doctor` last, and one check failed. The `FAIL` line just above says which one; the rows below cover them. After the fix, run `.\zurg.exe doctor` again in `$HOME\zurg`. It waits up to two minutes for zurg to start and mount `Z:`. |
| `FAIL mount` with `drive Z: is already in use on this computer so rclone cannot mount there. Pick a drive letter nothing else uses` | Something else already has `Z:`: a USB disk, a network drive, or an rclone you set up before zurg did it for you. Give zurg a free letter with `.\zurg.exe setup --mount-path "Y:"`, then `.\zurg.exe service restart`. Setup keeps your accounts and settings and only moves the drive. |
| `WARN service user service is installed but not running`, then `FAIL HTTP` with `No connection could be made because the target machine actively refused it.` | zurg isn't running. It starts when you log in to Windows. Log in to the desktop and run `.\zurg.exe service start`. |
| `Error: service zurg is not installed` after `.\zurg.exe service start` | zurg's scheduled task is missing, usually because zurg was started by hand. Run `.\zurg.exe setup` in the zurg folder. It keeps your `config.yml`, adds the task and starts zurg. |
| `Error: config ./config.yml is not valid YAML: yaml: unmarshal errors:` and `mapping key "enable_repair" already defined at line 38` | That setting is in `config.yml` twice. Open the file with `notepad config.yml`, delete one of the two lines the error names, save, and run `.\zurg.exe service restart`. |
| You can't open `Z:` in Explorer, or it's not there | The session rule: see [above](#keeping-it-running-the-session-rules). The mount is probably fine; check `http://localhost:9999/http/` in a browser first. If `doctor` says `FAIL mount`, the rows above say why. |
| `dir Z:\` says `Cannot find drive. A drive with the name 'Z' does not exist.` | That PowerShell can't see the drive. A window opened with **Run as administrator** doesn't see `Z:`, and neither does an SSH session: both run apart from your desktop session, where `Z:` lives. Use a normal PowerShell window, or Explorer. |
| `symlinks not supported without the --links flag` | `--links` missing from `rclone_extra_args`. Cosmetic — rclone answering WinFsp's symlink probe of the mount root, once, as the drive comes up. The mount works without it; add the flag to silence the line. |
| `Z:` has `movies` and `shows` but they're empty, or `Library is still loading` under `__magic__` or `/http/` | The first Real-Debrid run walks the account. Wait. On a large account it can take most of an hour. `curl.exe http://localhost:9999/ready` prints `ready` once it's done. An NZB library never says this — it starts empty. |
| `realdebrid will not take <name>: it refuses that name outright` | Real-Debrid blocks some release names (`WEBRip` and friends). Grab a differently-named release; nothing is wrong with the setup. |
| An add fails with `could not read back id=…` or rate-limit text | The account's API budget is spent. A first library walk can spend it. So can a second zurg on the same token. Let the walk finish. Do not share one token across instances. |
| Task start refused, `0x800710E0` | The task is still "running" — a launcher window never exited. `Stop-ScheduledTask zurg`, then start. |
| `data\rclone-cache` keeps growing | That is the mount's playback cache, capped at 20G by default. See [Keeping the cache small](#keeping-the-cache-small). |

Still stuck? Ask in the **zurg-support** forum on [Discord](https://discord.com/invite/7u4YjMThXP). [Getting help](../../guides/remote-help.md) says what to include.

## PowerShell over SSH, for the remote-minded

Windows PowerShell parses some POSIX habits badly, and SSH eats quoting. `&&` is not a separator; `2>/dev/null` is not a redirect; `$_.Property` inside an inline `-Command` arrives mangled. For anything non-trivial, put it in a `.ps1`, copy it over, and run `powershell -ExecutionPolicy Bypass -File C:\path\script.ps1` — the whole rig on this page was driven exactly that way.

## See also

- [Linux](linux.md), [Docker](docker.md) and [macOS](macos.md) — the same install on other platforms
- [Sonarr & Radarr for torrents](../guides/sonarr-radarr-torrents.md) — the qBittorrent endpoint end to end, client settings included
- [Sonarr & Radarr](../guides/sonarr-radarr.md) — the SABnzbd endpoint, same
- [Usenet](../guides/usenet.md) — news accounts, retention, repair, the `nzb` backend in depth
- [`__magic__`](../guides/magic.md) — the directory both endpoints import from
