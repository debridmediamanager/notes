# 对比 zurg、Decypharr、NzbDav、AltMount 和 Warpbox {#comparing-zurg-decypharr-nzbdav-altmount-and-warpbox}

## 文件停止播放时会发生什么？ {#what-happens-when-a-file-stops-playing}

一个 torrent 在 Real-Debrid 账户里仍然可能存在，即使它的文件链接已经失效。zurg 会先检查一个样本链接，然后才把文件标记为可播放。它的修复工作进程可以重新添加一个发布版本。当启用了修复功能，并且持有某个 torrent 的所有账户都无法恢复它时，zurg 会把它的 hash 提供给其他已配置的账户，如果其中有账户已经缓存了它，zurg 就保留一份副本。永久失败也会让 zurg 的 Plex 回收站清理任务有理由直接删除缺失的媒体库条目，无需等待通常的宽限期。[Real-Debrid 指南](providers/realdebrid.md) · [修复与跨账户恢复](internals/architecture.md#repair) · [Plex 回收站清理](internals/plex-trash-sweep.md)

Real-Debrid 添加请求可能因为两种不同的原因返回 `451 infringing_file`。zurg 会把发布名称与服务商已知的文件名规则进行比对。如果名称匹配，它的 qBittorrent 端点可以立即拒绝这次抓取，这样 Sonarr 或 Radarr 就可以尝试另一个发布版本。另外，账户上短时间内大量的添加请求也可能对一个正常的名称返回同样的响应。这种情况下，zurg 会等待一段时间再重试。[Real-Debrid 限制](providers/realdebrid.md#limits-worth-knowing)

| 服务器 | 适用场景 |
|---|---|
| zurg nightly | 将来自 debrid 账户和 Usenet 的文件一起挂载。torrent 抓取使用兼容 qBittorrent 的端点，NZB 使用兼容 SABnzbd 的端点。[服务商指南](index.md#providers) |
| Decypharr | 通过兼容 qBittorrent 和 SABnzbd 的 API 在一个网关中管理 debrid 和 Usenet，供各个 arr 使用。它的挂载为 torrent 和 NZB 任务提供独立的目录。[Decypharr](https://github.com/sirrobot01/decypharr) · [挂载布局](migrate/decypharr.md) |
| NzbDav | 通过 WebDAV 浏览 NZB，并通过兼容 SABnzbd 的 API 提交。它的健康检查可以在新闻服务商删除内容时触发替换。[NzbDav](https://github.com/nzbdav-dev/nzbdav) · [挂载布局](migrate/nzbdav.md) |
| AltMount | 将 Usenet 媒体库挂载为虚拟文件系统。如果你已经用它处理季包或已存储的 RAR 文件，请在下表中比较它在这些压缩包类型上的性能。[AltMount](https://github.com/kipsilabs/altmount) · [挂载布局](migrate/altmount.md) |
| Warpbox | 通过 WebDAV 提供 TorBox 媒体库。当扫描打开大量文件时，它会缓存下载链接并将 API 请求排队。[Warpbox](https://github.com/mainlink0435/warpbox) |

对于 TorBox 账户，zurg 还会为 API 请求设定预算，并把每个 CDN 主机的多余连接排队。这些限制针对的是不同的操作。链接解析时返回 `429`，可能需要等待账户的冷却时间。[TorBox 限制](providers/torbox.md#limits-worth-knowing)

## Usenet 读取性能 {#usenet-read-performance}

DMM 第 11 轮测试了 2026 年 9 月 7–8 日的构建版本,在四个专用核心上运行,每个目标使用十个 NNTP 连接。冷打开测量的是读取第一个兆字节 所需的时间。下表为被大多数目标使用的五个条目的已发布中位数。Decypharr 只服务了四个。该表列出了本次比较中在第 11 轮运行的四个服务器。报告还包括 InfiniDysk 和一个直接的 NNTP 读取器。Warpbox 未包含在此次测试中。[第 11 轮方法、构建与结果](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md)

| 9 月构建版本 | 顺序读取 (MB/s) | 冷打开 (s) | 已存储 RAR 读取 (MB/s) |
|---|---:|---:|---:|
| zurg `c88ae981` | 99.18 | 0.125 | 15.09 |
| NzbDav(测试时称为 NZBDav-og)`0c7d8e21` | 74.00 | 0.352 | 9.87 |
| AltMount `b9213522` | 51.41 | 0.296 | 51.41 |
| Decypharr `0dd1cbbd` | 3.49 | 2.127 | 4.12 |

zurg 的顺序读取速率中位数最高,冷打开时间中位数最短。AltMount 在已存储 RAR 上最快。对于损坏文件条目,测试工具在每次挂载时都会重新读取一个已在缓存中的健康文件。这次预热读取计入了已发布的中位数。若要比较与你的库相似的工作负载,请参考各个发布资源对应的行。[更正与原始结果](https://github.com/debridmediamanager/usenet-streaming-benchmark/blob/c5b91d77b1228ca429231480b0b7c836625e2a7e/docs/round11.md#corrections-after-the-fact)

## 公共 zurg 还是赞助者 nightly 版？ {#public-zurg-or-sponsor-nightly}

公开的 v1.0.1 版本继续支持 zurg 的 Real-Debrid 挂载和修复功能。如果你需要其他 debrid 服务商、直连 Usenet，或者上文提到的 qBittorrent 和 SABnzbd 接口，请选择 sponsor nightly 版本。对于有密码保护的 NZB，nightly 版本可以串流 RAR5 加密压缩包中未压缩的文件，包括加密了文件头的压缩包，前提是 NZB 中包含密码。它也支持带加密文件头的未压缩 7z 分卷。对于 RAR4 加密以及只加密内容、不加密文件头的 7z 分卷，它会拒绝处理。[公开 v1.0.1 版本发布说明](https://github.com/debridmediamanager/zurg-public/releases/tag/v1.0.1) · [Usenet 指南](guides/usenet.md)
