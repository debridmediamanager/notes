# 我怎样在电视上通过 Plex 观看我的 debrid 库，而不需要 Plex 服务器存放文件？ {#how-do-i-watch-my-debrid-library-in-plex-on-my-tv-without-a-plex-server-holding-the-files}

**rex** 要用起来。它是一个不拥有任何文件的媒体服务器。电视、手机或电脑上的 Plex 应用会把 rex 当作又一台 Plex 服务器，能看到海报、季和“继续观看”。**source**（来源）负责告诉 rex 你的库里有什么，并提供每个文件。你按下播放时，rex 从 source 把文件流过来。rex 所在的机器上不存任何东西，也没有需要挂载的硬盘。rex 个人使用免费。

对于 debrid 库，source 通常是 **zurg**。它读取你的 Real-Debrid、TorBox、AllDebrid、Premiumize、Debrid-Link、Offcloud 或 Usenet 库，再把内容送给 rex。负责这件事的 zurg nightly 版本随 [DMM 赞助](../guides/sponsorship.md)。zurg 只是众多 source 之一：rex 接受[任何支持其 feed API 的应用](any-source.md)作为 source，而 [rex-stremio](stremio.md) 则免费从 Stremio 插件中获取内容来填充它。

![zurg 向 rex 注册并把库发送给它。Plex 应用通过 rex 播放，rex 从 zurg 读取每个文件](../assets/rex/how-it-fits.svg)

## 你需要准备 {#what-you-need}

| 你需要的 | 原因 |
|---|---|
| 一台常开的机器:Linux、macOS 或 64 位 Windows | rex 和 zurg 运行在这里。你的电视只需要运行 Plex 应用 |
| 1 GB 内存 | rex 不保存媒体文件。它的库存放在一个数据库文件 `rex.db` 里 |
| 一个 debrid 账号或一个 Usenet 服务商 | 你的电影和剧集就存放在这里 |
| 一个[赞助](https://gatekeeper.debridmediamanager.com/) | 用于 zurg 的每夜版本。rex 本身免费 |
| 一个全新的免费 Plex 账号,专门为 rex 创建 | rex 登录某个账号后,会从 Plex 获取标题和海报。之后你可以从那里把它分享给你自己的账号 |
| 电视上的 Plex 应用 | rex 已在 Apple TV 上的 Plex 中播放过。Plex for Android TV、Google TV、Roku 以及智能电视应用的兼容性尚未测试。参见[哪些 Plex 应用可用?](faq.md#which-plex-apps-work) |

没有电脑?[rex 安卓版](android.md) 可以在 Android TV、Google TV 或 Fire TV 盒子上免费运行 rex。赞助者可以使用 zurg+rex(在手机上运行的 Plex 服务器),把你的 debrid 和 Usenet 库也连接到 rex:参见 [zurg+rex for Android](../zurg/guides/android.md)。

## 如何设置 {#how-to-set-it-up}

[rex 与 zurg](with-zurg.md) 会一步一步带你完成设置，每一步之后你应该看到什么，都有说明。简单来说：

1. **安装 zurg**，并把你的 debrid 账户交给它。[第 1 步](with-zurg.md#step-1-install-zurg)。
2. **在同一台机器或你局域网里的另一台机器上安装 rex**。[第 2 步](with-zurg.md#step-2-install-rex)。
3. **把 rex 添加到一个全新的 Plex 账户**，然后分享给你自己的账户。[第 3 步](with-zurg.md#step-3-add-it-to-a-plex-account)。
4. **在 zurg 的配置里用一行把 zurg 指向 rex**，也就是 `rex_url`。之后 zurg 会把它的库以及每一次变动都发送给 rex。[第 4 步](with-zurg.md#step-4-connect-zurg-to-rex)。
5. **在电视上打开 Plex 应用。** rex 会和你的其他服务器排在一起，下面有 **Movies** 和 **TV Shows**。[第 5 步](with-zurg.md#step-5-watch-something)。

更喜欢在 Linux 上用容器？[在 Docker 中运行 rex](with-zurg.md#run-rex-in-docker) 可以实现同样的效果。

## 你应该看到什么 {#what-you-should-see}

第 4 步之后，rex 的日志会显示 zurg 已经连上，并且每个标题都会被列出名称：

```
INFO    SOURCES zurg registered at http://192.168.1.20:9999/dav
INFO    SOURCES PUT /rex/sources/zurg -> 200
INFO    FEED zurg held movies/Sintel.2010.1080p/Sintel.2010.1080p.mkv: no media_info yet
INFO    FEED identified "Sintel.2010.1080p.mkv" -> movie tmdb:45745 (placed)
INFO    FEED zurg upsert: 14 created, 0 updated, 0 held, 0 unchanged, 0 rejected
```

`held` 表示 zurg 还没有读取该文件的详细信息。稍后它就会发送这些信息。大型库需要花好几个小时才能填满，每个标题会在到达时陆续出现。之后你在 [DMM](../dmm/index.md) 或其他任何地方添加到 debrid 账户的内容，都会自动出现。

## 出现问题时 {#when-something-is-wrong}

| 你看到的 | 该怎么做 |
|---|---|
| 标题只显示文件名，没有海报 | rex 还没有登录 Plex 账号。请完成[第 3 步](with-zurg.md#step-3-add-it-to-a-plex-account)。已经发送的标题会在认领完成后显示名称。 |
| rex 的日志里有 `held ... no media_info yet`，媒体库一直是空的 | zurg 还在读取你的库，等它读完就行。 |
| rex 的日志里有 `waiting for a claim` | 请完成[第 3 步](with-zurg.md#step-3-add-it-to-a-plex-account)。 |
| rex 的日志从来没有 `SOURCES zurg registered` | zurg 没有配置 `rex_url`，或者这个配置写错了，又或者 zurg 版本太旧。请看[第 4 步](with-zurg.md#step-4-connect-zurg-to-rex)。 |
| 电视上的 Plex 应用里找不到 rex | 电视必须和 rex 在同一个家庭网络里，并且登录了 rex 共享所用的那个账号。请看[第 5 步](with-zurg.md#step-5-watch-something)。 |

[rex 搭配 zurg 时出问题](with-zurg.md#when-something-is-wrong)页面里有完整的列表。还是搞不定？可以到 [Discord](https://discord.com/invite/7u4YjMThXP) 上的 **rex-support** 论坛提问。[获取帮助](../guides/remote-help.md)里写了提问时要附上哪些信息。

## 常见问题 {#questions}

### 我还需要 Plex Media Server 吗？ {#do-i-still-need-plex-media-server}

不对，这个库改用 rex 了。你仍然可以为本地文件保留 Plex Media Server，并同时运行两者：参见 [从 Plex 迁移到 rex](from-plex.md)。

### 我需要 rclone 或挂载的驱动器吗？ {#do-i-need-rclone-or-a-mounted-drive}

不对。rex 会通过你的网络从 zurg 读取每个文件。只有 Plex Media Server 需要挂载 zurg 的文件夹。

### 需要 Plex Pass 吗？ {#do-i-need-plex-pass}

不需要。在外面看片和视频转码都可以用免费账户。参见 [需要 Plex Pass 吗？](faq.md#do-i-need-plex-pass)

### 能播放 4K、HDR 和杜比视界吗？ {#does-it-play-4k-hdr-and-dolby-vision}

是的。rex 会原样把文件交给应用。如果已经设置好 FFmpeg，当电视无法播放时，rex 会进行转码。参见[常见问题](faq.md#does-it-play-4k-hdr-and-dolby-vision)。

### 支持 Usenet 吗？ {#does-it-work-with-usenet}

是的，通过 zurg。先按照 [在 Plex 中串流 Usenet](../zurg/guides/usenet-plex.md) 设置 zurg 支持 Usenet，然后用同样的方式把它指向 rex。

### 这样做对我的 Plex 账号安全吗？ {#is-it-safe-for-my-plex-account}

rex 不是 Plex 开发的。请将 rex 注册到一个全新的免费 Plex 账户上，并按第 3 步的说明，将其与你自己的账户共享。参见 [我的 Plex 账户有风险吗？](faq.md#is-my-plex-account-at-risk)
