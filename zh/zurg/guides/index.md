# zurg 指南 {#guides}

第一次接触 zurg?请先[在你的主机上安装它](../setup/index.md),再[添加一个提供商](../providers/index.md)。

## 设置媒体库 {#set-up-the-library}

- [将 Real-Debrid 挂载为驱动器](mount-real-debrid.md)
- [连接你的 Usenet 账户并添加 NZB](usenet.md)
- [使用 Docker Compose 运行 zurg、Plex 和 rex](docker-compose.md)
- [在 Android 和 Google TV 上运行 zurg+rex](android.md)

## 连接播放器 {#connect-a-player}

- **Plex** — [Real-Debrid 在 Plex 中使用](../../guides/real-debrid-plex.md)、[Usenet 在 Plex 中使用](usenet-plex.md)、[Plex 设置与扫描](plex.md)，或 [rex 配合 zurg](../../rex/with-zurg.md)
- **Jellyfin 和 Emby** — [TorBox 在 Jellyfin 中使用](torbox-jellyfin.md)、[Usenet 在 Jellyfin 中使用](usenet-jellyfin.md)、[Jellyfin 设置](jellyfin.md)，或 [Jellyfin 和 Emby 扫描报告](library-scan-report.md)
- **Stremio** — [使用 zurg 插件搜索 Usenet](stremio.md)

## 自动搜索和导入 {#automation}

- **Sonarr 和 Radarr 搜索。** 将 zurg 设置为 [torrents](sonarr-radarr-torrents.md) 或 [Usenet](sonarr-radarr.md) 的下载客户端。[将 DMM 添加为索引器](../../dmm/sonarr-radarr-indexer.md)或[关注列表](import-lists.md)。
- **zurg 搜索。** [让 zurg 为你在 Sonarr 和 Radarr 中追踪的剧集和电影查找资源](sonarr-radarr-fetch.md)。
- [设置 Whisparr](whisparr.md)
- [排查 Sonarr 导入卡住的问题](../../guides/sonarr-stuck-importing.md)

## 关注观看列表和请求 {#follow-watchlists-and-requests}

- [获取你的 DMM Wanted 列表](dmm-wanted.md)
- [连接你的 Plex 观看列表](plex-watchlist.md)
- [为观看列表和 Seerr 使用你自己的 索引器](acquisition.md)，或者[把 Seerr 请求发送到 DMM](../../dmm/seerr.md)

## 整理文件和字幕 {#organize-files-and-subtitles}

- [在 `__magic__` 中整理文件](magic.md)
- [重命名发布或文件](renaming.md)
- [导出和导入本地库](local-libraries.md)
- [使用 Bazarr 添加字幕](subtitles.md)
