# 指南 {#guides}

按项目分类的所有指南。

## 概述 {#general}

- [选择你的设置](choose-your-setup.md)：路线图，以及什么时候用 DMM、zurg、rex、Kodi、Stremio、Nuvio 或 Jellyfin/Emby 插件
- [每个组件的作用](glossary.md)：DMM、zurg 和 rex 的每个组件，以及指南里用到的词，每个都一行说明
- ["Torrent is being downloaded to debrid"](torrent-being-downloaded-to-debrid.md)：Stremio 里那个绿色画面是什么意思，该怎么办
- [你的 Real-Debrid API token](real-debrid-api-token.md)：在哪里获取、DMM 和 zurg 在哪里填入，以及 `bad_token` 等错误是什么意思
- [Usenet 新手入门](usenet-for-beginners.md)：provider、indexer 和 NZB，需要买什么，以及 zurg 和 DMM 怎么配合
- [在 Plex 中使用 Real-Debrid 库](real-debrid-plex.md)：各系统下 Plex Media Server 中 zurg 的 `movies` 和 `shows` 文件夹，以及常见问题
- [把 Real-Debrid 挂载为硬盘](../zurg/guides/mount-real-debrid.md)：使用 zurg 的公开版本免费，适用于 Linux、Windows 和 Docker
- [在 Jellyfin 中使用 TorBox](../zurg/guides/torbox-jellyfin.md)：使用 zurg 的文件夹，或使用 TB zurg 插件
- [在 Plex 中串流 Usenet](../zurg/guides/usenet-plex.md)：Plex 播放时，zurg 从你的 provider 逐个读取每个发布内容
- [在电视上用 Plex 播放 debrid 库](../rex/debrid-plex-tv.md)：使用 rex，不需要 Plex 服务器保存文件
- [给 Sonarr 和 Radarr 用的 Indexer](../dmm/sonarr-radarr-indexer.md)：DMM 的 Torznab 和 Newznab 订阅源，以 zurg 作为下载客户端
- [获取 zurg 和 rex 的帮助](remote-help.md)：在哪里提问、需要提供什么信息，以及赞助者的远程帮助
- [赞助能得到什么](sponsorship.md)：每项福利以及在哪里设置，或在请求板上如何获得 DMM 的相关福利

## DMM

- [DMM 是什么，以及如何使用](../dmm/index.md)：登录、搜索、资源上的按钮以及你的库
- [在 Stremio 中使用 DMM](../dmm/stremio.md)：通过 DMM Cast 插件在 Stremio 中观看，以及出问题时该怎么办
- [将 DMM Cast 与 Debridio 一起使用](debridio-to-dmm-cast.md)：在保留发现类插件的同时，在 Stremio 中选择特定资源
- [哈希列表](../dmm/hashlists.md)：查找共享列表，将其添加到你的 debrid 库，以及分享你自己的列表
- [DMM 中的 TorBox](../dmm/torbox.md)：登录，各套餐的功能，Instant TB，Cast，以及将 Usenet 资源发送到 TorBox Pro
- [Safari 中的 DMM 按钮](../dmm/safari.md)：在 Mac、iPhone 和 iPad 上以用户脚本方式使用浏览器扩展
- [通过 DMM 使用 Seerr](../dmm/seerr.md)
- [用于 Sonarr 和 Radarr 的索引器](../dmm/sonarr-radarr-indexer.md)：DMM 的 Torznab 和 Newznab 订阅源
- [DMM Wanted 列表](../zurg/guides/dmm-wanted.md)：zurg 会获取你点击 **Want** 的内容

## zurg

- [在 Unraid 上挂载 Real-Debrid](../zurg/setup/unraid.md)，使用公共 zurg 模板和只读媒体容器挂载
- [将 Real-Debrid 挂载为驱动器](../zurg/guides/mount-real-debrid.md)
- [TorBox 与 Jellyfin](../zurg/guides/torbox-jellyfin.md)
- [在 Plex 中串流 Usenet](../zurg/guides/usenet-plex.md)
- [Usenet](../zurg/guides/usenet.md)
- [Sonarr 与 Radarr 用于 Usenet](../zurg/guides/sonarr-radarr.md)
- [Sonarr 与 Radarr 用于种子](../zurg/guides/sonarr-radarr-torrents.md)
- [Sonarr 与 Radarr 中的列表](../zurg/guides/import-lists.md)
- [zurg 为 Sonarr 与 Radarr 搜索](../zurg/guides/sonarr-radarr-fetch.md)
- [使用 Bazarr 添加字幕](../zurg/guides/subtitles.md)
- [Whisparr](../zurg/guides/whisparr.md)
- [\_\_magic\_\_](../zurg/guides/magic.md)
- [重命名](../zurg/guides/renaming.md)
- [Plex](../zurg/guides/plex.md)
- [一个 Docker Compose 文件](../zurg/guides/docker-compose.md)：在一台 Linux 机器上运行 zurg、Plex Media Server 和 rex
- [Jellyfin](../zurg/guides/jellyfin.md)
- [Jellyfin 与 Emby 扫描报告](../zurg/guides/library-scan-report.md)
- [Stremio 插件](../zurg/guides/stremio.md)
- [Watchlist 与 Seerr](../zurg/guides/acquisition.md)
- [Plex 观看列表](../zurg/guides/plex-watchlist.md)
- [DMM Wanted 列表](../zurg/guides/dmm-wanted.md)
- [本地媒体库](../zurg/guides/local-libraries.md)
- [Android 与 Google TV](../zurg/guides/android.md)
- [从其他工具迁移](../zurg/migrate/index.md)

## rex

- [rex 常见问题](../rex/faq.md)：安装前看这里
- [在自己的应用里使用 rex](../rex/any-source.md)
- [在你的 Stremio 插件中使用 rex](../rex/stremio.md)
- [配合 zurg 使用 rex](../rex/with-zurg.md)
- [在电视上的 Plex 里看 Debrid 库](../rex/debrid-plex-tv.md)：没有存放文件的 Plex 服务器，也能用 rex
- [rex 安卓版](../rex/android.md)：免费。赞助者可以使用 [zurg+rex](../zurg/guides/android.md)，即在手机上运行 Plex 服务器，还能把你的 debrid 和 Usenet 库连接到 rex
- [用 rex 看直播电视](../rex/live-tv.md)
- [用 rex 听音乐](../rex/music.md)
- [从 Plex 迁移到 rex](../rex/from-plex.md)
- [与家人和朋友分享 rex](../rex/sharing.md)
- [开发 rex 插件](../rex/addons.md)
  - [教程：家庭视频插件](../rex/addon-home-videos.md)
  - [教程：音乐插件](../rex/addon-music.md)
  - [教程：IPTV 插件](../rex/addon-iptv.md)
  - [你的插件还能做更多](../rex/addon-more.md)
- [导入你的观看记录](../rex/import-watched.md)
- [在 rex 中使用 Kometa](../rex/kometa.md)
- [应用从你的服务商下载](../rex/direct-download.md)
