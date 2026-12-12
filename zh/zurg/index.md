# zurg

zurg 会把你的 debrid 账户和 Usenet 库合并到一个虚拟文件夹里。你的播放器边播放边读取视频,所以一部 60 GB 的电影不需要占用 60 GB 的本地磁盘空间。

## 设置 {#setup}

[为你的环境做选择](../guides/choose-your-setup.md)：如果你还在决定把 zurg 装在哪里，可以先看这一页。[安装指南](setup/index.md)介绍了各个安装程序，以及每个平台需要准备的东西。

- **在电脑上**：[Linux](setup/linux.md)、[macOS](setup/macos.md) 或 [Windows](setup/windows.md)
- **在容器里**：[Linux 上的 Docker](setup/docker.md) 或 [Unraid](setup/unraid.md)
- **在手机或电视上**：[Android 和 Google TV 版 zurg+rex](guides/android.md)

## 服务商 {#providers}

[在设置时添加账户](providers/index.md)，可以在设置向导、仪表盘或 `config.yml` 中完成。选择你使用的服务，查看所需的凭据和设置。

- **Debrid** — [Real-Debrid](providers/realdebrid.md)、[TorBox](providers/torbox.md)、[AllDebrid](providers/alldebrid.md)、[Premiumize](providers/premiumize.md)、[Debrid-Link](providers/debridlink.md) 或 [Offcloud](providers/offcloud.md)
- **Usenet** — [你自己的新闻服务器](providers/usenet.md)或 [TorBox 托管的 Usenet](providers/torbox-nzb.md)

关于账户限制和自带新闻服务器的信息，请参阅 [TorBox 限制](providers/torbox-limits.md)、[TorBox 新闻服务器](providers/torbox-news-server.md)和 [ElfHosted 新闻服务器](providers/elfhosted-news-server.md)。

## 指南 {#guides}

[浏览所有 zurg 指南](guides/index.md) 或选择一项任务。

- **观看**：使用 [Plex Media Server](guides/plex.md)、[rex 与 Plex 应用](../rex/with-zurg.md)、[Jellyfin](guides/jellyfin.md) 或 [Stremio](guides/stremio.md)。
- **自动化请求**：使用 [Sonarr 与 Radarr](guides/index.md#automation)、[DMM Wanted 列表](guides/dmm-wanted.md) 或 [Seerr](guides/acquisition.md)。
- **整理文件**：在 [`__magic__`](guides/magic.md) 中整理，或[重命名资源](guides/renaming.md)。

## 迁移 {#migrating}

[对比媒体服务器](compare.md)或[规划迁移到 zurg](migrate/index.md)。切换之前,先检查文件路径、观看记录和自定义海报会怎样变化。

## 参考 {#reference}

[zurg 参考文档](reference/index.md)涵盖了[配置](reference/config.md)、[命令](reference/cli.md)、[标签](reference/tags.md)、[MCP 服务器](reference/mcp.md)、[出站身份](reference/outbound-identity.md)和[更新日志](reference/changelog.md)。

| 库地址 | 用途 |
|---|---|
| `/dav/` | WebDAV 客户端和 rclone 挂载 |
| `/http/` | 在网页浏览器中浏览库 |
| `/infuse/` | 供 Infuse 使用的 WebDAV |
| `/strm/` | `.strm` 文件中的签名 URL |

## 内部机制 {#internals}

[探索 zurg 内部机制](internals/index.md),了解架构、性能数据、客户端协议和测试。

[下载 zurg](https://zurg.debridmediamanager.com/zh/download.html) · [赞助](https://gatekeeper.debridmediamanager.com/) · [获取帮助](../guides/remote-help.md)
