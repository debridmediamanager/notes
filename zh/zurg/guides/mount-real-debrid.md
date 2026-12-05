# 如何把 Real-Debrid 挂载为磁盘？ {#how-do-i-mount-real-debrid-as-a-drive}

**zurg** 是推荐的方式。它把你 Real-Debrid 账户里的所有内容都显示成一个文件夹。在 Windows 上它是 `Z:` 盘。里面有 `movies` 和 `shows` 两个文件夹，内容已经分好类。Plex、Jellyfin、文件管理器或任何播放器都能像打开普通磁盘一样打开这些文件。不需要先下载，每个文件在被读取时直接从 Real-Debrid 串流播放。zurg 的公开版本**对 Real-Debrid 免费**。它会自行下载 rclone，所以不需要再额外设置其他东西。

赞助者可以改用 zurg 的每日构建版。这个版本会把 TorBox、AllDebrid、Premiumize、Debrid-Link、Offcloud 和 Usenet 也加入同一个文件夹。它还附带一个安装程序，可以自动完成下面的每一步。参见 [安装设置](../setup/index.md) 和 [赞助能给你带来什么](../../guides/sponsorship.md)。

## 你需要准备 {#what-you-need}

- 一个 Real-Debrid 高级账户及其 API token。[你的 Real-Debrid API token](../../guides/real-debrid-api-token.md) 说明了在哪里找到它。
- 一台需要保持开机的电脑。Linux 或 Windows 10 和 11 均可，带 Docker 的 Linux 也可以。
- FUSE，它能让程序显示为一个驱动器。在 Linux 上是 `fuse3` 软件包。在 Windows 上是 [WinFsp](https://winfsp.dev/rel/)。

+++ Linux

**1. 安装 FUSE 3。**

```bash
sudo apt-get update
sudo apt-get install -y fuse3
```

如果 Plex 或 Jellyfin 以其他用户身份运行？执行一次以下命令，让其他用户能读取该驱动器：

```bash
echo user_allow_other | sudo tee -a /etc/fuse.conf
```

**2. 下载 zurg 并运行一次。** 如果是 ARM 机器，请用 `linux-arm64` 代替 `linux-amd64`。

```bash
mkdir -p ~/zurg && cd ~/zurg
curl -fLO https://github.com/debridmediamanager/zurg-public/releases/download/v1.0.1/zurg-v1.0.1-linux-amd64.zip
unzip zurg-v1.0.1-linux-amd64.zip
./zurg
```

第一次运行会生成 `config.yml`，下载 rclone 到 `bin/`，然后显示 `Update ./config.yml with your Real-Debrid token, then rerun zurg.` 并停止。

**3. 添加你的 token 并开启挂载。** 用 `nano config.yml` 打开 `config.yml`。把 `YOUR_RD_API_TOKEN_HERE` 替换成你的 token。然后在末尾添加以下两行，每行一条：

```yaml
mount_path: /mnt/zurg
rclone_enabled: true
```

创建文件夹并把所有权交给自己：

```bash
sudo mkdir -p /mnt/zurg
sudo chown "$USER" /mnt/zurg
```

**4. 启动 zurg。**

```bash
./zurg
```

在第二个终端中，`ls /mnt/zurg` 会列出 `__all__`、`__downloads__`、`movies`、`shows`、`__unplayable__` 和 `version.txt`。`ls /mnt/zurg/movies` 会列出你的电影。按 `Ctrl+C` 停止 zurg。

**5. 让它持续运行。** 把 zurg 设置为随电脑启动的服务。创建 `~/.config/systemd/user/zurg.service`：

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

最后一行可以让 zurg 在你注销后继续运行。

+++ Windows

**1. 从 [winfsp.dev](https://winfsp.dev/rel/) 安装 WinFsp。** 如果安装程序要求，请重启。

**2. 下载 zurg 并运行一次。** 从 [zurg 的发布页](https://github.com/debridmediamanager/zurg-public/releases) 下载 `zurg-v1.0.1-windows-amd64.zip`，解压到你有权限的文件夹，例如 `C:\zurg`。在该文件夹中打开 PowerShell：

```powershell
.\zurg.exe
```

第一次运行会生成 `config.yml`，下载 `rclone.exe` 到 `bin\`，然后显示 `Update ./config.yml with your Real-Debrid token, then rerun zurg.` 并停止。

**3. 替换 `config.yml`** 为以下内容，并将 `YOUR_RD_API_TOKEN` 换成你的 token：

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

保留 `"Z:"` 周围的引号，并保留 `--links`。[zurg 的 Windows 说明](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#--links-is-required) 解释了这两点。

**4. 启动 zurg。** 请在你自己的桌面上启动，不要通过服务或远程会话启动：

```powershell
.\zurg.exe
```

`Z:` 驱动器会在资源管理器中显示 `movies` 和 `shows`。如果要在登录时启动 zurg，请参阅[在后台运行](https://github.com/debridmediamanager/zurg-public/blob/main/WINDOWS.md#running-it-in-the-background)。

+++ Docker

在带 Docker 的 Linux 上，zurg 的仓库中有一个 compose 文件，可以同时运行 zurg 和 rclone。

```bash
git clone https://github.com/debridmediamanager/zurg-public.git
cd zurg-public
nano config.yml
```

将 `yourtoken` 替换成你的 Real-Debrid token，然后保存。接着执行：

```bash
sudo mkdir -p /mnt/zurg
docker compose up -d
ls /mnt/zurg/movies
```

最后一条命令会列出你的电影。如果不想用 `/mnt/zurg`，请先修改 `docker-compose.yml` 中的 `/mnt/zurg:/data:rshared` 这一行。需要读取该驱动器的容器（例如 Plex）应使用 `rslave`，例如 `/mnt/zurg:/mnt/zurg:rslave`。

+++

在 Mac 上，请先按照 [macOS 上的 zurg](../setup/macos.md#step-1-install-macfuse) 的说明安装 macFUSE。然后驱动器路径为 `/Volumes/Zurg`。

## 使用磁盘 {#use-the-drive}

- **Plex 或 Jellyfin**：把 `movies` 添加为电影库，把 `shows` 添加为剧集库。[在 Plex 中使用 Real-Debrid 库](../../guides/real-debrid-plex.md) 一文详细介绍了 Plex 的设置。
- **Infuse、Kodi 和其他 WebDAV 播放器** 可以跳过挂载的驱动器，直接读取 `http://<zurg's IP>:9999/dav/`。
- **zurg 的仪表板** 位于 `http://localhost:9999/config/`。

你在 [DMM](../../dmm/index.md) 或其他地方添加到 Real-Debrid 的内容，会自动出现在这些文件夹中。

## 出现问题时 {#when-something-is-wrong}

| 你看到的 | 该怎么做 |
|---|---|
| zurg 日志：`Failed to get user information: api response error: bad_token (status code: 401) (code: 8) trying again in 30 seconds` | token 不对，或者被截断了。请从 [real-debrid.com/apitoken](https://real-debrid.com/apitoken) 重新复制一次，粘贴到 `config.yml` 里。 |
| zurg 日志：`Config failed to load` | `config.yml` 有拼写错误。常见情况是粘贴时，一行内容被接到了上一行的末尾。每个设置都必须单独占一行。 |
| zurg 能运行，但文件夹或驱动器一直是空的 | 缺少 `rclone_enabled: true`。没有它，zurg 只会提供 WebDAV，不会挂载任何东西。请加上它，然后重新启动 zurg。 |
| 在 Linux 上，Plex 看到的是空文件夹 | Plex 是以另一个用户身份运行的。请按第 1 步的方法，在 `/etc/fuse.conf` 中加入 `user_allow_other`，然后重启 zurg。 |
| 在 Docker 中，zurg 重启后 Plex 的容器就丢失了文件夹 | 按上面的方法，用 `rslave` 把文件夹挂载给这个容器。 |

还是搞不定？请到 [Discord](https://discord.com/invite/7u4YjMThXP) 上的 **zurg-support** 论坛提问。[获取帮助](../../guides/remote-help.md) 中说明了需要提供哪些信息。

## 常见问题 {#questions}

### zurg 免费吗？ {#is-zurg-free}

对于 Real-Debrid 来说，是的。zurg 的公开版本 v1.0.1 免费，并且只支持 Real-Debrid。TorBox、其他 debrid 服务和 Usenet 则在[赞助者](https://gatekeeper.debridmediamanager.com/)可用的每日构建版本中。

### 文件会下载到我的电脑上吗？ {#do-the-files-download-to-my-computer}

不对。文件仍然保存在 Real-Debrid 上。播放器只读取正在播放的那部分，就像从本地硬盘读取一样。

### 需要安装 rclone 吗？ {#do-i-need-to-install-rclone}

不对。zurg 第一次运行时会自己下载 rclone，并自行启动它。

### 支持 TorBox 吗？ {#does-it-work-with-torbox}

是的，在赞助者可用的 nightly 构建版本中可以。参见 [TorBox 与 Jellyfin](torbox-jellyfin.md) 或 [TorBox 与 zurg](../providers/torbox.md)。

### 不运行 Plex Media Server 也能在 Plex 里看吗？ {#can-i-watch-it-in-plex-without-running-plex-media-server}

是的，用 rex。它是一个不存储任何文件的媒体服务器，每个 Plex 应用都会把它当作 Plex 服务器。参见 [在电视上通过 Plex 观看你的 debrid 库](../../rex/debrid-plex-tv.md)。
