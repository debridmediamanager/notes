# rex

[rex](https://rex.debridmediamanager.com/zh/) 是一个面向官方 Plex 应用的媒体服务器。源（source）告诉 rex 你的库里有什么，你点播放时它再把文件提供出来。rex 供个人免费使用。它的[源代码](https://github.com/debridmediamanager/rex)以 PolyForm Noncommercial 许可证公开。

安装前请先[阅读常见问题](faq.md)，或者看看[在电视上的 Plex 应用里 debrid 库是什么样子](debrid-plex-tv.md)。

## 选择来源 {#sources}

rex 可在 Linux、macOS 和 Windows 上运行。请根据为你的媒体库提供内容的来源,选择对应的指南。

- [社区插件](community-addons.md) 可接入 IPTV 频道、本地文件和网络视频。
- [你自己的应用](any-source.md) 通过 feed API 发送媒体库信息,并通过 HTTP 提供文件。
- [Stremio 插件](stremio.md) 通过 rex-stremio 提供目录和流媒体源。
- [zurg](with-zurg.md) 提供 debrid 或 Usenet 媒体库。

在 Linux 上运行 Docker?[你自己的应用](any-source.md#run-rex-in-docker) 和 [zurg](with-zurg.md#run-rex-in-docker) 指南都附有 Compose 示例。

## 在 Android 上运行 rex {#run-rex-on-android}

- [rex 安卓版](android.md) 可以在手机、平板或电视盒子上运行 rex 及其插件。
- [zurg+rex 用于 Android 和 Google TV](../zurg/guides/android.md) 为赞助者连接 debrid 和 Usenet 媒体库。

## 移动或扩展你的媒体库 {#move-or-expand-your-library}

- [从 Plex 迁移到 rex](from-plex.md)，并[导入观看历史](import-watched.md)
- [添加直播电视和频道指南](live-tv.md)
- [为 Plexamp 和 Plex 应用添加音乐](music.md)
- [使用 Kometa 创建合集和海报徽章](kometa.md)

## 分享和播放 {#share-and-play}

- [与家人和朋友分享 rex](sharing.md)
- [让应用直接从你的服务商下载](direct-download.md)

## 构建插件 {#build-an-addon}

[了解 rex 插件的工作原理](addons.md),然后用 Python 编写一个插件。

- [家庭视频教程](addon-home-videos.md)
- [音乐教程](addon-music.md)
- [IPTV 教程](addon-iptv.md)

[为你的插件添加字幕、附加内容、章节、合集和播放列表](addon-more.md)。
