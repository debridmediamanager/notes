# 按任务查看指南 {#guides}

[播放器](#players) · [自动化](#automation) · [迁移](#migration) · [帮助](#help)

## 从这里开始 {#general}

- [根据你的播放器和账户选择配置](choose-your-setup.md)
- [用通俗的话了解每个组件的作用](glossary.md)
- [Usenet 新手入门](usenet-for-beginners.md)介绍服务商、索引站和 NZB
- [获取你的 Real-Debrid API token](real-debrid-api-token.md)，并解决登录错误
- [查看赞助包含哪些内容](sponsorship.md)

## 使用 DMM 查找和分享资源 {#dmm}

- [登录、搜索并添加资源](../dmm/index.md)
- [在 DMM 中使用 TorBox](../dmm/torbox.md)
- [分享或导入哈希列表](../dmm/hashlists.md)
- [在 Android 和 Fire TV 上使用 DMM Mobile](../dmm/android.md)
- [为 Safari 添加 DMM 按钮](../dmm/safari.md)

## 使用 zurg 搭建媒体库 {#zurg}

- [在 Linux](../zurg/setup/linux.md)、[Docker](../zurg/setup/docker.md)、[Unraid](../zurg/setup/unraid.md)、[macOS](../zurg/setup/macos.md) 或 [Windows](../zurg/setup/windows.md) 上[安装 zurg](../zurg/setup/index.md)
- [添加提供商](../zurg/providers/index.md)或[设置 Usenet](../zurg/guides/usenet.md)
- [将 Real-Debrid 挂载为驱动器](../zurg/guides/mount-real-debrid.md)
- [使用 Docker Compose 运行 zurg、Plex Media Server 和 rex](../zurg/guides/docker-compose.md)
- [使用树莓派作为主机、NVIDIA Shield 作为播放器](raspberry-pi-shield.md)

## 在播放器中观看 {#players}

### Plex

- **搭配 Plex Media Server** — [Real-Debrid](real-debrid-plex.md)、[Usenet](../zurg/guides/usenet-plex.md) 或 [Plex 设置与扫描](../zurg/guides/plex.md)
- **搭配 rex** — [在电视上的 Plex 应用中观看你的 debrid 库](../rex/debrid-plex-tv.md)

### Jellyfin 和 Emby {#jellyfin-and-emby}

- [TorBox 在 Jellyfin 中使用](../zurg/guides/torbox-jellyfin.md) 或 [Usenet 在 Jellyfin 中使用](../zurg/guides/usenet-jellyfin.md)
- [Jellyfin 设置](../zurg/guides/jellyfin.md) 和 [Jellyfin 与 Emby 扫描报告](../zurg/guides/library-scan-report.md)

### Stremio

- [从 DMM 投射一个资源](../dmm/stremio.md) 或 [将 DMM Cast 与 Debridio 配合使用](debridio-to-dmm-cast.md)
- [使用 zurg 的 Stremio 插件搜索 Usenet](../zurg/guides/stremio.md)

## 为 Plex 应用运行 rex {#rex}

- [安装前阅读 rex 常见问题](../rex/faq.md)
- [探索 IPTV、本地媒体和网络视频的社区插件](../rex/community-addons.md)
- 连接[你自己的应用](../rex/any-source.md)、[Stremio 插件](../rex/stremio.md)或 [zurg](../rex/with-zurg.md)
- 在 Android 上运行 [rex 安卓版](../rex/android.md)，或在 Android 和 Google TV 上运行 [zurg+rex](../zurg/guides/android.md)
- 添加[直播电视](../rex/live-tv.md)或[音乐](../rex/music.md)
- [分享 rex](../rex/sharing.md)，或[让应用直接从你的服务商下载](../rex/direct-download.md)

## 自动搜索和请求 {#automation}

### 索引器和下载客户端 {#indexers-and-download-clients}

- [将 DMM 添加为索引器](../dmm/sonarr-radarr-indexer.md)，[在 Prowlarr 中筛选已缓存结果](../dmm/prowlarr.md)，或[比较 Torznab 订阅源](../dmm/torznab-comparison.md)
- 将 zurg 用作[种子](../zurg/guides/sonarr-radarr-torrents.md)或 [Usenet](../zurg/guides/sonarr-radarr.md) 的下载客户端
- [让 zurg 为 Sonarr 和 Radarr 搜索](../zurg/guides/sonarr-radarr-fetch.md)
- [在 Sonarr 和 Radarr 中订阅列表](../zurg/guides/import-lists.md)
- [设置 Whisparr](../zurg/guides/whisparr.md)

### 观看列表和请求 {#watchlists-and-requests}

- [使用 DMM 的 Wanted 列表](../zurg/guides/dmm-wanted.md)或[将 Seerr 请求发送到 DMM](../dmm/seerr.md)
- [连接你的 Plex 观看列表](../zurg/guides/plex-watchlist.md)或[在 Seerr 和 zurg 中使用你自己的索引器](../zurg/guides/acquisition.md)

## 整理你的媒体库 {#organize-your-library}

- [在 `__magic__` 中整理文件](../zurg/guides/magic.md) 或 [重命名文件和发布资源](../zurg/guides/renaming.md)
- [导出和导入本地 debrid 库](../zurg/guides/local-libraries.md)
- [用 Bazarr 添加字幕](../zurg/guides/subtitles.md) 或 [用 Kometa 和 rex 创建合集](../rex/kometa.md)

## 比较工具并迁移媒体库 {#migration}

- [与其他服务器对比 zurg](../zurg/compare.md)，或 [对比 Plex 的 NZBDav 替代方案](nzbdav-alternatives.md)
- [从 plex_debrid 迁移](plex-debrid-migration.md)
- 从 [AltMount](../zurg/migrate/altmount.md)、[decypharr](../zurg/migrate/decypharr.md)、[InfiniDysk](../zurg/migrate/infinidysk.md)、[nzbdav](../zurg/migrate/nzbdav.md) 或 [streamnzb](../zurg/migrate/streamnzb.md) 切换前，请先 [规划迁移到 zurg](../zurg/migrate/index.md)
- [从 Plex 迁移到 rex](../rex/from-plex.md)，并 [导入你的观看历史](../rex/import-watched.md)

## 构建 rex 插件 {#build-a-rex-addon}

- [了解插件如何工作](../rex/addons.md)
- 按照教程设置[家庭视频](../rex/addon-home-videos.md)、[音乐](../rex/addon-music.md)或 [IPTV](../rex/addon-iptv.md)
- [添加字幕、章节和播放列表](../rex/addon-more.md)

## 故障排除与帮助 {#help}

- [Stremio 显示“Torrent is being downloaded to debrid”](torrent-being-downloaded-to-debrid.md)
- [Sonarr 显示“Downloaded - Waiting to Import”](sonarr-stuck-importing.md)
- [获取 DMM、zurg 或 rex 的帮助](remote-help.md)
