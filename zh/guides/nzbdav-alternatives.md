# 我在 Plex 上应该用哪个 NZBDav 替代方案? {#which-nzbdav-alternative-should-i-use-for-plex}

**如果你的长时间高码率串流已经能正常播放，就保留 NZBDav。** 在我们十一月的测试中，它的持续读取速率最高，并且通过了全部八项文件处理检查。如果你最头疼的是快进，可以在它旁边试试 AltMount。如果你想用一个文件夹同时管理 Usenet 和 debrid 库，可以看看 [zurg with Plex](../zurg/guides/usenet-plex.md)。它的赞助版本打开新文件很快，但在长时间读取时读取速率下降得更深。

## 我们测得的结果 {#what-we-measured}

以下是参加[第 14 轮公开基准测试](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/6a8b5af173712dbb226dadcde8b54b01c27080a1/docs/round14.md)的六个应用中的四个。zurg 由我们开发。2026 年 11 月 1 日和 2 日，我们在同一台四核主机上使用十个新闻服务器连接分别运行了每个应用。

| 应用 | 导入后第一个 MiB | 拖动后第一个字节 | 持续读取 | 慢速秒数 |
|---|---:|---:|---:|---:|
| [NZBDav](https://github.com/nzbdav-dev/nzbdav) | 197.1 ms | 219 ms | 60.58 MB/s | 43.76 MB/s |
| [AltMount](https://github.com/javi11/altmount) | 24.3 ms | 175 ms | 57.37 MB/s | 39.72 MB/s |
| [InfiniDysk](https://github.com/infinidysk/infinidysk) | 155.3 ms | 574 ms | 57.73 MB/s | 44.10 MB/s |
| [zurg](../zurg/index.md) | 2.5 ms | 517 ms | 47.78 MB/s | 6.33 MB/s |

阅读前两列时，把它们理解为等待时间。数值越低越好。后两列显示应用提供数据的速度，数值越高越好。

- **First read** 从导入之后开始计时。服务器在导入期间可能已经预先读取了文件开头。Plex 在播放前仍可能花时间探测文件或启动转码。
- **Seek** 衡量的是跳转到此前未读取过的数据时的耗时。每个目标只有 6 到 11 次跳转,因此应把 175 和 219 ms 视为接近。
- **Sustained read** 是五个可播放条目的中位数。前三个速度都在重复测试之间 9.1% 的波动范围之内。
- **Slow seconds** 是每秒读取速率的第五百分位数,并汇总了这些条目的结果。作为参考,80 Mb/s 的码流大约需要 10 MB/s。缓冲区可以撑过短暂的速度下降。

经过测试的 zurg 版本在缺少压缩卷时返回了零值。后来的版本在单独的检查中拒绝了这个不完整的卷集。表格保留了原始测量数据。测试版本和各次运行的详细情况请参见[原始结果](https://github.com/debridmediamanager/usenet-streaming-benchmark/tree/6a8b5af173712dbb226dadcde8b54b01c27080a1/results/round14)。

## 切换前先对比一部影片 {#compare-one-title-before-switching}

使用你有权播放的文件。保留现有的媒体库。两次测试都使用相同的新闻账户、连接数限制、文件、播放器、画质和字幕设置。每次只运行一个服务器,避免它们争抢连接。

1. 单独计时导入过程。然后测量从按下 Play到看到第一帧画面的时间。
2. 跳转到一个未观看的片段,计时需要多久才能重新看到视频。
3. 播放一段对性能要求高的片段,持续几分钟。记录出现的任何缓冲,以及 Plex 是否在转码。
4. 用第二个文件重复上述测试。即使下一个文件能正常播放,也要在笔记中保留导入失败或片段缺失的记录。

如果问题只出现在某一条字幕轨道上,或只在转码时出现,那么在修改 Usenet 读取器之前,先测试播放器和服务器设置。表格中的数据只反映读取器本身的表现。
