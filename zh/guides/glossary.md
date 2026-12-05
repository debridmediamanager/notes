# 各部分的作用 {#what-each-piece-does}

名字本身看不出各自的用途，所以这里每个都用一句话说明。没有标注 **For sponsors** 的都是免费的。要找出你需要哪些，请看 [选择你的配置](choose-your-setup.md)。

## 三个项目 {#the-three-projects}

| 名称 | 功能 |
|---|---|
| [DMM](https://debridmediamanager.com)（Debrid Media Manager） | 一个用来查找资源并将其添加到你的 debrid 账户的网站。它也会搜索 Usenet 和 Easynews |
| [zurg](../zurg/index.md) | 将所有 debrid 账户和 Usenet 合并为一个媒体库。Plex、Jellyfin 和 Emby 以文件夹的方式读取它，Infuse 和 Kodi 通过 WebDAV 读取，rex 则直接获取。当前版本仅面向赞助者提供 |
| [rex](../rex/index.md) | 一个供 Plex 应用使用的媒体服务器，本身不存储任何文件。由 zurg 或插件告诉它有哪些内容。个人使用免费 |

## 直接从 DMM 观看 {#watching-straight-from-dmm}

不需要服务器就能用这些工具。

| Name | What it does |
|---|---|
| [DMM Cast](https://debridmediamanager.com/stremio) | 一个 Stremio 插件,可以播放你 debrid 或 Easynews 账户里的资源。它在 Nuvio 中也能用 |
| [DMM Kodi addon](https://debridmediamanager.com/kodi) | 在 Kodi 里浏览、搜索并播放你 debrid 或 Easynews 账户中的内容 |
| [DMM Mobile](https://debridmediamanager.com/mobile) | DMM 的应用:在 Android 手机、平板或电视上播放你 debrid 账户里的电影和剧集,iPhone 或 iPad 则通过 AltStore 或 SideStore 播放 |
| [DMM Watch](../dmm/index.md#what-the-buttons-on-a-release-mean) | DMM 上的一个按钮,可以在你自己的播放器里打开文件,比如 VLC 或 Infuse |

## 为 rex 提供内容 {#feeding-rex}

| Name | What it does |
|---|---|
| [rex-stremio](../rex/stremio.md) | 把你的 Stremio 插件变成 rex 媒体库，这样就能在 Plex 应用里播放 |
| [rex addons](../rex/addons.md) | 为 rex 提供播放内容的小程序：家庭视频、音乐、IPTV，或者你自己写的任何内容 |
| [rex-live-sports](../rex/live-tv.md) | 一个 rex 插件，把体育直播频道和节目指南放进 Plex 应用的 Live TV 里 |
| [rex-direct](../rex/any-source.md#rex-direct) | 为你的 rex 提供专属的安全地址，这样 Plex 应用在外面也能连上它 |
| [rex 安卓版](../rex/android.md) | 在 Android 手机或电视盒子上运行 rex 及其插件，不需要电脑 |
| [zurg+rex for Android](../zurg/guides/android.md) | 在手机上运行 Plex 服务器：zurg 和 rex 同时跑在一台 Android 设备上，连接你的 debrid 和 Usenet 媒体库。仅限赞助者 |

## 在 Jellyfin 和 Emby 中使用 {#inside-jellyfin-and-emby}

| 名称 | 功能 |
|---|---|
| [Debrid 插件](https://debridmediamanager.com/jellyfin)（RD zurg、AD zurg、TB zurg、PM zurg、OC zurg、DL zurg） | 每个 debrid 服务商一个插件：Real-Debrid、AllDebrid、TorBox、Premiumize、Offcloud 和 Debrid-Link。无需 zurg 应用或挂载，你的 debrid 库就能直接显示在 Jellyfin 或 [Emby](https://debridmediamanager.com/emby) 里。仅限赞助者 |
| [NZB zurg](https://debridmediamanager.com/jellyfin) | 一个 Jellyfin 插件，通过你自己的 Usenet 账户串流 NZB。仅限赞助者 |

## 为你自动添加影片 {#adding-titles-for-you}

| 名称 | 作用 |
|---|---|
| [Acquisition](../zurg/guides/acquisition.md) | zurg 的获取器：它会从你的 Plex 观看列表、Wanted 列表或 Seerr 中取得片名，通过 DMM 的 Torznab 和 Newznab 找到资源，并一直跟踪直到每一项都到位。赞助者专享 |
| [Wanted](../zurg/guides/dmm-wanted.md) | 在 DMM 上按下 **Want**，你的 zurg 就会去获取，包括新播出的剧集。赞助者专享 |
| [通过 DMM 使用 Seerr](../dmm/seerr.md) | 家人在 Seerr 中提交的请求会进入你的 Wanted 列表。赞助者专享 |
| [Torznab](https://debridmediamanager.com/torznab) 和 [Newznab](https://debridmediamanager.com/newznab) | 把 DMM 作为 Sonarr、Radarr 和 Prowlarr 的索引器。赞助者专享 |
| zurg 作为下载客户端 | zurg 会对 Sonarr 和 Radarr 假扮成 qBittorrent（用于[种子](../zurg/guides/sonarr-radarr-torrents.md)）和 SABnzbd（用于 [Usenet](../zurg/guides/sonarr-radarr.md)），所以你两个都不用运行。赞助者专享 |
| [zurg 的 Stremio 插件](../zurg/guides/stremio.md) | 你在 Stremio 中点击播放时搜索 Usenet，并通过 zurg 串流播放。赞助者专享 |
| [`__magic__`](../zurg/guides/magic.md) | 你自己整理的 zurg 文件夹，或者让 Sonarr 和 Radarr 来整理。赞助者专享 |

## DMM 的其他功能 {#the-rest-of-dmm}

| 名称 | 功能 |
|---|---|
| [Usenet 标签页](usenet-for-beginners.md#where-dmm-fits) | 把 Usenet 资源发送到你的 Real-Debrid 库，无需 Usenet 账号。赞助者优先，并享有更大的每日额度 |
| [TB → RD](../dmm/torbox.md#can-i-use-torbox-and-real-debrid-together) | 在你的 TorBox 有、但 Real-Debrid 没有的资源上显示的按钮：点击后会把该资源从 TorBox 发送到 Real-Debrid。需要同时登录两边才能看到 |
| [请求板](https://debridmediamanager.com/requests) | 请求 Real-Debrid 没有的资源。另一位 DMM 用户会把它移入你的库。完成 10 个请求即可获得 7 天的 DMM 赞助者特权 |
| [资源列表](https://debridmediamanager.com/hashlists) | 分享一份资源列表，让其他人添加到他们自己的账号中 |
| 浏览器扩展 | 在电影和剧集网站上以及磁力链接旁边添加 DMM 按钮。支持 [Chrome](https://chromewebstore.google.com/detail/Debrid%20Media%20Manager/oeojlegjfhgefhnbjdnaebgdfkbipghm)、[Firefox](https://addons.mozilla.org/en-US/firefox/addon/debrid-media-manager/) 和 [Safari](../dmm/safari.md) |
| [gatekeeper](https://gatekeeper.debridmediamanager.com) | 赞助网站。在那里赞助，关联你的 Patreon 或 GitHub Sponsors 支持，然后获取你的 DMM API 密钥。[赞助能带来什么](sponsorship.md) |

## 指南中会看到的术语 {#words-youll-see-in-the-guides}

| 词语 | 含义 |
|---|---|
| Release | 某人发布的电影、剧集或整季的一个版本。一个标题通常会有很多个不同画质的版本 |
| Debrid provider | 一种收费服务，会替你下载种子并让你在线播放：Real-Debrid、AllDebrid、TorBox、Premiumize、Offcloud、Debrid-Link |
| Cached | 服务商已经有这个 release，所以能马上播放 |
| Usenet | 另一个获取 release 的渠道。可以用你自己的 Usenet 账号，让 TorBox Pro 或 Easynews 来处理，或者让 DMM 把结果发送到 Real-Debrid |
| Easynews | 一种收费的 Usenet 服务，自带搜索功能，可以直接通过网页播放文件 |
| NZB | 一个很小的文件，记录了 Usenet release 的位置，作用类似于种子文件之于 torrent |
| News server | 存放 Usenet 帖子的服务器。Usenet 服务商会卖给你一个登录账号，zurg 会从这里读取 release |
| Indexer | 用来搜索 release 的网站。Sonarr 和 Radarr 靠它来找资源 |
| Sonarr, Radarr and Prowlarr | 帮你自动获取影视资源的应用：Sonarr 负责剧集，Radarr 负责电影。Prowlarr 把它们的 indexer 集中管理在一处 |
| Seerr | 供家人和朋友使用的求片网站。Overseerr 和 Jellyseerr 的工作方式相同 |
| Stremio, Nuvio and Kodi | 媒体播放器应用。Addon 为它们提供可播放的内容。Nuvio 支持 Stremio 的 addon |
| DMM API key | 来自 gatekeeper 的赞助者密钥。在指南要求的地方粘贴进去，并像保护密码一样保密 |
| Nightly | zurg 或 rex 的最新构建版本，每晚生成。zurg 的 nightly 版本仅供赞助者使用 |
| WebDAV | 一种通过网络共享文件的方式。Infuse、Kodi 以及很多电视播放器都可以打开它 |
| Mount | 让 zurg 的文件夹看起来像一个本地磁盘，这样 Plex、Jellyfin 或 Emby 就能扫描它 |
| rclone | zurg 用来创建挂载的工具。zurg 的安装过程会自动为你准备好它 |
| `.strm` | 一个很小的文件，里面保存的是链接而不是视频本身，供 Kodi 等播放器使用 |
| Source | 任何告诉 rex 它有哪些内容并提供文件的东西：zurg、rex-stremio 或某个 addon |
| Claim | 把 rex 绑定到一个 Plex 账号上，这样它就能显示标题和海报，Plex 应用也能找到它 |
| Plex Media Server vs Plex apps | 服务器存放你的媒体库，电视和手机上的应用负责播放。rex 替代的是服务器，而不是应用 |

## 各组件之间如何协作 {#how-the-pieces-connect}

1. **查找：**DMM 会搜索种子和 Usenet。你可以自己添加资源，也可以让 Wanted、Seerr、Sonarr 和 Radarr 替你添加。
2. **存储：**资源保存在你的 debrid 账户或 Usenet 服务商那里。不会下载到你的机器上。
3. **无需服务器即可播放：**DMM Cast、Kodi 插件、DMM Mobile 和 DMM Watch 可以直接从那里播放。
4. **或者建立媒体库：**zurg 会把你账户里的所有内容整合成一个媒体库。Plex、Jellyfin 和 Emby 会把它当作一个文件夹来读取，rex 则让它出现在每一款 Plex 应用里。
