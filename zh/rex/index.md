# rex

[rex](https://rex.debridmediamanager.com/zh/) 是一个面向官方 Plex 应用的媒体服务器，它本身不保存任何文件。数据源告诉它你的库里有什么，并提供每个文件的访问方式。你按下播放时，rex 才会把该文件串流出来。rex 对个人使用免费。它的[源代码](https://github.com/debridmediamanager/rex)以 PolyForm Noncommercial 许可证公开。它可以在 Linux、macOS 和 Windows 上运行，也可以作为 Linux Docker 镜像 `ghcr.io/debridmediamanager/rex:nightly` 运行（[配合你自己的应用](any-source.md#run-rex-in-docker)，[配合 zurg](with-zurg.md#run-rex-in-docker)）。

- [rex 安卓版](android.md) 让 rex 及其插件直接在手机、平板或电视盒子上运行，无需电脑。它是免费的。对于赞助者，[zurg+rex](../zurg/guides/android.md) 可以在你的手机上运行 Plex 服务器，同时还能把你的 debrid 和 Usenet 库接入 rex
- [rex 常见问题](faq.md) 介绍安装前需要了解的事项
- [使用你自己的应用搭配 rex](any-source.md) 设置一个通过 HTTP 提供文件并支持 rex feed API 的数据源
- [在 Stremio 插件中使用 rex](stremio.md) 通过 rex-stremio 为 rex 填充内容。它免费，无需赞助
- [rex 与 zurg](with-zurg.md) 通过 zurg 从 debrid 账户或 Usenet 为 rex 填充内容
- [电视上的 Plex 中的 debrid 库](debrid-plex-tv.md) 介绍 rex 如何在每个 Plex 应用中显示 debrid 库，而无需 Plex 服务器保存文件
- [用 rex 观看直播电视](live-tv.md) 通过 rex-live-sports 添加直播频道和节目指南
- [用 rex 播放音乐](music.md) 为 Plexamp 和受支持的 Plex 应用添加音乐库
- [从 Plex 迁移到 rex](from-plex.md) 介绍如何与 Plex 并行运行 rex，或用 rex 取代 Plex
- [与家人和朋友分享 rex](sharing.md) 邀请与你一起观看的人
- [构建 rex 插件](addons.md) 将家庭视频、录像或 Stremio 目录引入 rex
- [Addon tutorials](addon-home-videos.md) 用一个 Python 文件构建完整的家庭视频、音乐或 IPTV 插件
- [更多来自你的插件](addon-more.md) 添加字幕、附加内容、章节、合集、播放列表等功能
- [带上你的观看历史](import-watched.md) 从 Plex 复制观看状态、评分和续播位置
- [用 rex 配合 Kometa](kometa.md) 在 rex 库上构建合集和海报徽章
- [应用从你的提供商下载](direct-download.md) 让 Plex 应用直接从数据源链接下载，因此 rex 所在的机器不承载任何电影文件
