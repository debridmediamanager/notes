# 在不丢失 Plex 库的情况下从 plex_debrid 迁移 {#moving-from-plex_debrid-without-losing-your-plex-library}

如果你想保留 **Plex Media Server**,可以再新建一个媒体库,指向 zurg 的挂载文件夹。在新库能正常播放和拖动进度之前,请保留原来的媒体库。你可以先试试[免费的 Real-Debrid 版本](../zurg/guides/mount-real-debrid.md)。

原版 [plex_debrid 仓库](https://github.com/itsToggle/plex_debrid)已于 2024 年 5 月归档。切换之前,请先确认它目前为你完成了哪些工作。

| 你现在的做法 | 接手的工具 |
|---|---|
| Plex 扫描的一个驱动器 | zurg 提供你的服务商媒体库,rclone 将其挂载给 Plex。 |
| 来自 Plex Watchlist 的请求 | [Watchlist 获取](../zurg/guides/plex-watchlist.md)是一套单独的配置。只挂载文件夹并不会自动获取你请求的影片。 |
| 来自 Sonarr 或 Radarr 的请求 | [DMM 负责查找资源,zurg 负责抓取](../dmm/sonarr-radarr-indexer.md)。这条路线需要赞助。 |
| 不需要挂载驱动器的 Plex 客户端 | [在 Plex 旁边试用 rex](../rex/from-plex.md)。它从兼容的来源读取媒体库,你的旧服务器仍可处理本地文件。 |

## 测试第二个库 {#test-a-second-library}

1. **记录旧路径。** 保存你现有的配置,记下一部现在能正常播放的电影,包括它的文件路径和一个播放到中间的时间点。保持旧硬盘连接。迁移期间请关闭[自动清空回收站](https://support.plex.tv/articles/200289326-emptying-library-trash/)。
2. **选择一个不同的挂载点。** 按照[将 Real-Debrid 挂载为硬盘](../zurg/guides/mount-real-debrid.md)操作。如果示例路径或端口已被其他服务占用,请先解决冲突。确认所选电影位于新的 `movies` 文件夹中。如果使用 Docker,请从 Plex 容器内部查看。
3. **创建一个临时电影库。** 按照[添加库](real-debrid-plex.md#3-add-the-folders-in-plex)的步骤,新建一个名为 `zurg test` 的库,并且只指向新的 movies 文件夹。不要修改你正在使用的正式库的路径。
4. **从新库中打开这部电影。** 通过左侧库列表进入,避免综合搜索结果把你带回旧副本。开始播放,跳到中间,检查结尾附近的一个场景。然后再重新播放旧副本。
5. **切换前进行对比。** 如果你也保留剧集,请至少检查一部多集的剧集。查找缺失的条目、错误的匹配以及无法播放的音轨。如果任何一项检查不通过,请继续使用旧库。

如果你同时使用自动化来处理请求,请为每个观看列表只选择一个工具来处理。在测试新的请求之前,先暂停旧的自动化。在验证新路径之前,请让旧的挂载保持独立运行。

## 如果需要回退 {#if-you-need-to-go-back}

选择原来的库。如果你改动过请求处理器,先暂停新的,再恢复旧的。媒体和服务商账户保持不动。第二个 Plex 库有自己的条目,所以在删除任何东西之前,先检查匹配结果和观看状态。

## 我们验证过的内容 {#what-we-verified}

2026年12月12日，Plex Media Server 1.43.6.11212 把同一部生成的电影索引到了两个库中，两个库分别使用独立的只读文件夹。两个路径在开头、中间和结尾返回的都是预期的 65,536 字节。这说明了并排库的方法是可行的。但它并不能测试你的提供商、观看列表（watchlist）自动化或观看历史。
