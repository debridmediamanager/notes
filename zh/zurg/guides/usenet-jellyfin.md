# 如何在 Jellyfin 中流式播放 Usenet 内容而不下载整个发布? {#how-do-i-stream-usenet-in-jellyfin-without-downloading-the-whole-release}

如果你只在 Jellyfin 里看片,**NZB zurg** 插件会读取一个 NZB 文件夹,把电影和剧集添加到 Jellyfin 里。有人点击播放时,服务器会获取播放器需要的那部分视频。插件会把解码后的文章缓存在内存中。你不需要挂载网盘,也不需要单独的下载器。

如果你还想让 Plex、Infuse 或 arr 类应用也使用这个库,请[让 zurg 与 Jellyfin 同时运行](#share-the-library-with-other-apps)。这两种方案都需要[赞助者权限](../../guides/sponsorship.md)、一个新闻服务商和 NZB 文件。NZB 文件告诉服务器去哪里找文章,它本身不包含任何视频。

## 用 Jellyfin 插件试试一个 NZB {#try-one-nzb-with-the-jellyfin-plugin}

请先从一个你有权流媒体播放的视频开始。选择普通视频，或未压缩、未加密的归档。此插件会跳过压缩或加密的归档成员，也无法用 PAR2 修复缺失的文章。

1. 将 NZB 放在 Jellyfin 可以读取的文件夹中。如果使用 Docker，请在插件中填写 **Jellyfin 容器内部**的路径。例如，如果你把主机文件夹映射到了 `/nzbs`，就在插件中填写 `/nzbs`。
2. 在 [DMM 的 Jellyfin 页面](https://debridmediamanager.com/jellyfin)上，复制 **Repository URL**。其中包含你的 DMM API 密钥，请不要把它放进截图或求助帖中。
3. 在 Jellyfin 12 中打开 **Dashboard → Plugins → Manage Repositories → New Repository**。将其命名为 `zurg for Jellyfin`，粘贴 URL 并保存。在 **Available** 下安装 **NZB zurg**，然后重启 Jellyfin。
4. 打开 **Dashboard → Plugins → NZB zurg**。填写你服务商提供的新闻服务器地址、端口、TLS 设置、用户名和密码。请为同一账号下的其他客户端保留足够的连接数。
5. 将 **NZB directory** 设为第 1 步中的文件夹。将 **Server URL** 设为你的播放器访问 Jellyfin 所用的地址。在电视上，`localhost` 指向的是电视本身。保存设置。
6. 在 **Dashboard → Scheduled Tasks** 中运行 **Sync Usenet library**。在默认的媒体库名称 **Usenet Movies** 或 **Usenet Shows** 下查找你的影片。打开它，点击播放并向前拖动进度条。

请将 NZB 保留在该文件夹中。默认情况下，当某个 NZB 从文件夹中消失时，插件会将对应条目从媒体库中移除。如果想立即加载另一个 NZB，请再次运行该任务。自动同步每六小时运行一次。

## 与其他应用共享媒体库 {#share-the-library-with-other-apps}

使用 [zurg 的 Usenet 设置](usenet.md),如果多个应用需要同一批文件,或者需要修复压缩包,就用这种方式。给 zurg 填入你的新闻服务器设置,然后把 NZB 直接放进它的 `nzbs` 文件夹。等发布内容出现在挂载的 `movies` 或 `shows` 文件夹里后,把这个文件夹添加到对应的 Jellyfin 媒体库。在 Docker 中,确保 Jellyfin 能看到这个挂载点。添加大型收藏之前,先查看 [Jellyfin 的扫描设置](jellyfin.md)。

每个收藏只选一种路径,避免两个媒体库显示同一部电影。无论哪种路径,播放时 Jellyfin 和提供视频的服务都必须保持可用。Jellyfin 仍可能占用磁盘空间存放海报和转码文件。

## 什么时候应该把 NZB 发送到 Real-Debrid? {#when-should-i-send-an-nzb-to-real-debrid}

如果你已经在用 Real-Debrid 库观看内容，并且想把某个版本放进库里，可以使用 [DMM 的 Transfers 页面](https://debridmediamanager.com/transfers)上传你的 NZB。等传输完成后，再去那个库里查找结果。如果你需要一份可以离线播放的完整副本，请使用普通的下载工具，并让 Jellyfin 指向下载完成的文件。

[Usenet 新手指南](../../guides/usenet-for-beginners.md)解释了新闻服务商（news provider）和索引站（indexer）之间的区别。
